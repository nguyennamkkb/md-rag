"""Edge case tests for ContentHasher."""

import pytest

from mcp_markdown_rag.ingest.hasher import ContentHasher
from mcp_markdown_rag.models import Chunk


@pytest.fixture
def chunk_a():
    return Chunk(
        id="edge_001",
        file_path="/a.md",
        file_name="a.md",
        heading_chain=["a.md", "S1"],
        heading_level=2,
        content="Content A",
        content_hash=ContentHasher.compute_hash("/a.md", ["a.md", "S1"], "Content A"),
    )


@pytest.fixture
def chunk_b():
    return Chunk(
        id="edge_002",
        file_path="/b.md",
        file_name="b.md",
        heading_chain=["b.md", "S1"],
        heading_level=2,
        content="Content B",
        content_hash=ContentHasher.compute_hash("/b.md", ["b.md", "S1"], "Content B"),
    )


class TestContentHasherEdgeCases:
    def test_no_db_path_returns_all(self, chunk_a):
        hasher = ContentHasher(db_path=None)
        new, removed = hasher.diff_chunks([chunk_a])
        assert len(new) == 1
        assert len(removed) == 0

    def test_no_db_path_update_does_nothing(self, chunk_a):
        hasher = ContentHasher(db_path=None)
        hasher.update_hashes([chunk_a])  # Should not raise

    def test_no_db_path_clear_does_nothing(self):
        hasher = ContentHasher(db_path=None)
        hasher.clear()  # Should not raise

    def test_no_db_path_delete_does_nothing(self):
        hasher = ContentHasher(db_path=None)
        hasher.delete_hashes(["some_id"])  # Should not raise

    def test_empty_chunks_list(self, tmp_path):
        hasher = ContentHasher(tmp_path / "hashes.db")
        new, removed = hasher.diff_chunks([])
        assert new == []
        assert removed == []

    def test_all_chunks_new(self, chunk_a, chunk_b, tmp_path):
        hasher = ContentHasher(tmp_path / "hashes.db")
        new, removed = hasher.diff_chunks([chunk_a, chunk_b])
        assert len(new) == 2
        assert removed == []

    def test_all_chunks_unchanged(self, chunk_a, tmp_path):
        hasher = ContentHasher(tmp_path / "hashes.db")
        hasher.update_hashes([chunk_a])
        new, removed = hasher.diff_chunks([chunk_a])
        assert new == []
        assert removed == []

    def test_some_chunks_changed(self, chunk_a, chunk_b, tmp_path):
        hasher = ContentHasher(tmp_path / "hashes.db")
        hasher.update_hashes([chunk_a])
        new, removed = hasher.diff_chunks([chunk_a, chunk_b])
        assert len(new) == 1
        assert new[0].id == "edge_002"
        assert removed == []

    def test_chunk_removed(self, chunk_a, chunk_b, tmp_path):
        hasher = ContentHasher(tmp_path / "hashes.db")
        hasher.update_hashes([chunk_a, chunk_b])
        new, removed = hasher.diff_chunks([chunk_a])
        assert new == []
        assert removed == ["edge_002"]

    def test_content_changed_same_id(self, chunk_a, tmp_path):
        hasher = ContentHasher(tmp_path / "hashes.db")
        hasher.update_hashes([chunk_a])
        chunk_a.content = "Modified Content"
        chunk_a.content_hash = ContentHasher.compute_hash("/a.md", ["a.md", "S1"], "Modified Content")
        new, removed = hasher.diff_chunks([chunk_a])
        assert len(new) == 1
        assert removed == []

    def test_update_hashes_empty_list(self, tmp_path):
        hasher = ContentHasher(tmp_path / "hashes.db")
        hasher.update_hashes([])  # Should not raise

    def test_delete_hashes_empty_list(self, tmp_path):
        hasher = ContentHasher(tmp_path / "hashes.db")
        hasher.delete_hashes([])  # Should not raise

    def test_clear_then_diff(self, chunk_a, tmp_path):
        hasher = ContentHasher(tmp_path / "hashes.db")
        hasher.update_hashes([chunk_a])
        hasher.clear()
        new, removed = hasher.diff_chunks([chunk_a])
        assert len(new) == 1

    def test_update_twice(self, chunk_a, tmp_path):
        hasher = ContentHasher(tmp_path / "hashes.db")
        hasher.update_hashes([chunk_a])
        hasher.update_hashes([chunk_a])
        new, removed = hasher.diff_chunks([chunk_a])
        assert new == []
        assert removed == []

    def test_large_number_of_chunks(self, tmp_path):
        hasher = ContentHasher(tmp_path / "hashes.db")
        chunks = []
        for i in range(500):
            chunks.append(
                Chunk(
                    id=f"bulk_{i:04d}",
                    file_path=f"/f{i}.md",
                    file_name=f"f{i}.md",
                    heading_chain=[f"f{i}.md"],
                    heading_level=2,
                    content=f"Content {i}",
                    content_hash=f"sha256:{i:016x}",
                )
            )
        hasher.update_hashes(chunks)
        new, removed = hasher.diff_chunks(chunks)
        assert new == []
        assert removed == []

    def test_partial_delete_hashes(self, chunk_a, chunk_b, tmp_path):
        hasher = ContentHasher(tmp_path / "hashes.db")
        hasher.update_hashes([chunk_a, chunk_b])
        hasher.delete_hashes(["edge_001"])
        new, removed = hasher.diff_chunks([chunk_a, chunk_b])
        assert len(new) == 1
        assert new[0].id == "edge_001"
        assert removed == []

    def test_hash_consistency_across_instances(self, chunk_a, tmp_path):
        hasher1 = ContentHasher(tmp_path / "hashes.db")
        hasher1.update_hashes([chunk_a])
        hasher2 = ContentHasher(tmp_path / "hashes.db")
        new, removed = hasher2.diff_chunks([chunk_a])
        assert new == []
        assert removed == []
