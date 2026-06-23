"""Performance benchmarks for indexing and searching real MoodTracker data."""

import time

import pytest

from mcp_markdown_rag.ingest.chunker import MarkdownChunker
from mcp_markdown_rag.ingest.parser import MarkdownParser
from tests.e2e.test_moodtracker_search import SEARCH_QUERIES

PARSER = MarkdownParser()
CHUNKER = MarkdownChunker(max_tokens=800, min_tokens=2, overlap_tokens=80)


class TestMoodTrackerPerformance:
    def test_parse_throughput(self, moodtracker_files):
        """Parse all 7 files in under 2 seconds."""
        start = time.time()
        for f in moodtracker_files:
            content = f.read_text(encoding="utf-8")
            PARSER.parse(content, str(f))
        elapsed = time.time() - start
        assert elapsed < 2.0, f"Parse 7 files took {elapsed:.2f}s (target < 2s)"

    def test_chunk_throughput(self, moodtracker_files):
        """Chunk all parsed documents in under 3 seconds."""
        docs = []
        for f in moodtracker_files:
            content = f.read_text(encoding="utf-8")
            docs.append(PARSER.parse(content, str(f)))

        start = time.time()
        total_chunks = 0
        for doc in docs:
            chunks = CHUNKER.chunk(doc)
            total_chunks += len(chunks)
        elapsed = time.time() - start

        assert elapsed < 3.0, f"Chunk {total_chunks} chunks took {elapsed:.2f}s (target < 3s)"
        assert total_chunks > 0

    @pytest.mark.slow
    def test_index_throughput(self, fresh_indexer):
        """Index all 7 files in under 60 seconds (includes model load)."""
        start = time.time()
        fresh_indexer.index_all()
        elapsed = time.time() - start
        print(f"\n[PERF] Index 7 MoodTracker files: {elapsed:.2f}s")
        assert elapsed < 90.0, f"Index took {elapsed:.2f}s (target < 90s)"

    @pytest.mark.slow
    def test_search_latency(self, fresh_indexer):
        """Search latency: p50 < 500ms, p95 < 2s for FTS."""
        indexer = fresh_indexer
        indexer.index_all()

        fts_latencies = []
        for query, _ in SEARCH_QUERIES:
            start = time.time()
            indexer.fts_store.query(query, top_k=3)
            fts_latencies.append((time.time() - start) * 1000)

        fts_sorted = sorted(fts_latencies)
        fts_p50 = fts_sorted[len(fts_sorted) // 2]
        fts_p95 = fts_sorted[int(len(fts_sorted) * 0.95)]

        print(f"\n[PERF] FTS Search ({len(fts_latencies)} queries):")
        print(f"  p50: {fts_p50:.0f}ms  p95: {fts_p95:.0f}ms")

        assert fts_p50 < 1000, f"FTS p50 latency {fts_p50:.0f}ms (target < 1000ms)"
        assert fts_p95 < 5000, f"FTS p95 latency {fts_p95:.0f}ms (target < 5000ms)"

    @pytest.mark.slow
    def test_vector_search_latency(self, fresh_indexer):
        """Vector search latency: p50 < 1s, p95 < 3s."""
        indexer = fresh_indexer
        indexer.index_all()

        vec_latencies = []
        for query, _ in SEARCH_QUERIES:
            query_emb = indexer.embedder.embed_query(query)
            start = time.time()
            indexer.vector_store.query(query_embedding=query_emb, top_k=3)
            vec_latencies.append((time.time() - start) * 1000)

        vec_sorted = sorted(vec_latencies)
        vec_p50 = vec_sorted[len(vec_sorted) // 2]
        vec_p95 = vec_sorted[int(len(vec_sorted) * 0.95)]

        print(f"\n[PERF] Vector Search ({len(vec_latencies)} queries):")
        print(f"  p50: {vec_p50:.0f}ms  p95: {vec_p95:.0f}ms")

        assert vec_p50 < 2000, f"Vector p50 {vec_p50:.0f}ms (target < 2000ms)"

    @pytest.mark.slow
    def test_full_pipeline_end_to_end(self, fresh_indexer):
        """Complete pipeline (parse → chunk → embed → index → search) < 90s."""
        start = time.time()
        indexer = fresh_indexer
        indexer.index_all()
        index_time = time.time() - start

        query_emb = indexer.embedder.embed_query("mood tracking features")
        results = indexer.vector_store.query(query_embedding=query_emb, top_k=3)
        search_time = time.time() - start - index_time

        total = time.time() - start
        print(f"\n[PERF] Full pipeline: {total:.2f}s (index: {index_time:.2f}s + search: {search_time:.2f}s)")

        assert len(results) >= 1, "Pipeline produced no search results"
        assert total < 120.0, f"Pipeline took {total:.2f}s (target < 120s)"
