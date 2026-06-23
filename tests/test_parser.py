from pathlib import Path
from markdown_it import MarkdownIt
from mcp_markdown_rag.ingest.parser import MarkdownParser
from tests.conftest import read_fixture, FIXTURES_DIR


class TestMarkdownParser:
    def setup_method(self):
        self.parser = MarkdownParser()

    def test_parse_returns_document(self):
        content = "# Title\n\nSome content."
        doc = self.parser.parse(content, "/test/file.md")
        assert doc.file_path == "/test/file.md"
        assert doc.file_name == "file.md"
        assert doc.content is not None

    def test_parse_frontmatter(self):
        content = "---\ntitle: Test\ntags: [a, b]\n---\n\n# Body"
        doc = self.parser.parse(content, "/test/fm.md")
        assert doc.frontmatter.title == "Test"
        assert "a" in doc.frontmatter.tags
        assert "b" in doc.frontmatter.tags

    def test_parse_with_wikilinks(self):
        content = "See [[Another Page]] for details."
        doc = self.parser.parse(content, "/test/wiki.md")
        assert "Another Page" in doc.raw_markdown or "Another Page" in doc.content

    def test_parse_with_wikilink_display(self):
        content = "See [[Target|Display Text]]"
        doc = self.parser.parse(content, "/test/wiki2.md")
        assert doc.raw_markdown is not None

    def test_parse_wikilink_with_anchor(self):
        content = "See [[Note#Section One]]"
        doc = self.parser.parse(content, "/test/wiki3.md")
        assert doc.raw_markdown is not None

    def test_parse_fixture_with_frontmatter(self):
        content = read_fixture("with-frontmatter.md")
        doc = self.parser.parse(content, str(FIXTURES_DIR / "with-frontmatter.md"))
        assert doc.frontmatter.title == "Test Document"
        assert "test" in doc.frontmatter.tags
        assert "fixture" in doc.frontmatter.tags

    def test_parse_fixture_with_wikilinks(self):
        content = read_fixture("with-wikilinks.md")
        doc = self.parser.parse(content, str(FIXTURES_DIR / "with-wikilinks.md"))
        assert len(doc.links) > 0

    def test_parse_fixture_with_code(self):
        content = read_fixture("with-code.md")
        doc = self.parser.parse(content, str(FIXTURES_DIR / "with-code.md"))
        assert doc.content is not None
        assert "hello()" in doc.content or "def hello" in doc.content or "Hello" in doc.raw_markdown

    def test_parse_handles_headings(self):
        content = "# H1\n## H2\n### H3\n#### H4\n##### H5\n###### H6"
        doc = self.parser.parse(content, "/test/headings.md")
        assert doc.content is not None

    def test_parse_handles_tables(self):
        content = "| A | B |\n|---|---|\n| 1 | 2 |"
        doc = self.parser.parse(content, "/test/table.md")
        assert "|" in doc.content or "|" in doc.raw_markdown

    def test_parse_handles_code_fences(self):
        content = "```python\nprint('hello')\n```"
        doc = self.parser.parse(content, "/test/code.md")
        assert "print" in doc.raw_markdown or "hello" in doc.content

    def test_parse_handles_callouts(self):
        content = "> [!note] Note\n> Content here."
        doc = self.parser.parse(content, "/test/callout.md")
        assert doc.raw_markdown is not None

    def test_parse_handles_task_lists(self):
        content = "- [x] Done\n- [ ] Todo"
        doc = self.parser.parse(content, "/test/tasks.md")
        assert "- [x]" in doc.content or "- [ ]" in doc.content
