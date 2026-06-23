"""Comprehensive edge case tests for MarkdownParser."""

import pytest

from mcp_markdown_rag.ingest.parser import MarkdownParser
from tests.conftest import FIXTURES_DIR

MALFORMED_DIR = FIXTURES_DIR.parent / "malformed"


class TestParserEdgeCases:
    def setup_method(self):
        self.parser = MarkdownParser()

    def test_empty_content(self):
        doc = self.parser.parse("", "/test/empty.md")
        assert doc.file_name == "empty.md"
        assert doc.content == ""

    def test_only_whitespace(self):
        doc = self.parser.parse("   \n\n  \n", "/test/ws.md")
        assert doc.content == ""

    def test_only_frontmatter_no_body(self):
        content = "---\ntitle: Only FM\n---\n"
        doc = self.parser.parse(content, "/test/fm-only.md")
        assert doc.frontmatter.title == "Only FM"
        assert doc.content == ""

    def test_frontmatter_with_mixed_tags(self):
        content = "---\ntitle: Mixed\ntags:\n  - tag1\n  - 123\n  - True\n---\n\nBody"
        doc = self.parser.parse(content, "/test/mixed-fm.md")
        assert doc.frontmatter.title == "Mixed"
        assert "tag1" in doc.frontmatter.tags

    def test_nested_lists(self):
        content = "# List\n- Item 1\n  - Sub item 1\n  - Sub item 2\n- Item 2\n  1. Numbered\n  2. Numbered"
        doc = self.parser.parse(content, "/test/nested-list.md")
        assert doc.content is not None

    def test_long_unbroken_text(self):
        content = "# Long\n\n" + "word " * 10000
        doc = self.parser.parse(content, "/test/long.md")
        assert len(doc.content) > 10000

    def test_mixed_language_content(self):
        content = "# Đa ngôn ngữ\n\nTiếng Việt: Trà sữa, học bài, cà phê\n日本語: 抹茶\nEnglish: Milk tea"
        doc = self.parser.parse(content, "/test/multi-lang.md")
        assert "Trà sữa" in doc.content
        assert "抹茶" in doc.content
        assert "Milk tea" in doc.content

    def test_multiple_frontmatter_dashes(self):
        content = "---\ntitle: Test\n---\n\n---\nnot frontmatter\n---\n\n# Real content"
        doc = self.parser.parse(content, "/test/double-fm.md")
        assert doc.frontmatter.title == "Test"
        assert "not frontmatter" in doc.content or "Real content" in doc.content

    def test_html_in_markdown(self):
        content = "# HTML Test\n\n<div>Some <b>HTML</b> content</div>\n\n## Normal section"
        doc = self.parser.parse(content, "/test/html.md")
        assert doc.content is not None

    def test_many_headings(self):
        lines = []
        for i in range(50):
            lines.append(f"## Section {i}")
            lines.append(f"Content for section {i}. " * 5)
        content = "# Top\n" + "\n".join(lines)
        doc = self.parser.parse(content, "/test/many-h.md")
        assert doc.content is not None

    def _parse_malformed(self, name):
        path = MALFORMED_DIR / name
        if not path.exists():
            pytest.skip(f"Fixture not found: {path}")
        content = path.read_text(encoding="utf-8")
        return self.parser.parse(content, str(path))

    def test_malformed_frontmatter(self):
        doc = self._parse_malformed("bad-frontmatter.md")
        assert doc.frontmatter.title is None

    def test_unclosed_code_block(self):
        doc = self._parse_malformed("unclosed-code-block.md")
        assert doc.content is not None

    def test_heading_no_text(self):
        doc = self._parse_malformed("heading-no-text.md")
        assert doc.content is not None

    def test_loose_table(self):
        doc = self._parse_malformed("loose-table.md")
        assert doc.content is not None

    def test_empty_file(self):
        doc = self._parse_malformed("empty-file.md")
        assert doc.content == ""
        assert doc.frontmatter.title is None
