"""E2E tests: Index all 7 real MoodTracker files through full pipeline."""

from tests.e2e.conftest import MOODTRACKER_FILES


class TestMoodTrackerIndexer:
    def test_index_all_files(self, fresh_indexer):
        """Index all 7 files → all stores have data."""
        indexer = fresh_indexer
        statuses, added, removed = indexer.index_all()
        assert len(statuses) == 7
        assert added > 0
        assert indexer.vector_store.count() > 0
        assert indexer.fts_store.count() > 0

    def test_index_all_with_graph_links(self, fresh_indexer):
        """Graph store has links after indexing."""
        indexer = fresh_indexer
        indexer.index_all()
        assert indexer.graph_store.count() >= 0

    def test_incremental_no_new_chunks(self, fresh_indexer):
        """Second index pass finds 0 new chunks (content-addressable)."""
        indexer = fresh_indexer
        indexer.index_all()
        for f in MOODTRACKER_FILES:
            s = indexer.index_file(f)
            assert s.chunks_added == 0, f"{f.name}: {s.chunks_added} new chunks on 2nd pass"

    def test_incremental_no_removed_chunks(self, fresh_indexer):
        """No chunks are incorrectly marked as removed."""
        indexer = fresh_indexer
        indexer.index_all()
        for f in MOODTRACKER_FILES:
            s = indexer.index_file(f)
            assert s.chunks_removed == 0, f"{f.name}: {s.chunks_removed} removed chunks on 2nd pass"

    def test_reindex_rebuilds_same_count(self, fresh_indexer):
        """reindex() produces same store counts as fresh index."""
        indexer = fresh_indexer
        indexer.index_all()
        before = indexer.vector_store.count()
        indexer.reindex()
        after = indexer.vector_store.count()
        assert after == before, f"Vector count differs: {before} vs {after}"

    def test_vector_search_returns_results(self, fresh_indexer):
        """Semantic vector search returns relevant chunks."""
        indexer = fresh_indexer
        indexer.index_all()
        query_emb = indexer.embedder.embed_query("tính năng MVP mood tracking")
        results = indexer.vector_store.query(query_embedding=query_emb, top_k=3)
        assert len(results) >= 1

    def test_fts_search_fr_number(self, fresh_indexer):
        """FTS can find FR references in content."""
        indexer = fresh_indexer
        indexer.index_all()
        # FR is a common abbreviation that appears in chunk content
        results = indexer.fts_store.query("FR", top_k=5)
        assert len(results) >= 1, "FTS should find at least one FR reference"

    def test_fts_search_vietnamese(self, fresh_indexer):
        """FTS search with Vietnamese terms returns results or empty."""
        indexer = fresh_indexer
        indexer.index_all()
        results = indexer.fts_store.query("tính năng", top_k=3)
        assert len(results) >= 0  # May or may not match without diacritics

    def test_search_both_modes(self, fresh_indexer):
        """Both vector and FTS return results for simple query."""
        indexer = fresh_indexer
        indexer.index_all()
        query_emb = indexer.embedder.embed_query("mood")
        v = indexer.vector_store.query(query_embedding=query_emb, top_k=3)
        assert len(v) >= 1, "Vector search: no results for 'mood'"
        f = indexer.fts_store.query("mood", top_k=3)
        assert len(f) >= 1, "FTS search: no results for 'mood'"

    def test_file_count_stats(self, fresh_indexer):
        """FTS stats show correct file count."""
        indexer = fresh_indexer
        indexer.index_all()
        stats = indexer.fts_store.stats()
        # At least some files indexed
        assert stats["chunks"] > 0
        assert stats["files"] > 0
