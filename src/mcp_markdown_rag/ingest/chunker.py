import hashlib
import re
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

import tiktoken

from mcp_markdown_rag.models import Chunk, ContentType, Document

_TOKENIZER = None


def _get_tokenizer():
    global _TOKENIZER
    if _TOKENIZER is None:
        try:
            _TOKENIZER = tiktoken.get_encoding("cl100k_base")
        except Exception:
            _TOKENIZER = None
    return _TOKENIZER


def count_tokens(text: str) -> int:
    tok = _get_tokenizer()
    if tok:
        return len(tok.encode(text))
    return len(text.split())


def compute_hash(file_path: str, heading_chain: list[str], content: str) -> str:
    canonical = f"{file_path}|{' > '.join(heading_chain)}|{content}"
    return f"sha256:{hashlib.sha256(canonical.encode()).hexdigest()[:16]}"


def detect_content_type(text: str, language: Optional[str] = None) -> ContentType:
    if language:
        return ContentType.CODE
    stripped = text.strip()
    if stripped.startswith("|") and "|" in stripped[1:]:
        lines = stripped.split("\n")
        pipe_counts = [line.count("|") for line in lines if line.strip()]
        if pipe_counts and min(pipe_counts) >= 2:
            return ContentType.TABLE
    if stripped.startswith("> "):
        return ContentType.CALLOUT
    if any(stripped.startswith(p) for p in ["- ", "* ", "+ ", "1. ", "2. "]):
        return ContentType.LIST
    return ContentType.PROSE


def make_chunk_id(file_path: str, heading_chain: list[str], index: int) -> str:
    stem = Path(file_path).stem.lower().replace(" ", "-").replace("_", "-")
    safe_heading = heading_chain[-1].lower().replace(" ", "-")[:30] if heading_chain else "no-heading"
    safe_heading = re.sub(r"[^a-zA-Z0-9\-]", "", safe_heading)
    return f"{stem}_{safe_heading}_{index}"


