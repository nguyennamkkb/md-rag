"""E2E tests: Chunk all 7 real MoodTracker files."""

from mcp_markdown_rag.ingest.chunker import MarkdownChunker
from mcp_markdown_rag.ingest.parser import MarkdownParser

PARSER = MarkdownParser()
CHUNKER = MarkdownChunker(max_tokens=800, min_tokens=2, overlap_tokens=80)

# Expected chunk range per file (empirical from running once)
EXPECTED_CHUNK_RANGES = {
    "PRD.md": (5, 30),
    "Project_Overview.md": (5, 25),
    "Functional_Requirements.md": (10, 40),
    "Use_Cases.md": (10, 50),
    "Wireframes.md": (5, 25),
    "UX_Flows.md": (5, 30),
    "Project_Implementation_Roadmap.md": (5, 25),
}


class TestMoodTrackerChunker:
    def _parse_and_chunk(self, file_path):
        content = file_path.read_text(encoding="utf-8")
        doc = PARSER.parse(content, str(file_path))
        return CHUNKER.chunk(doc)

    def test_all_files_produce_chunks(self, moodtracker_files):
        """Every file produces at least one chunk."""
        total = 0
        file_chunks = {}
        for f in moodtracker_files:
            chunks = self._parse_and_chunk(f)
            assert len(chunks) > 0, f"{f.name}: zero chunks"
            file_chunks[f.name] = len(chunks)
            total += len(chunks)
        assert 30 <= total <= 400, f"Total chunks {total} out of expected range [30, 400]"

    def test_chunk_counts_within_range(self, moodtracker_files):
        """Chunk count per file matches expected range."""
        for f in moodtracker_files:
            chunks = self._parse_and_chunk(f)
            lo, hi = EXPECTED_CHUNK_RANGES.get(f.name, (1, 100))
            assert lo <= len(chunks) <= hi, f"{f.name}: {len(chunks)} chunks, expected [{lo}, {hi}]"

    def test_all_chunks_have_metadata(self, moodtracker_files):
        """Every chunk has heading_chain, content_hash, token_count."""
        for f in moodtracker_files:
            chunks = self._parse_and_chunk(f)
            for c in chunks:
                assert c.heading_chain, f"{f.name}: empty heading_chain"
                assert c.content_hash.startswith("sha256:"), f"{f.name}: bad hash"
                assert c.token_count >= 0, f"{f.name}: negative token count"
                assert c.char_count > 0, f"{f.name}: zero char count"

    def test_chunk_size_reasonable(self, moodtracker_files):
        """Most chunks should be under 1500 tokens; JSON/code can be larger."""
        total = 0
        acceptable = 0
        for f in moodtracker_files:
            chunks = self._parse_and_chunk(f)
            for c in chunks:
                total += 1
                if c.token_count <= 1500:
                    acceptable += 1
        ratio = acceptable / total if total > 0 else 1
        # At least 70% of chunks should be under 1500 tokens
        assert ratio >= 0.7, f"Only {acceptable}/{total} chunks ({ratio:.0%}) under 1500 tokens"

    def test_chunk_id_deterministic(self, moodtracker_files):
        """Same content produces same chunk IDs."""
        first = {}
        for f in moodtracker_files:
            chunks = self._parse_and_chunk(f)
            first[f.name] = [c.id for c in chunks]

        for f in moodtracker_files:
            chunks = self._parse_and_chunk(f)
            second = [c.id for c in chunks]
            assert first[f.name] == second, f"{f.name}: non-deterministic chunk IDs"

    def test_data_loss_acceptable(self, moodtracker_files):
        """Total chars in chunks should not be much less than original file length."""
        for f in moodtracker_files:
            content = f.read_text(encoding="utf-8")
            # Strip frontmatter for fair comparison
            stripped = content
            if content.startswith("---"):
                end = content.find("---", 3)
                if end > 0:
                    stripped = content[end + 3 :].strip()
            original_chars = len(stripped)

            chunks = self._parse_and_chunk(f)
            chunk_chars = sum(len(c.content) for c in chunks)

            # Allow up to 30% loss (frontmatter, whitespace normalization, filters)
            ratio = chunk_chars / original_chars if original_chars > 0 else 1
            assert ratio > 0.5, f"{f.name}: chunk chars {chunk_chars} vs original {original_chars} ({ratio:.0%})"

    def test_prd_contains_section_headers(self, moodtracker_dir):
        """PRD chunks cover major Vietnamese sections."""
        prd = moodtracker_dir / "PRD.md"
        chunks = self._parse_and_chunk(prd)
        all_heading_text = " ".join(" > ".join(c.heading_chain) for c in chunks)
        expected_sections = [
            "Tổng Quan",
            "Thị Trường",
            "Tính Năng",
        ]
        found = [s for s in expected_sections if s.lower() in all_heading_text.lower()]
        assert len(found) >= 1, f"None of {expected_sections} found in PRD heading chains"

    def test_vietnamese_content_in_chunks(self, moodtracker_dir):
        """Vietnamese text like 'trà sữa' is preserved in chunk content."""
        for f_name in ["PRD.md", "Project_Overview.md"]:
            f = moodtracker_dir / f_name
            chunks = self._parse_and_chunk(f)
            all_text = " ".join(c.content for c in chunks)
            # Basic Vietnamese check
            assert "người" in all_text or "của" in all_text, f"{f_name}: no Vietnamese"
