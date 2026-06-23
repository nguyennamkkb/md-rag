import re
from pathlib import Path
from typing import Optional
from mcp_markdown_rag.models import ExtractedLink, LinkType


class LinkExtractor:
    RELATIVE_PATTERN = re.compile(r"\[([^\]]+)\]\(([^)]+)\)")
    WIKILINK_PATTERN = re.compile(r"\[\[([^\]]+)\]\]")
    EXTERNAL_PATTERN = re.compile(r"^https?://")
    ANCHOR_PATTERN = re.compile(r"^(.+\.(?:md|html)?)(#.+)?$", re.IGNORECASE)

    def __init__(self, workspace_root: Optional[Path] = None):
        self.workspace_root = workspace_root

    def extract(
        self,
        content: str,
        source_file: str,
        workspace_root: Optional[Path] = None,
    ) -> list[ExtractedLink]:
        root = workspace_root or self.workspace_root
        links = []
        source_dir = Path(source_file).parent

        for match in self.RELATIVE_PATTERN.finditer(content):
            display, target = match.group(1), match.group(2)
            link = self._resolve_relative(
                target, display, source_file, source_dir, root, match.start(), content
            )
            if link:
                links.append(link)

        for match in self.WIKILINK_PATTERN.finditer(content):
            target = match.group(1)
            display = target
            if "|" in target:
                target, display = target.split("|", 1)

            anchor = None
            if "#" in target:
                target, anchor = target.split("#", 1)

            resolved_path = root / f"{target.strip()}.md" if root else Path(f"{target.strip()}.md")
            link_type = LinkType.WIKILINK if resolved_path.exists() else LinkType.UNRESOLVED

            links.append(
                ExtractedLink(
                    source_file=source_file,
                    target_file=str(resolved_path),
                    link_type=link_type,
                    anchor=anchor,
                    display_text=display.strip(),
                    context=self._get_context(content, match.start()),
                )
            )

        return links

    def _resolve_relative(
        self,
        target: str,
        display: str,
        source_file: str,
        source_dir: Path,
        workspace_root: Optional[Path],
        pos: int,
        content: str,
    ) -> Optional[ExtractedLink]:
        if self.EXTERNAL_PATTERN.match(target):
            return None

        anchor = None
        path_part = target
        if "#" in target:
            path_part, anchor = target.split("#", 1)

        link_type = LinkType.RELATIVE
        if path_part.startswith("/"):
            if workspace_root:
                resolved = workspace_root / path_part.lstrip("/")
            else:
                resolved = Path(path_part.lstrip("/"))
            link_type = LinkType.ABSOLUTE
        else:
            resolved = (source_dir / path_part).resolve()

        if not resolved.exists():
            link_type = LinkType.UNRESOLVED

        return ExtractedLink(
            source_file=source_file,
            target_file=str(resolved),
            link_type=link_type,
            anchor=anchor,
            display_text=display,
            context=self._get_context(content, pos),
        )

    def _get_context(self, content: str, pos: int, window: int = 100) -> str:
        start = max(0, pos - window)
        end = min(len(content), pos + window)
        return content[start:end].strip()


def extract_links_from_markdown(
    content: str,
    source_file: str,
    workspace_root: Optional[Path] = None,
) -> list[ExtractedLink]:
    extractor = LinkExtractor(workspace_root)
    return extractor.extract(content, source_file, workspace_root)
