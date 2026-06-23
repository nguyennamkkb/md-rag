from pathlib import Path
import tempfile
from mcp_markdown_rag.ingest.links import LinkExtractor, extract_links_from_markdown
from mcp_markdown_rag.models import LinkType


class TestLinkExtractor:
    def setup_method(self):
        self.tmp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp_dir.name)

    def teardown_method(self):
        self.tmp_dir.cleanup()

    def _mkfile(self, path: str) -> Path:
        p = self.root / path
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text("content")
        return p

    def test_extract_relative_link(self):
        self._mkfile("other.md")
        content = "See [Getting Started](./other.md) for details."
        links = extract_links_from_markdown(content, str(self.root / "main.md"), self.root)
        assert len(links) == 1
        link = links[0]
        assert link.link_type == LinkType.RELATIVE
        assert "Getting Started" in link.display_text

    def test_extract_external_link_skipped(self):
        content = "Check [GitHub](https://github.com)"
        links = extract_links_from_markdown(content, "/main.md", self.root)
        assert len(links) == 0

    def test_extract_wikilink(self):
        self._mkfile("Target.md")
        content = "See [[Target]] for more."
        links = extract_links_from_markdown(content, str(self.root / "main.md"), self.root)
        assert len(links) == 1
        assert links[0].link_type == LinkType.WIKILINK

    def test_extract_wikilink_with_display(self):
        content = "[[Target|See More]]"
        links = extract_links_from_markdown(content, str(self.root / "main.md"), self.root)
        assert len(links) == 1
        assert links[0].display_text == "See More"

    def test_extract_wikilink_with_anchor(self):
        content = "[[Note#Section]]"
        links = extract_links_from_markdown(content, str(self.root / "main.md"), self.root)
        assert len(links) == 1
        assert links[0].anchor == "Section"

    def test_unresolved_target(self):
        content = "See [[Nonexistent]]"
        links = extract_links_from_markdown(content, str(self.root / "main.md"), self.root)
        assert len(links) == 1
        assert links[0].link_type == LinkType.UNRESOLVED

    def test_unresolved_relative_file(self):
        content = "See [Missing](./missing.md)"
        links = extract_links_from_markdown(content, str(self.root / "main.md"), self.root)
        assert len(links) == 1
        assert links[0].link_type == LinkType.UNRESOLVED

    def test_context_extracted(self):
        self._mkfile("target.md")
        content = "Prefix text [Link](./target.md) suffix text"
        links = extract_links_from_markdown(content, str(self.root / "main.md"), self.root)
        assert len(links) == 1
        assert "Prefix text" in links[0].context
        assert "suffix text" in links[0].context

    def test_multiple_links_in_document(self):
        self._mkfile("page1.md")
        self._mkfile("page2.md")
        content = "[One](./page1.md) and [Two](./page2.md)"
        links = extract_links_from_markdown(content, str(self.root / "main.md"), self.root)
        assert len(links) == 2

    def test_wikilink_context(self):
        content = "Before [[Target]] After"
        links = extract_links_from_markdown(content, str(self.root / "main.md"), self.root)
        assert len(links) == 1
        assert "Before" in links[0].context
        assert "After" in links[0].context

    def test_no_links_returns_empty(self):
        content = "Plain text with no links."
        links = extract_links_from_markdown(content, str(self.root / "main.md"), self.root)
        assert links == []
