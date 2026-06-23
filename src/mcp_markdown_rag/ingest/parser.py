import re
from pathlib import Path
from typing import Optional
from markdown_it import MarkdownIt
from mdit_py_plugins.front_matter import front_matter_plugin
from mdit_py_plugins.container import container_plugin
from mdit_py_plugins.footnote import footnote_plugin

from mcp_markdown_rag.models import Document, Frontmatter
from mcp_markdown_rag.ingest.frontmatter import parse_frontmatter


WIKILINK_PATTERN = re.compile(r"\[\[([^\]]+)\]\]")


def _preprocess_wikilinks(content: str) -> str:
    def replace(match):
        target = match.group(1)
        if "#" in target:
            name, anchor = target.split("#", 1)
            anchor_slug = anchor.lower().replace(" ", "-")
            anchor_slug = re.sub(r"[^a-zA-Z0-9\-_]", "", anchor_slug)
            return f"[{target}]({name}.md#{anchor_slug})"
        if "|" in target:
            display, target = target.split("|", 1)
            return f"[{display}]({target.strip()}.md)"
        return f"[{target}]({target}.md)"

    return re.sub(WIKILINK_PATTERN, replace, content)


def _get_wikilinks_from_raw(content: str) -> list[dict]:
    links = []
    for match in WIKILINK_PATTERN.finditer(content):
        target = match.group(1)
        display = target
        if "|" in target:
            target, display = target.split("|", 1)
        anchor = None
        if "#" in target:
            target, anchor = target.split("#", 1)
        links.append({"target": target.strip(), "display": display.strip(), "anchor": anchor})
    return links


class MarkdownParser:
    def __init__(self):
        self.md = (
            MarkdownIt("commonmark", {"html": True, "linkify": True, "typographer": True})
            .use(front_matter_plugin)
            .use(footnote_plugin)
            .use(container_plugin, name="warning")
            .use(container_plugin, name="note")
            .use(container_plugin, name="tip")
            .use(container_plugin, name="danger")
            .use(container_plugin, name="info")
            .enable(["table", "strikethrough"])
        )

    def parse(self, content: str, file_path: str) -> Document:
        wikilinks = _get_wikilinks_from_raw(content)
        processed = _preprocess_wikilinks(content)
        fm, body = parse_frontmatter(content)

        tokens = self.md.parse(processed)

        document = Document(
            file_path=file_path,
            file_name=Path(file_path).name,
            frontmatter=fm,
            content=body.strip(),
            raw_markdown=processed,
            sections=tokens,
        )

        link_data = []
        for wl in wikilinks:
            link_data.append(
                {
                    "source_file": file_path,
                    "target_file": wl["target"],
                    "anchor": wl["anchor"],
                    "display_text": wl["display"],
                    "link_type": "wikilink",
                }
            )
        document.links = link_data
        return document


def parse_markdown_file(file_path: Path) -> Document:
    content = file_path.read_text(encoding="utf-8")
    parser = MarkdownParser()
    return parser.parse(content, str(file_path))


def extract_plain_text(tokens: list) -> str:
    text_parts = []
    for token in tokens:
        if token.type == "inline":
            text_parts.append(token.content)
        elif token.type == "fence":
            text_parts.append(token.content)
        elif hasattr(token, "children") and token.children:
            text_parts.append(extract_plain_text(token.children))
    return " ".join(text_parts).strip()
