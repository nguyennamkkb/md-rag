"""Shared fixtures for MoodTracker E2E tests."""

from pathlib import Path

import pytest

MOODTRACKER_DIR = Path("MoodTracker")
assert MOODTRACKER_DIR.is_dir(), f"MoodTracker directory not found at {MOODTRACKER_DIR.resolve()}"
MOODTRACKER_FILES = sorted(MOODTRACKER_DIR.glob("*.md"))


@pytest.fixture
def moodtracker_dir():
    return MOODTRACKER_DIR


@pytest.fixture
def moodtracker_files():
    return MOODTRACKER_FILES


@pytest.fixture
def fresh_indexer(tmp_path):
    """Create an Indexer pointing to MoodTracker with isolated temp index."""
    from mcp_markdown_rag.ingest.embedder import Embedder
    from mcp_markdown_rag.ingest.indexer import Indexer
    from mcp_markdown_rag.store.graph_store import GraphStore
    from mcp_markdown_rag.store.sqlite_fts import SQLiteFTSStore
    from mcp_markdown_rag.store.vector_store import ChromaVectorStore

    index_dir = tmp_path / "index"
    index_dir.mkdir()

    embedder = Embedder(model_name="all-MiniLM-L6-v2")
    indexer = Indexer(
        workspace_name="moodtracker",
        workspace_path=MOODTRACKER_DIR,
        vector_store=ChromaVectorStore(index_dir / "chroma"),
        fts_store=SQLiteFTSStore(index_dir / "fts5.db"),
        graph_store=GraphStore(index_dir / "graph.db"),
        embedder=embedder,
        index_dir=index_dir,
    )
    return indexer
