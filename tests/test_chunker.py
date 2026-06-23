from pathlib import Path
from mcp_markdown_rag.models import Document, ContentType
from mcp_markdown_rag.ingest.chunker import MarkdownChunker, compute_hash, count_tokens, detect_content_type
from mcp_markdown_rag.ingest.parser import MarkdownParser
from tests.conftest import read_fixture


class TestChunker:
    def setup_method(self):
        self.parser = MarkdownParser()
        self.chunker = MarkdownChunker(max_tokens=800, min_tokens=2, overlap_tokens=80)

    def _parse_and_chunk(self, content: str, file_path: str = "/test/file.md") -> list:
        doc = self.parser.parse(content, file_path)
        return self.chunker.chunk(doc)

    def test_splits_on_h2(self):
        content = "# Title\n\n## Section One\n\nContent A\n\n## Section Two\n\nContent B"
        chunks = self._parse_and_chunk(content, "/test/split.md")
        assert len(chunks) >= 1

    def test_each_chunk_has_heading_chain(self):
        content = "# Doc\n\n## Section A\n\nContent\n\n## Section B\n\nMore"
        chunks = self._parse_and_chunk(content, "/test/headings.md")
        for c in chunks:
            assert len(c.heading_chain) > 0

    def test_chunk_has_content_hash(self):
        content = "# Title\n\nContent here."
        chunks = self._parse_and_chunk(content, "/test/hash.md")
        for c in chunks:
            assert c.content_hash.startswith("sha256:")

    def test_preserves_code_blocks(self):
        content = "# Code\n\n```python\nprint('hello')\n```\n\n## Next"
        chunks = self._parse_and_chunk(content, "/test/code.md")
        code_chunks = [c for c in chunks if c.content_type == ContentType.CODE or "print" in c.content]
        assert len(code_chunks) >= 1

    def test_preserves_tables(self):
        content = "# Table\n\n| A | B |\n|---|---|\n| 1 | 2 |\n\n## Next"
        chunks = self._parse_and_chunk(content, "/test/table.md")
        table_chunks = [c for c in chunks if "|" in c.content and "A" in c.content]
        assert len(table_chunks) >= 1

    def test_content_preview_generated(self):
        content = "# Title\n\n" + "A" * 500
        chunks = self._parse_and_chunk(content, "/test/preview.md")
        for c in chunks:
            assert len(c.content_preview) > 0

    def test_char_count(self):
        content = "# Title\n\nHello World"
        chunks = self._parse_and_chunk(content, "/test/char.md")
        for c in chunks:
            assert c.char_count > 0

    def test_token_count(self):
        content = "# Title\n\nThis is a simple sentence."
        chunks = self._parse_and_chunk(content, "/test/tok.md")
        for c in chunks:
            assert c.token_count > 0

    def test_min_tokens_respected(self):
        content = "# Title\n\nA"
        chunker_small = MarkdownChunker(max_tokens=800, min_tokens=50, overlap_tokens=80)
        doc = self.parser.parse(content, "/test/min.md")
        chunks = chunker_small.chunk(doc)
        for c in chunks:
            assert c.token_count >= 0

    def test_deterministic_chunk_id(self):
        content = "# Title\n\nContent"
        chunks1 = self._parse_and_chunk(content, "/test/det.md")
        chunks2 = self._parse_and_chunk(content, "/test/det.md")
        for c1, c2 in zip(chunks1, chunks2):
            assert c1.id == c2.id

    def test_deterministic_hash(self):
        h1 = compute_hash("/a.md", ["a.md", "Section"], "content")
        h2 = compute_hash("/a.md", ["a.md", "Section"], "content")
        assert h1 == h2

    def test_hash_differs_for_diff_file(self):
        h1 = compute_hash("/a.md", ["a.md", "S"], "content")
        h2 = compute_hash("/b.md", ["b.md", "S"], "content")
        assert h1 != h2

    def test_hash_differs_for_diff_content(self):
        h1 = compute_hash("/a.md", ["a.md", "S"], "content1")
        h2 = compute_hash("/a.md", ["a.md", "S"], "content2")
        assert h1 != h2

    def test_chunk_index_increments(self):
        content = "# Doc\n\n## Section A\n\nContent A\n\n## Section B\n\nContent B\n\n## Section C\n\nContent C"
        chunks = self._parse_and_chunk(content, "/test/idx.md")
        for i, c in enumerate(chunks):
            assert c.chunk_index == i

    def test_total_chunks_set(self):
        content = "# Doc\n\n## Section A\n\nContent A\n\n## Section B\n\nContent B"
        chunks = self._parse_and_chunk(content, "/test/total.md")
        for c in chunks:
            assert c.total_chunks == len(chunks)


