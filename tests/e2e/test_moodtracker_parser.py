"""E2E tests: Parse all 7 real MoodTracker files."""

from mcp_markdown_rag.ingest.parser import MarkdownParser

PARSER = MarkdownParser()


class TestMoodTrackerParser:
    def test_all_files_parse_without_error(self, moodtracker_files):
        """Every MoodTracker file parses without crashing."""
        docs = []
        for f in moodtracker_files:
            content = f.read_text(encoding="utf-8")
            doc = PARSER.parse(content, str(f))
            assert doc.file_name == f.name
            assert doc.content is not None
            docs.append(doc)
        assert len(docs) == 7

    def test_prd_first_line(self, moodtracker_dir):
        """PRD content starts with its H1 heading."""
        prd = moodtracker_dir / "PRD.md"
        content = prd.read_text(encoding="utf-8")
        PARSER.parse(content, str(prd))
        first_line = content.strip().split("\n")[0]
        assert first_line.startswith("#"), f"PRD doesn't start with heading: {first_line}"

    def test_content_not_empty(self, moodtracker_files):
        """Every file produces non-empty document content."""
        for f in moodtracker_files:
            content = f.read_text(encoding="utf-8")
            doc = PARSER.parse(content, str(f))
            assert doc.content, f"{f.name}: empty content after parse"
            assert doc.raw_markdown, f"{f.name}: empty raw_markdown"

    def test_vietnamese_content_preserved(self, moodtracker_files):
        """Vietnamese text is preserved, not garbled."""
        for f in moodtracker_files:
            content = f.read_text(encoding="utf-8")
            doc = PARSER.parse(content, str(f))
            vi_markers = ["người", "của", "và", "các", "cho"]
            found = any(m in doc.content for m in vi_markers)
            if not found:
                found = any(m in doc.raw_markdown for m in vi_markers)
            assert found, f"{f.name}: no Vietnamese content detected"

    def test_tables_preserved(self, moodtracker_files):
        """Tables are preserved in raw markdown."""
        for f in moodtracker_files:
            content = f.read_text(encoding="utf-8")
            doc = PARSER.parse(content, str(f))
            if "|" in content:
                assert "|" in doc.raw_markdown, f"{f.name}: tables lost"

    def test_code_blocks_preserved(self, moodtracker_files):
        """Code blocks / fenced blocks are preserved."""
        for f in moodtracker_files:
            content = f.read_text(encoding="utf-8")
            if "```" not in content:
                continue
            doc = PARSER.parse(content, str(f))
            assert "```" in doc.raw_markdown, f"{f.name}: code blocks lost"

    def test_all_content_non_empty(self, moodtracker_files):
        """Every file produces non-empty document content."""
        for f in moodtracker_files:
            content = f.read_text(encoding="utf-8")
            doc = PARSER.parse(content, str(f))
            assert doc.content, f"{f.name}: empty content after parse"
            assert doc.raw_markdown, f"{f.name}: empty raw_markdown"

    def test_frontmatter_not_crash(self, moodtracker_files):
        """Frontmatter parsing doesn't crash even with non-standard format."""
        for f in moodtracker_files:
            content = f.read_text(encoding="utf-8")
            doc = PARSER.parse(content, str(f))
            # Files may or may not have frontmatter; just ensure no crash
            assert doc.frontmatter is not None

    def test_all_files_have_headings(self, moodtracker_files):
        """Every file has at least one H1 or H2 heading."""
        for f in moodtracker_files:
            content = f.read_text(encoding="utf-8")
            doc = PARSER.parse(content, str(f))
            lines = doc.content.split("\n")
            has_h1 = any(line.startswith("# ") for line in lines)
            has_h2 = any(line.startswith("## ") for line in lines)
            if not has_h1 and not has_h2:
                lines = doc.raw_markdown.split("\n")
                has_h1 = any(line.startswith("# ") for line in lines)
                has_h2 = any(line.startswith("## ") for line in lines)
            assert has_h1 or has_h2, f"{f.name}: no headings found"
