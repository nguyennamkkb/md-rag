from pathlib import Path
from mcp_markdown_rag.ingest.parser import MarkdownParser
from mcp_markdown_rag.ingest.chunker import MarkdownChunker
from mcp_markdown_rag.ingest.links import LinkExtractor
from tests.conftest import FIXTURES_DIR, MOOD_TRACKER_DIR


class TestE2EParsing:
    def setup_method(self):
        self.parser = MarkdownParser()
        self.chunker = MarkdownChunker(max_tokens=800, min_tokens=2, overlap_tokens=80)
        self.link_extractor = LinkExtractor()

    def test_parse_mood_tracker_prd(self):
        prd_path = MOOD_TRACKER_DIR / "PRD.md"
        content = prd_path.read_text(encoding="utf-8")
        doc = self.parser.parse(content, str(prd_path))
        chunks = self.chunker.chunk(doc)
        links = self.link_extractor.extract(content, str(prd_path), workspace_root=MOOD_TRACKER_DIR)

        assert len(chunks) > 0
        assert all(c.heading_chain for c in chunks), "All chunks must have heading_chain"
        assert all(c.content_hash for c in chunks), "All chunks must have content_hash"

    def test_parse_mood_tracker_functional_requirements(self):
        fr_path = MOOD_TRACKER_DIR / "Functional_Requirements.md"
        content = fr_path.read_text(encoding="utf-8")
        doc = self.parser.parse(content, str(fr_path))
        chunks = self.chunker.chunk(doc)

        assert len(chunks) >= 2
        all_heading_text = " ".join(h for c in chunks for h in c.heading_chain)
        fr_ids = ["FR-001", "FR-002", "FR-027", "FR-028", "FR-029"]
        found = [fid for fid in fr_ids if fid in all_heading_text]
        assert len(found) >= 2, f"Should find at least 2 FRs in heading chains, found: {found} in {all_heading_text}"

    def test_parse_all_mood_tracker_files(self):
        md_files = sorted(MOOD_TRACKER_DIR.glob("*.md"))
        assert len(md_files) >= 3

        total_chunks = 0
        for md_file in md_files:
            content = md_file.read_text(encoding="utf-8")
            doc = self.parser.parse(content, str(md_file))
            chunks = self.chunker.chunk(doc)
            links = self.link_extractor.extract(content, str(md_file), workspace_root=MOOD_TRACKER_DIR)
            total_chunks += len(chunks)

        assert total_chunks > 0, f"Should produce chunks from {len(md_files)} files"
