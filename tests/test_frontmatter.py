from pathlib import Path
from mcp_markdown_rag.ingest.frontmatter import parse_frontmatter


class TestFrontmatter:
    def test_extract_title_tags_date(self):
        content = """---
title: My Document
tags: [guide, tutorial]
date: 2024-01-15
---

# Body"""
        fm, body = parse_frontmatter(content)
        assert fm.title == "My Document"
        assert "guide" in fm.tags
        assert "tutorial" in fm.tags
        assert fm.date == "2024-01-15"

    def test_no_frontmatter_returns_defaults(self):
        content = "# Just a heading\n\nSome text."
        fm, body = parse_frontmatter(content)
        assert fm.title is None
        assert fm.tags == []
        assert fm.date is None

    def test_empty_frontmatter(self):
        content = "---\n---\n\n# Content"
        fm, body = parse_frontmatter(content)
        assert fm.title is None

    def test_tags_as_string(self):
        content = """---
title: Tags
tags: guide, tutorial, python
---

# Content"""
        fm, body = parse_frontmatter(content)
        assert "guide" in fm.tags
        assert "tutorial" in fm.tags
        assert "python" in fm.tags

    def test_extra_fields_preserved(self):
        content = """---
title: Doc
custom_field: value
nested:
  key: val
---

# Body"""
        fm, body = parse_frontmatter(content)
        assert fm.title == "Doc"
        assert fm.extra["custom_field"] == "value"
        assert fm.extra["nested"]["key"] == "val"

    def test_body_stripped_of_frontmatter(self):
        content = """---
title: Test
---

# Heading

Paragraph."""
        fm, body = parse_frontmatter(content)
        assert "# Heading" in body
        assert "Paragraph" in body
        assert "title: Test" not in body

    def test_malformed_yaml_returns_defaults(self):
        content = "---\n{{invalid yaml\n---\n\n# Body"
        fm, body = parse_frontmatter(content)
        assert fm.title is None
        assert "# Body" in body

    def test_vietnamese_frontmatter(self):
        content = """---
title: Dự án MoodTracker
tags: [cảm xúc, tâm trạng, tiếng-việt]
---

# Nội dung"""
        fm, body = parse_frontmatter(content)
        assert fm.title == "Dự án MoodTracker"
        assert "cảm xúc" in fm.tags
        assert "tâm trạng" in fm.tags