class MarkdownChunker:
    def __init__(
        self,
        max_tokens: int = 800,
        min_tokens: int = 2,
        overlap_tokens: int = 80,
        split_on_levels: Optional[list[str]] = None,
    ):
        self.max_tokens = max_tokens
        self.min_tokens = min_tokens
        self.overlap_tokens = overlap_tokens
        self.split_on_levels = split_on_levels or ["##", "###"]
        self._heading_level_map = {"#": 1, "##": 2, "###": 3, "####": 4, "#####": 5, "######": 6}

    def chunk(self, document: Document) -> list[Chunk]:
        lines = document.content.split("\n")
        sections = self._split_into_sections(lines)

        chunks = []
        current_content: list[str] = []
        current_heading_chain: list[str] = [document.file_name]
        current_heading_level = 0
        chunk_index = 0

        for section in sections:
            heading_mark = section.get("heading_mark")
            heading_text = section.get("heading_text")
            section_lines = section.get("lines", [])

            if heading_mark and heading_text:
                level = self._heading_level_map.get(heading_mark, 2)
                split_level = self._heading_level_map.get(self.split_on_levels[0], 2)

                is_split = level <= split_level

                if is_split:
                    if current_content:
                        chunk = self._build_chunk(
                            current_content,
                            current_heading_chain,
                            current_heading_level,
                            document,
                            chunk_index,
                        )
                        if chunk:
                            chunks.append(chunk)
                            chunk_index += 1
                            current_content = []
                    current_heading_chain = [document.file_name, heading_text]
                    current_heading_level = level
                else:
                    current_content.append(f"{heading_mark} {heading_text}")

                section_lines = self._strip_blank_edges(section_lines)
                if not any(line.strip() for line in section_lines):
                    continue
                current_content.extend(section_lines)
                continue

            else:
                section_lines = self._strip_blank_edges(section_lines)
                if not any(line.strip() for line in section_lines):
                    continue
                if current_content and self._would_exceed_max(current_content, section_lines):
                    chunk = self._build_chunk(
                        current_content,
                        current_heading_chain,
                        current_heading_level,
                        document,
                        chunk_index,
                    )
                    if chunk:
                        chunks.append(chunk)
                        chunk_index += 1
                    current_content = self._get_overlap(current_content)
                current_content.extend(section_lines)

        if current_content:
            chunk = self._build_chunk(
                current_content,
                current_heading_chain,
                current_heading_level,
                document,
                chunk_index,
            )
            if chunk:
                chunks.append(chunk)

        total = len(chunks)
        for i, c in enumerate(chunks):
            c.chunk_index = i
            c.total_chunks = total

        return chunks

    def _split_into_sections(self, lines: list[str]) -> list[dict]:
        sections = []
        current_lines: list[str] = []

        for line in lines:
            heading_match = re.match(r"^(#{1,6})\s+(.+)$", line)
            if heading_match:
                if current_lines:
                    blank_section: dict[str, Any] = {"heading_mark": None, "heading_text": None, "lines": current_lines}
                    sections.append(blank_section)
                    current_lines = []
                section: dict[str, Any] = {
                    "heading_mark": heading_match.group(1),
                    "heading_text": heading_match.group(2).strip(),
                    "lines": [],
                }
                sections.append(section)
            else:
                current_lines.append(line)

        if current_lines:
            final_section: dict[str, Any] = {"heading_mark": None, "heading_text": None, "lines": current_lines}
            sections.append(final_section)

        return sections

    def _would_exceed_max(self, current: list[str], new_lines: list[str]) -> bool:
        current_text = "\n".join(current)
        new_text = "\n".join(new_lines)
        combined = current_text + "\n" + new_text if current_text else new_text
        return count_tokens(combined) > self.max_tokens

    def _get_overlap(self, current: list[str]) -> list[str]:
        if not current:
            return []
        joined = "\n".join(current)
        chars = list(joined)
        overlap_chars = self.overlap_tokens * 4
        if len(chars) > overlap_chars:
            overlap = "".join(chars[-overlap_chars:])
            overlap_lines = overlap.split("\n")
            if len(overlap_lines) > 3:
                return overlap_lines
        return current[-3:] if len(current) >= 3 else current

    @staticmethod
    def _strip_blank_edges(lines: list[str]) -> list[str]:
        start = 0
        while start < len(lines) and not lines[start].strip():
            start += 1
        end = len(lines)
        while end > start and not lines[end - 1].strip():
            end -= 1
        return lines[start:end] if start < end else []

    def _build_chunk(
        self,
        content_lines: list[str],
        heading_chain: list[str],
        heading_level: int,
        document: Document,
        chunk_index: int,
    ) -> Optional[Chunk]:
        content = "\n".join(content_lines).strip()
        if not content:
            return None

        token_count = count_tokens(content)
        if token_count < self.min_tokens:
            return None

        content_hash = compute_hash(document.file_path, heading_chain, content)
        char_count = len(content)
        content_preview = content[:150].replace("\n", " ").strip()

        ct = detect_content_type(content)

        code_langs = []
        if ct == ContentType.CODE:
            first_line = content.strip().split("\n")[0] if content else ""
            if first_line.startswith("```"):
                lang = first_line[3:].strip().split()[0] if len(first_line) > 3 else ""
                if lang:
                    code_langs.append(lang)

        linked_files = []
        for link in document.links:
            if isinstance(link, dict):
                if link.get("source_file") == document.file_path:
                    linked_files.append(link.get("target_file", ""))
            else:
                linked_files.append(link.target_file)

        chunk_id = make_chunk_id(document.file_path, heading_chain, chunk_index)

        return Chunk(
            id=chunk_id,
            workspace="",
            file_path=document.file_path,
            file_name=document.file_name,
            heading_chain=heading_chain,
            heading_level=heading_level,
            content=content,
            content_preview=content_preview,
            content_hash=content_hash,
            frontmatter=document.frontmatter,
            content_type=ct,
            code_languages=code_langs,
            char_count=char_count,
            token_count=token_count,
            chunk_index=chunk_index,
            total_chunks=0,
            linked_files=list(set(linked_files)),
            created_at=datetime.now(),
            updated_at=datetime.now(),
        )
