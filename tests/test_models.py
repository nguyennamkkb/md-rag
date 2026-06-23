from datetime import datetime
from mcp_markdown_rag.models import (
    Chunk,
    Document,
    Frontmatter,
    WorkspaceInfo,
    ExtractedLink,
    LinkType,
    ContentType,
)
import pytest


class TestModels:
    def test_frontmatter_defaults(self):
        fm = Frontmatter()
        assert fm.title is None
        assert fm.tags == []
        assert fm.date is None
        assert fm.extra == {}

    def test_frontmatter_with_values(self):
        fm = Frontmatter(
            title="Test",
            tags=["guide", "tutorial"],
            date="2024-01-15",
            extra={"author": "Nam"},
        )
        assert fm.title == "Test"
        assert len(fm.tags) == 2
        assert fm.date == "2024-01-15"
        assert fm.extra["author"] == "Nam"

    def test_chunk_defaults(self):
        chunk = Chunk(
            id="test_001",
            file_path="/path/to/file.md",
            file_name="file.md",
            heading_chain=["file.md", "Section"],
            heading_level=2,
            content="Some content",
        )
        assert chunk.id == "test_001"
        assert chunk.workspace == ""
        assert chunk.content_type == ContentType.PROSE
        assert chunk.links == []
        assert chunk.char_count == 0
        assert chunk.total_chunks == 0

    def test_document_defaults(self):
        doc = Document(
            file_path="/path/to/doc.md",
            file_name="doc.md",
        )
        assert doc.frontmatter.title is None
        assert doc.chunks == []
        assert doc.links == []

    def test_workspace_info_defaults(self):
        ws = WorkspaceInfo(
            name="test",
            display_name="Test Workspace",
            path="/some/path",
        )
        assert ws.name == "test"
        assert ws.file_count == 0
        assert ws.chunk_count == 0
        assert ws.mode == "hybrid"
        assert ws.created_at is not None

    def test_extracted_link(self):
        link = ExtractedLink(
            source_file="/a.md",
            target_file="/b.md",
            link_type=LinkType.RELATIVE,
        )
        assert link.link_type == LinkType.RELATIVE
        assert link.display_text == ""

    def test_content_type_enum(self):
        assert ContentType.PROSE.value == "prose"
        assert ContentType.CODE.value == "code"
        assert ContentType.TABLE.value == "table"
        assert ContentType.CALLOUT.value == "callout"

    def test_link_type_enum(self):
        assert LinkType.WIKILINK.value == "wikilink"
        assert LinkType.UNRESOLVED.value == "unresolved"
