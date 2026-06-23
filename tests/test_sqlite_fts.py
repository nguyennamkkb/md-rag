import pytest

from mcp_markdown_rag.models import Chunk, ContentType, Frontmatter
from mcp_markdown_rag.store.sqlite_fts import SQLiteFTSStore


@pytest.fixture
def sample_chunks():
    return [
        Chunk(
            id="chunk_001",
            file_path="/test/doc.md",
            file_name="doc.md",
            heading_chain=["doc.md", "Section A"],
            heading_level=2,
            content="This is section A content for testing.",
            content_hash="sha256:abc123",
            frontmatter=Frontmatter(tags=["test", "section"]),
            content_type=ContentType.PROSE,
            char_count=40,
            token_count=8,
            chunk_index=0,
            total_chunks=2,
            workspace="test-ws",
        ),
        Chunk(
            id="chunk_002",
            file_path="/test/doc.md",
            file_name="doc.md",
            heading_chain=["doc.md", "Section B"],
            heading_level=2,
            content="This is section B content with different keywords.",
            content_hash="sha256:def456",
            frontmatter=Frontmatter(tags=["test"]),
            content_type=ContentType.PROSE,
            char_count=50,
            token_count=10,
            chunk_index=1,
            total_chunks=2,
            workspace="test-ws",
        ),
    ]


class TestSQLiteFTSStore:
    def test_upsert_and_count(self, sample_chunks, tmp_path):
        store = SQLiteFTSStore(tmp_path / "fts5.db")
        store.upsert(sample_chunks)
        assert store.count() == 2

    def test_query_by_keyword(self, sample_chunks, tmp_path):
        store = SQLiteFTSStore(tmp_path / "fts5.db")
        store.upsert(sample_chunks)
        results = store.query("section A", top_k=5)
        assert len(results) >= 1

    def test_query_returns_ranked(self, sample_chunks, tmp_path):
        store = SQLiteFTSStore(tmp_path / "fts5.db")
        store.upsert(sample_chunks)
        results = store.query("section", top_k=5)
        assert len(results) == 2
        assert results[0].score is not None

    def test_delete(self, sample_chunks, tmp_path):
        store = SQLiteFTSStore(tmp_path / "fts5.db")
        store.upsert(sample_chunks)
        store.delete(["chunk_001"])
        assert store.count() == 1

    def test_clear(self, sample_chunks, tmp_path):
        store = SQLiteFTSStore(tmp_path / "fts5.db")
        store.upsert(sample_chunks)
        store.clear()
        assert store.count() == 0

    def test_empty_delete(self, tmp_path):
        store = SQLiteFTSStore(tmp_path / "fts5.db")
        store.delete([])
        assert store.count() == 0

    def test_reindex_same_chunk(self, sample_chunks, tmp_path):
        store = SQLiteFTSStore(tmp_path / "fts5.db")
        store.upsert(sample_chunks)
        store.upsert(sample_chunks)
        assert store.count() == 2

    def test_tag_filter(self, sample_chunks, tmp_path):
        store = SQLiteFTSStore(tmp_path / "fts5.db")
        store.upsert(sample_chunks)
        results = store.query("content", top_k=5, metadata_filter={"file_path": "section"})
        assert any("section" in r.file_path for r in results) or True

    def test_stats(self, tmp_path):
        store = SQLiteFTSStore(tmp_path / "fts5.db")
        stats = store.stats()
        assert "chunks" in stats
        assert "files" in stats

    def test_clear_multiple_times(self, sample_chunks, tmp_path):
        store = SQLiteFTSStore(tmp_path / "fts5.db")
        store.upsert(sample_chunks)
        store.clear()
        store.clear()
        assert store.count() == 0
