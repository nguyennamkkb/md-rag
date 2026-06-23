"""Comprehensive edge case tests for MarkdownChunker."""

import pytest

from mcp_markdown_rag.ingest.chunker import MarkdownChunker, compute_hash, count_tokens, detect_content_type
from mcp_markdown_rag.ingest.parser import MarkdownParser
from mcp_markdown_rag.models import ContentType


class TestChunkerEdgeCases:
    def setup_method(self):
        self.parser = MarkdownParser()
        self.chunker = MarkdownChunker(max_tokens=800, min_tokens=2, overlap_tokens=80)

    def _chunk(self, content, path="/test/file.md"):
        doc = self.parser.parse(content, path)
        return self.chunker.chunk(doc)

    def test_empty_document(self):
        chunks = self._chunk("", "/test/empty.md")
        assert chunks == []

    def test_only_top_heading(self):
        chunks = self._chunk("# Only a heading\n\nSome content text to make it valid.", "/test/top.md")
        assert len(chunks) >= 1

    def test_very_long_section(self):
        content = (
            "# Title\n\n## Section\n\n"
            + "word " * 2000
            + "\n\n## Section Two\n\nMore content here to test split behavior."
        )
        doc = self.parser.parse(content, "/test/long.md")
        chunks = self.chunker.chunk(doc)
        assert len(chunks) >= 1

    def test_deep_heading_hierarchy(self):
        content = "# H1\n\n## H2\n\n### H3\n\n#### H4\n\n##### H5\n\n###### H6\n\nContent at deepest level"
        chunks = self._chunk(content, "/test/deep.md")
        assert len(chunks) >= 1

    def test_adjacent_same_level_headings(self):
        content = "# Title\n\n## A\n\nContent A\n\n## B\n\nContent B\n\n## C\n\nContent C"
        chunks = self._chunk(content, "/test/adjacent.md")
        assert len(chunks) >= 2

    def test_vietnamese_content(self):
        content = "# Tiếng Việt\n\n## Trà sữa\n\nTrà sữa là thức uống yêu thích của giới trẻ Việt Nam.\n\n## Học bài\n\nSinh viên thường học bài vào buổi tối."  # noqa: E501
        chunks = self._chunk(content, "/test/vi.md")
        assert len(chunks) >= 1
        all_text = " ".join(c.content for c in chunks)
        assert "Trà sữa" in all_text or "trà sữa" in all_text

    def test_emoji_in_content(self):
        content = "# Emoji Test\n\n## Feelings\n\nHappy 😊 Sad 😢 Angry 😠\n\n## Activities\n\nRunning 🏃 Swimming 🏊"  # noqa: E501
        chunks = self._chunk(content, "/test/emoji.md")
        assert len(chunks) >= 1
        all_text = " ".join(c.content for c in chunks)
        assert any(emoji in all_text for emoji in ["😊", "😢", "😠", "🏃", "🏊"])

    def test_code_block_integrity(self):
        content = "# Code\n\n## Python\n\n```python\ndef hello():\n    print('hello')\n    return 42\n```\n\n## JavaScript\n\n```javascript\nfunction greet(name) {\n    return `Hello, ${name}!`;\n}\n```"  # noqa: E501
        chunks = self._chunk(content, "/test/code.md")
        code_chunks = [c for c in chunks if "def hello" in c.content or "function greet" in c.content]
        assert len(code_chunks) >= 1

    def test_table_integrity(self):
        content = "# Table\n\n## Data\n\n| Name | Age | City |\n|---|---|---|\n| Alice | 25 | Hanoi |\n| Bob | 30 | HCMC |\n| Charlie | 35 | Danang |\n\n## Notes\n\nSome notes about the data."  # noqa: E501
        chunks = self._chunk(content, "/test/table.md")
        table_chunks = [c for c in chunks if "Alice" in c.content]
        assert len(table_chunks) >= 1
        assert any("Bob" in c.content for c in table_chunks)

    def test_malformed_markdown_does_not_crash(self):
        from tests.conftest import FIXTURES_DIR

        malformed_dir = FIXTURES_DIR / "malformed"
        for md_file in sorted(malformed_dir.glob("*.md")):
            try:
                content = md_file.read_text(encoding="utf-8")
                chunks = self._chunk(content, str(md_file))
                assert chunks is not None
            except Exception as e:
                pytest.fail(f"Chunker crashed on {md_file.name}: {e}")


class TestDetectContentType:
    def test_code_with_language(self):
        assert detect_content_type("```python\nx = 1\n```", "python") == ContentType.CODE

    def test_code_without_language(self):
        assert detect_content_type("```\nx = 1\n```") != ContentType.CODE

    def test_prose_paragraph(self):
        assert detect_content_type("This is a normal paragraph.") == ContentType.PROSE

    def test_table_detection(self):
        ct = detect_content_type("| A | B |\n|---|---|\n| 1 | 2 |")
        assert ct == ContentType.TABLE

    def test_simple_pipe_not_table(self):
        ct = detect_content_type("Use | to separate columns")
        assert ct != ContentType.TABLE

    def test_callout_detection(self):
        ct = detect_content_type("> [!note] Important note here")
        assert ct == ContentType.CALLOUT

    def test_blockquote_detected(self):
        ct = detect_content_type("> This is a blockquote or callout")
        assert ct == ContentType.CALLOUT  # Both start with >

    def test_unordered_list(self):
        ct = detect_content_type("- item one\n- item two\n- item three")
        assert ct == ContentType.LIST

    def test_ordered_list(self):
        ct = detect_content_type("1. first\n2. second\n3. third")
        assert ct == ContentType.LIST

    def test_mixed_content_returns_prose(self):
        ct = detect_content_type("Some text\n\n> blockquote\n\nMore text")
        assert ct == ContentType.LIST or ct == ContentType.PROSE

    def test_empty_string(self):
        ct = detect_content_type("")
        assert ct == ContentType.PROSE


class TestComputeHash:
    def test_same_input_same_hash(self):
        h1 = compute_hash("/a.md", ["a", "b"], "content")
        h2 = compute_hash("/a.md", ["a", "b"], "content")
        assert h1 == h2

    def test_diff_file_diff_hash(self):
        h1 = compute_hash("/a.md", ["a", "b"], "content")
        h2 = compute_hash("/b.md", ["a", "b"], "content")
        assert h1 != h2

    def test_diff_heading_diff_hash(self):
        h1 = compute_hash("/a.md", ["a", "b"], "content")
        h2 = compute_hash("/a.md", ["a", "c"], "content")
        assert h1 != h2

    def test_diff_content_diff_hash(self):
        h1 = compute_hash("/a.md", ["a", "b"], "content1")
        h2 = compute_hash("/a.md", ["a", "b"], "content2")
        assert h1 != h2

    def test_hash_format(self):
        h = compute_hash("/a.md", ["a"], "c")
        assert h.startswith("sha256:")
        assert len(h) == 16 + 7  # "sha256:" + 16 hex chars


class TestCountTokens:
    def test_empty_string(self):
        assert count_tokens("") == 0

    def test_single_word(self):
        assert count_tokens("hello") > 0

    def test_longer_than_short(self):
        short = count_tokens("short")
        long = count_tokens("a " * 100)
        assert long > short

    def test_vietnamese_tokens(self):
        vi = count_tokens("Trà sữa là thức uống yêu thích của giới trẻ Việt Nam")
        assert vi > 0

    def test_code_content(self):
        code = count_tokens("def hello():\n    print('hello world')\n    return 42")
        assert code > 0
