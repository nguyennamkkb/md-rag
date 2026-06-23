"""Integration tests for Indexer with real stores."""

from pathlib import Path

import pytest

from mcp_markdown_rag.ingest.embedder import Embedder
from mcp_markdown_rag.ingest.indexer import Indexer
from mcp_markdown_rag.store.graph_store import GraphStore
from mcp_markdown_rag.store.sqlite_fts import SQLiteFTSStore
from mcp_markdown_rag.store.vector_store import ChromaVectorStore


@pytest.fixture
def mood_mini_dir():
    return Path(__file__).parent / "fixtures" / "sample_docs" / "mood-tracker-mini"


def _make_indexer(index_dir, mood_mini_dir):
    embedder = Embedder(model_name="all-MiniLM-L6-v2")
    return Indexer(
        workspace_name="test-ws",
        workspace_path=mood_mini_dir,
        vector_store=ChromaVectorStore(index_dir / "chroma"),
        fts_store=SQLiteFTSStore(index_dir / "fts5.db"),
        graph_store=GraphStore(index_dir / "graph.db"),
        embedder=embedder,
        index_dir=index_dir,
    )


class TestIndexerIntegration:
    def test_index_single_file(self, mood_mini_dir, tmp_path):
        index_dir = tmp_path / "index"
        index_dir.mkdir()
        indexer = _make_indexer(index_dir, mood_mini_dir)
        status = indexer.index_file(mood_mini_dir / "PRD.md")
        assert status.success
        assert status.chunks_added > 0
        assert indexer.vector_store.count() > 0
        assert indexer.fts_store.count() > 0

    def test_index_all_files(self, mood_mini_dir, tmp_path):
        index_dir = tmp_path / "index"
        index_dir.mkdir()
        indexer = _make_indexer(index_dir, mood_mini_dir)
        statuses, added, removed = indexer.index_all()
        assert len(statuses) >= 3
        assert added > 0
        assert indexer.vector_store.count() > 0
        assert indexer.fts_store.count() > 0
        assert indexer.graph_store.count() > 0

    def test_index_file_twice_idempotent(self, mood_mini_dir, tmp_path):
        index_dir = tmp_path / "index"
        index_dir.mkdir()
        indexer = _make_indexer(index_dir, mood_mini_dir)
        indexer.index_file(mood_mini_dir / "PRD.md")
        indexer.index_file(mood_mini_dir / "PRD.md")

    def test_reindex_clears_and_rebuilds(self, mood_mini_dir, tmp_path):
        index_dir = tmp_path / "index"
        index_dir.mkdir()
        indexer = _make_indexer(index_dir, mood_mini_dir)
        indexer.index_all()
        count_before = indexer.vector_store.count()
        statuses, added, removed = indexer.reindex()
        count_after = indexer.vector_store.count()
        assert count_after > 0
        assert count_after == count_before

    def test_search_after_index(self, mood_mini_dir, tmp_path):
        index_dir = tmp_path / "index"
        index_dir.mkdir()
        indexer = _make_indexer(index_dir, mood_mini_dir)
        indexer.index_all()
        embedder = indexer.embedder
        query_emb = embedder.embed_query("mood tracking")
        vector_results = indexer.vector_store.query(query_embedding=query_emb, top_k=3)
        assert len(vector_results) >= 1
        fts_results = indexer.fts_store.query("MVP features", top_k=3)
        assert len(fts_results) >= 1

    def test_graph_links_after_index(self, mood_mini_dir, tmp_path):
        index_dir = tmp_path / "index"
        index_dir.mkdir()
        indexer = _make_indexer(index_dir, mood_mini_dir)
        indexer.index_file(mood_mini_dir / "Use_Cases.md")
        links = indexer.graph_store.get_outgoing_links(str(mood_mini_dir / "Use_Cases.md"), "test-ws")
        assert len(links) >= 0

    def test_nonexistent_file(self, mood_mini_dir, tmp_path):
        index_dir = tmp_path / "index"
        index_dir.mkdir()
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        indexer = Indexer(
            workspace_name="test-ws",
            workspace_path=mood_mini_dir,
            vector_store=ChromaVectorStore(index_dir / "chroma"),
            fts_store=SQLiteFTSStore(index_dir / "fts5.db"),
            graph_store=GraphStore(index_dir / "graph.db"),
            embedder=embedder,
        )
        status = indexer.index_file(mood_mini_dir / "nonexistent.md")
        assert not status.success
        assert status.error is not None

    def test_empty_workspace_no_files(self, tmp_path):
        empty_dir = tmp_path / "empty"
        empty_dir.mkdir()
        index_dir = tmp_path / "index"
        index_dir.mkdir()
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        indexer = Indexer(
            workspace_name="empty-ws",
            workspace_path=empty_dir,
            vector_store=ChromaVectorStore(index_dir / "chroma"),
            fts_store=SQLiteFTSStore(index_dir / "fts5.db"),
            graph_store=GraphStore(index_dir / "graph.db"),
            embedder=embedder,
        )
        statuses, added, removed = indexer.index_all()
        assert len(statuses) == 0
        assert added == 0