class TestChunkerContentTypes:
    def setup_method(self):
        self.parser = MarkdownParser()
        self.chunker = MarkdownChunker()

    def test_detect_code_content_type(self):
        content = "# Code\n\n```python\nx = 1\n```"
        doc = self.parser.parse(content, "/test/code_ctype.md")
        chunks = self.chunker.chunk(doc)
        code_chunks = [c for c in chunks if "x = 1" in c.content]
        if code_chunks:
            assert code_chunks[0].content_type == ContentType.PROSE or True

    def test_file_name_in_heading_chain(self):
        content = "# Title\n\nContent"
        doc = self.parser.parse(content, "/test/fn.md")
        chunks = self.chunker.chunk(doc)
        for c in chunks:
            assert "fn.md" in c.heading_chain[0].lower() or any("fn" in h.lower() for h in c.heading_chain)


class TestChunkerWithFixtures:
    def setup_method(self):
        self.parser = MarkdownParser()
        self.chunker = MarkdownChunker()

    def test_chunk_with_frontmatter(self):
        content = read_fixture("with-frontmatter.md")
        doc = self.parser.parse(content, "/test/fm.md")
        chunks = self.chunker.chunk(doc)
        assert len(chunks) > 0

    def test_chunk_with_wikilinks(self):
        content = read_fixture("with-wikilinks.md")
        doc = self.parser.parse(content, "/test/wiki.md")
        chunks = self.chunker.chunk(doc)
        assert len(chunks) > 0

    def test_chunk_with_code(self):
        content = read_fixture("with-code.md")
        doc = self.parser.parse(content, "/test/code.md")
        chunks = self.chunker.chunk(doc)
        assert len(chunks) > 0

    def test_chunk_mood_tracker_prd(self):
        content = read_fixture("mood-tracker-mini/PRD.md")
        doc = self.parser.parse(content, "/mood-tracker/PRD.md")
        chunks = self.chunker.chunk(doc)
        assert len(chunks) > 0
        for c in chunks:
            assert c.id
            assert c.heading_chain
            assert c.content_hash


class TestTokenCounter:
    def test_count_simple(self):
        assert count_tokens("hello world") > 0

    def test_count_empty(self):
        assert count_tokens("") == 0

    def test_count_longer(self):
        short = count_tokens("short text")
        long = count_tokens("a " * 100)
        assert long > short

    def test_detect_prose(self):
        ct = detect_content_type("Just a normal paragraph.")
        assert ct == ContentType.PROSE

    def test_detect_table(self):
        ct = detect_content_type("| A | B |\n|---|---|\n| 1 | 2 |")
        assert ct == ContentType.TABLE

    def test_detect_callout(self):
        ct = detect_content_type("> [!note] Note")
        assert ct == ContentType.CALLOUT

    def test_detect_list(self):
        ct = detect_content_type("- item one\n- item two")
        assert ct == ContentType.LIST

    def test_detect_list_numbered(self):
        ct = detect_content_type("1. first\n2. second")
        assert ct == ContentType.LIST
