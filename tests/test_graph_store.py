import pytest

from mcp_markdown_rag.models import ExtractedLink, LinkType
from mcp_markdown_rag.store.graph_store import GraphStore


@pytest.fixture
def sample_links():
    return [
        ExtractedLink(
            source_file="/docs/a.md",
            target_file="/docs/b.md",
            link_type=LinkType.RELATIVE,
            display_text="Go to B",
            context="See B for more",
        ),
        ExtractedLink(
            source_file="/docs/a.md",
            target_file="/docs/c.md",
            link_type=LinkType.WIKILINK,
            display_text="C",
        ),
        ExtractedLink(
            source_file="/docs/b.md",
            target_file="/docs/c.md",
            link_type=LinkType.RELATIVE,
            display_text="Go to C",
        ),
    ]


class TestGraphStore:
    def test_add_and_count(self, sample_links, tmp_path):
        store = GraphStore(tmp_path / "graph.db")
        store.add_links_batch(sample_links, "test-ws")
        assert store.count() == 3

    def test_get_outgoing_links(self, sample_links, tmp_path):
        store = GraphStore(tmp_path / "graph.db")
        store.add_links_batch(sample_links, "test-ws")
        outgoing = store.get_outgoing_links("/docs/a.md", "test-ws")
        assert len(outgoing) == 2

    def test_get_incoming_links(self, sample_links, tmp_path):
        store = GraphStore(tmp_path / "graph.db")
        store.add_links_batch(sample_links, "test-ws")
        incoming = store.get_incoming_links("/docs/c.md", "test-ws")
        assert len(incoming) == 2

    def test_1_hop_neighbors(self, sample_links, tmp_path):
        store = GraphStore(tmp_path / "graph.db")
        store.add_links_batch(sample_links, "test-ws")
        neighbors = store.get_neighbors("/docs/a.md", "test-ws", hops=1)
        assert 1 in neighbors
        assert "/docs/b.md" in neighbors[1]
        assert "/docs/c.md" in neighbors[1]

    def test_2_hop_neighbors(self, sample_links, tmp_path):
        store = GraphStore(tmp_path / "graph.db")
        store.add_links_batch(sample_links, "test-ws")
        neighbors = store.get_neighbors("/docs/a.md", "test-ws", hops=2)
        assert 1 in neighbors
        assert 2 in neighbors

    def test_delete_file_links(self, sample_links, tmp_path):
        store = GraphStore(tmp_path / "graph.db")
        store.add_links_batch(sample_links, "test-ws")
        store.delete_file_links("/docs/a.md", "test-ws")
        assert store.count() == 1

    def test_clear(self, sample_links, tmp_path):
        store = GraphStore(tmp_path / "graph.db")
        store.add_links_batch(sample_links, "test-ws")
        store.clear()
        assert store.count() == 0

    def test_stats(self, sample_links, tmp_path):
        store = GraphStore(tmp_path / "graph.db")
        store.add_links_batch(sample_links, "test-ws")
        stats = store.stats()
        assert stats["links"] >= 3

    def test_no_duplicates(self, sample_links, tmp_path):
        store = GraphStore(tmp_path / "graph.db")
        store.add_links_batch(sample_links, "test-ws")
        store.add_links_batch(sample_links[:1], "test-ws")
        assert store.count() == 3

    def test_empty_workspace(self, tmp_path):
        store = GraphStore(tmp_path / "graph.db")
        assert store.count() == 0
        assert store.stats()["links"] == 0
