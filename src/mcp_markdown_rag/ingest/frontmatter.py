import re
import yaml
from typing import Optional
from mcp_markdown_rag.models import Frontmatter


FRONTMATTER_PATTERN = re.compile(r"^---\s*\n(.*?)\n---\s*\n", re.DOTALL)


def parse_frontmatter(content: str) -> tuple[Frontmatter, str]:
    match = FRONTMATTER_PATTERN.match(content)
    if not match:
        return Frontmatter(), content

    yaml_block = match.group(1)
    body = content[match.end():]

    try:
        metadata = yaml.safe_load(yaml_block) or {}
    except Exception:
        metadata = {}

    if not isinstance(metadata, dict):
        return Frontmatter(), body

    tags_raw = metadata.get("tags", [])
    if isinstance(tags_raw, str):
        tags = [t.strip() for t in tags_raw.split(",") if t.strip()]
    elif isinstance(tags_raw, list):
        tags = [str(t) for t in tags_raw]
    else:
        tags = []

    known_keys = {"title", "tags", "date"}
    extra = {k: v for k, v in metadata.items() if k not in known_keys}

    raw_date = metadata.get("date")
    date_str = None
    if raw_date is not None:
        if isinstance(raw_date, str):
            date_str = raw_date
        elif isinstance(raw_date, (int, float)):
            date_str = str(int(raw_date))
        else:
            date_str = str(raw_date)

    fm = Frontmatter(
        title=str(metadata["title"]) if isinstance(metadata.get("title"), str) else None,
        tags=tags,
        date=date_str,
        extra=extra,
    )
    return fm, body.strip()
