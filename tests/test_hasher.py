from mcp_markdown_rag.ingest.hasher import ContentHasher


class TestContentHasher:
    def test_compute_hash_consistent(self):
        h1 = ContentHasher.compute_hash("/a.md", ["a.md", "Section"], "content")
        h2 = ContentHasher.compute_hash("/a.md", ["a.md", "Section"], "content")
        assert h1 == h2

    def test_hash_differs_for_diff_content(self):
        h1 = ContentHasher.compute_hash("/a.md", ["a.md", "S"], "content1")
        h2 = ContentHasher.compute_hash("/a.md", ["a.md", "S"], "content2")
        assert h1 != h2

    def test_hash_differs_for_diff_file(self):
        h1 = ContentHasher.compute_hash("/a.md", ["a.md", "S"], "content")
        h2 = ContentHasher.compute_hash("/b.md", ["b.md", "S"], "content")
        assert h1 != h2

    def test_hash_includes_heading(self):
        h1 = ContentHasher.compute_hash("/a.md", ["a.md", "H1"], "c")
        h2 = ContentHasher.compute_hash("/a.md", ["a.md", "H2"], "c")
        assert h1 != h2

    def test_hash_starts_with_sha256(self):
        h = ContentHasher.compute_hash("/a.md", ["a.md"], "c")
        assert h.startswith("sha256:")

    def test_diff_chunks_returns_new(self, tmp_path):
        hasher = ContentHasher(tmp_path / "hashes.db")
        from mcp_markdown_rag.models import Chunk

        chunk = Chunk(
            id="test_001",
            file_path="/a.md",
            file_name="a.md",
            heading_chain=["a.md", "S"],
            heading_level=2,
            content="content",
            content_hash=ContentHasher.compute_hash("/a.md", ["a.md", "S"], "content"),
        )
        new_chunks, removed = hasher.diff_chunks([chunk])
        assert len(new_chunks) == 1
        assert len(removed) == 0

    def test_diff_skips_unchanged(self, tmp_path):
        hasher = ContentHasher(tmp_path / "hashes.db")
        from mcp_markdown_rag.models import Chunk

        content = "content"
        chunk = Chunk(
            id="test_001",
            file_path="/a.md",
            file_name="a.md",
            heading_chain=["a.md", "S"],
            heading_level=2,
            content=content,
            content_hash=ContentHasher.compute_hash("/a.md", ["a.md", "S"], content),
        )
        new1, _ = hasher.diff_chunks([chunk])
        hasher.update_hashes([chunk])
        new2, removed2 = hasher.diff_chunks([chunk])
        assert len(new2) == 0
        assert len(removed2) == 0

    def test_diff_detects_removed(self, tmp_path):
        hasher = ContentHasher(tmp_path / "hashes.db")
        from mcp_markdown_rag.models import Chunk

        chunk = Chunk(
            id="old_001",
            file_path="/a.md",
            file_name="a.md",
            heading_chain=["a.md", "S"],
            heading_level=2,
            content="old",
            content_hash="sha256:oldhash",
        )
        hasher.update_hashes([chunk])
        new_chunks, removed = hasher.diff_chunks([])
        assert len(new_chunks) == 0
        assert len(removed) == 1
        assert removed[0] == "old_001"

    def test_clear(self, tmp_path):
        hasher = ContentHasher(tmp_path / "hashes.db")
        from mcp_markdown_rag.models import Chunk

        chunk = Chunk(
            id="test_001",
            file_path="/a.md",
            file_name="a.md",
            heading_chain=["a.md", "S"],
            heading_level=2,
            content="c",
            content_hash="sha256:h",
        )
        hasher.update_hashes([chunk])
        hasher.clear()
        new_chunks, _ = hasher.diff_chunks([chunk])
        assert len(new_chunks) == 1
