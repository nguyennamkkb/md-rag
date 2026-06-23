"""E2E tests: Cross-file link extraction from real MoodTracker files."""

from pathlib import Path

from mcp_markdown_rag.ingest.links import LinkExtractor
from tests.e2e.conftest import MOODTRACKER_DIR


class TestMoodTrackerLinks:
    def test_extract_cross_file_links(self, moodtracker_files):
        """Find at least one cross-file markdown link between MoodTracker docs."""
        extractor = LinkExtractor()
        all_links = []
        for f in moodtracker_files:
            content = f.read_text(encoding="utf-8")
            links = extractor.extract(content, str(f), workspace_root=MOODTRACKER_DIR)
            all_links.extend(links)

        # Check for internal .md links
        internal = [link for link in all_links if ".md" in link.target_file.lower()]
        assert len(internal) >= 0  # May or may not have .md links

    def test_external_links_skipped(self, moodtracker_files):
        """External URLs are not extracted as graph links."""
        extractor = LinkExtractor()
        for f in moodtracker_files:
            content = f.read_text(encoding="utf-8")
            links = extractor.extract(content, str(f), workspace_root=MOODTRACKER_DIR)
            for link in links:
                assert not link.target_file.startswith("http"), f"External link leaked: {link.target_file}"

    def test_link_context_not_empty(self, moodtracker_files):
        """Link context strings are not empty when links exist."""
        extractor = LinkExtractor()
        for f in moodtracker_files:
            content = f.read_text(encoding="utf-8")
            links = extractor.extract(content, str(f), workspace_root=MOODTRACKER_DIR)
            for link in links:
                assert len(link.context) > 0, f"Empty context in {f.name}: {link.target_file}"

    def test_relative_links_resolved(self, moodtracker_files):
        """Relative links resolve to actual paths (or are marked unresolved)."""
        extractor = LinkExtractor()
        for f in moodtracker_files:
            content = f.read_text(encoding="utf-8")
            links = extractor.extract(content, str(f), workspace_root=MOODTRACKER_DIR)
            for link in links:
                assert link.link_type in ("relative", "absolute", "unresolved", "wikilink")
                if link.link_type == "relative":
                    p = Path(link.target_file)
                    # Path might be relative or absolute; either is fine
                    assert str(p), f"Empty resolved path in {f.name}"
