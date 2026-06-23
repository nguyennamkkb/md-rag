# Phase 1: Foundation + Parsing

> **Tuần 1** — Foundation, workspace manager, markdown parser, chunker, link extractor, CLI workspace commands.
>
> Nguồn: `MASTER_MCP_Markdown_RAG.md` §13 (Roadmap Week 1).

---

## 1. Mục tiêu

Thiết lập nền tảng dự án và pipeline parsing Markdown (`.md`) thành chunks có cấu trúc. Cuối tuần có thể parse MoodTracker/PRD.md thành chunks với metadata chính xác (heading chain, frontmatter, links).

---

## 2. Scope

### Trong scope

- Project structure + packaging (pyproject.toml, src layout, CLI entry)
- Workspace Manager: CRUD, registry, file locking
- Markdown Parser: md-it-py với plugins (frontmatter, callouts, footnotes, tables)
- Frontmatter Parser: YAML extraction với pydantic validation
- Link Extractor: regex-based, resolve relative paths + wikilinks
- Chunker: heading-tree + content-type preservation (code, table, callout)
- CLI: `workspace add/list/use/info/remove`

### Ngoài scope (sang phase sau)

- Embedding, vector store, FTS5 store, graph store → **Phase 2**
- Hybrid retrieval, MCP server → **Phase 3**
- E2E test trên MoodTracker → **Phase 4**

---

## 3. Deliverables

| # | Deliverable | Acceptance |
|---|---|---|
| 1 | Project structure với `src/` layout | `pip install -e .` chạy được |
| 2 | `pyproject.toml` với tất cả dependencies | Có thể `python -c "import mcp_markdown_rag"` |
| 3 | Pre-commit hooks (ruff, mypy) | `pre-commit run --all-files` pass |
| 4 | Workspace Manager hoàn chỉnh | `workspace add/list/use/info/remove` chạy đúng |
| 5 | Markdown Parser | Parse MoodTracker/PRD.md → AST đúng |
| 6 | Frontmatter Parser | Extract title, tags, date từ YAML |
| 7 | Link Extractor | Extract relative + wikilinks, resolve paths |
| 8 | Chunker | Heading-tree split, preserve code/table/callout |
| 9 | CLI workspace commands | Tất cả commands chạy đúng với --help rõ ràng |
| 10 | Test fixtures: parse MoodTracker files thành công | `pytest tests/test_parser.py` pass |

---

## 4. Task Breakdown

### 4.1. Project Setup (Day 1)

| ID | Task | File | Estimate |
|---|---|---|---|
| T1.1 | Tạo `src/mcp_markdown_rag/` layout | `src/mcp_markdown_rag/__init__.py` | 30m |
| T1.2 | Tạo `cli/` package với click | `cli/__init__.py`, `cli/main.py` | 1h |
| T1.3 | Viết `pyproject.toml` với hatchling | `pyproject.toml` | 1h |
| T1.4 | Tạo `tests/` structure | `tests/conftest.py`, `tests/__init__.py` | 30m |
| T1.5 | Setup `pre-commit` (ruff, mypy) | `.pre-commit-config.yaml` | 1h |
| T1.6 | Tạo `config.example.yaml` | `config.example.yaml` | 30m |
| T1.7 | Tạo `.gitignore` bổ sung (data/, *.db, __pycache__) | `.gitignore` | 15m |
| T1.8 | Verify `pip install -e .` chạy được | - | 30m |

### 4.2. Pydantic Models (Day 1-2)

| ID | Task | File | Estimate |
|---|---|---|---|
| T1.9 | Models cho Chunk, Document, Heading | `src/mcp_markdown_rag/models.py` | 1.5h |
| T1.10 | Models cho Workspace, WorkspaceConfig | `src/mcp_markdown_rag/models.py` | 1h |
| T1.11 | Models cho ExtractedLink, LinkType enum | `src/mcp_markdown_rag/models.py` | 1h |
| T1.12 | Models cho Frontmatter (generic + strict) | `src/mcp_markdown_rag/models.py` | 1h |

### 4.3. Workspace Manager (Day 2-3)

| ID | Task | File | Estimate |
|---|---|---|---|
| T1.13 | `WorkspaceRegistry`: discover workspaces | `src/mcp_markdown_rag/workspace/registry.py` | 1.5h |
| T1.14 | `WorkspaceManager.add()`: tạo workspace mới | `src/mcp_markdown_rag/workspace/manager.py` | 2h |
| T1.15 | `WorkspaceManager.list()`: list all | `src/mcp_markdown_rag/workspace/manager.py` | 30m |
| T1.16 | `WorkspaceManager.use()`: set active | `src/mcp_markdown_rag/workspace/manager.py` | 1h |
| T1.17 | `WorkspaceManager.info()`: get details | `src/mcp_markdown_rag/workspace/manager.py` | 30m |
| T1.18 | `WorkspaceManager.remove()`: delete (giữ files) | `src/mcp_markdown_rag/workspace/manager.py` | 1h |
| T1.19 | File locking với `fcntl` | `src/mcp_markdown_rag/workspace/lock.py` | 1.5h |
| T1.20 | Persist active workspace vào global state | `src/mcp_markdown_rag/workspace/manager.py` | 1h |

### 4.4. Config Loader (Day 3)

| ID | Task | File | Estimate |
|---|---|---|---|
| T1.21 | Hierarchical config loader (YAML + env) | `src/mcp_markdown_rag/config.py` | 2h |
| T1.22 | Merge global + workspace + CLI flags | `src/mcp_markdown_rag/config.py` | 1.5h |
| T1.23 | Validate config với pydantic | `src/mcp_markdown_rag/config.py` | 1h |
| T1.24 | Default config values | `src/mcp_markdown_rag/config.py` | 1h |

### 4.5. Markdown Parser (Day 4)

| ID | Task | File | Estimate |
|---|---|---|---|
| T1.25 | Setup md-it-py với plugins | `src/mcp_markdown_rag/ingest/parser.py` | 2h |
| T1.26 | Pre-process wikilinks (regex thay standard links) | `src/mcp_markdown_rag/ingest/parser.py` | 1.5h |
| T1.27 | Post-process AST → Document structure | `src/mcp_markdown_rag/ingest/parser.py` | 2h |
| T1.28 | Extract code blocks với language tag | `src/mcp_markdown_rag/ingest/parser.py` | 1h |
| T1.29 | Extract tables giữ structure | `src/mcp_markdown_rag/ingest/parser.py` | 1h |
| T1.30 | Extract callouts với type | `src/mcp_markdown_rag/ingest/parser.py` | 1h |

### 4.6. Frontmatter Parser (Day 4-5)

| ID | Task | File | Estimate |
|---|---|---|---|
| T1.31 | YAML parsing với python-frontmatter | `src/mcp_markdown_rag/ingest/frontmatter.py` | 1.5h |
| T1.32 | Pydantic validation cho known fields | `src/mcp_markdown_rag/ingest/frontmatter.py` | 1.5h |
| T1.33 | Pass-through unknown fields | `src/mcp_markdown_rag/ingest/frontmatter.py` | 1h |
| T1.34 | Handle missing/malformed frontmatter | `src/mcp_markdown_rag/ingest/frontmatter.py` | 1h |

### 4.7. Link Extractor (Day 5)

| ID | Task | File | Estimate |
|---|---|---|---|
| T1.35 | Regex cho `[text](./file.md)` | `src/mcp_markdown_rag/ingest/links.py` | 1.5h |
| T1.36 | Regex cho `[[WikiLink]]` variants | `src/mcp_markdown_rag/ingest/links.py` | 1.5h |
| T1.37 | Resolve relative paths từ source file | `src/mcp_markdown_rag/ingest/links.py` | 1.5h |
| T1.38 | Resolve wikilinks với workspace root | `src/mcp_markdown_rag/ingest/links.py` | 1.5h |
| T1.39 | Handle external URLs (skip) | `src/mcp_markdown_rag/ingest/links.py` | 30m |
| T1.40 | Handle missing target files (mark unresolved) | `src/mcp_markdown_rag/ingest/links.py` | 1h |
| T1.41 | Extract surrounding context (±100 chars) | `src/mcp_markdown_rag/ingest/links.py` | 1h |

### 4.8. Chunker (Day 6-7)

| ID | Task | File | Estimate |
|---|---|---|---|
| T1.42 | Walking AST → build heading hierarchy | `src/mcp_markdown_rag/ingest/chunker.py` | 2h |
| T1.43 | Split on H2 (primary) và H3 (secondary) | `src/mcp_markdown_rag/ingest/chunker.py` | 2h |
| T1.44 | Apply max_tokens (800) / min_tokens (50) | `src/mcp_markdown_rag/ingest/chunker.py` | 1.5h |
| T1.45 | Overlap 80 tokens giữa chunks | `src/mcp_markdown_rag/ingest/chunker.py` | 1.5h |
| T1.46 | Preserve code blocks intact | `src/mcp_markdown_rag/ingest/chunker.py` | 1h |
| T1.47 | Preserve tables intact | `src/mcp_markdown_rag/ingest/chunker.py` | 1h |
| T1.48 | Preserve callouts as part of parent | `src/mcp_markdown_rag/ingest/chunker.py` | 1h |
| T1.49 | Token counting với tiktoken | `src/mcp_markdown_rag/ingest/chunker.py` | 1h |
| T1.50 | Generate chunk_id (deterministic) | `src/mcp_markdown_rag/ingest/chunker.py` | 1h |
| T1.51 | Build chunk metadata (heading_chain, char_count, ...) | `src/mcp_markdown_rag/ingest/chunker.py` | 1.5h |

### 4.9. CLI Commands (Day 7)

| ID | Task | File | Estimate |
|---|---|---|---|
| T1.52 | CLI entry point với click | `cli/main.py` | 1h |
| T1.53 | `workspace add <name> <path>` command | `cli/workspace.py` | 1.5h |
| T1.54 | `workspace list` command | `cli/workspace.py` | 1h |
| T1.55 | `workspace use <name>` command | `cli/workspace.py` | 1h |
| T1.56 | `workspace info [name]` command | `cli/workspace.py` | 1h |
| T1.57 | `workspace remove <name>` command | `cli/workspace.py` | 1h |
| T1.58 | Rich output cho CLI (tables, colors) | `cli/workspace.py` | 1.5h |

### 4.10. Tests (Day 7-8)

| ID | Task | File | Estimate |
|---|---|---|---|
| T1.59 | Test fixtures: copy MoodTracker/*.md vào tests/ | `tests/fixtures/sample_docs/` | 30m |
| T1.60 | Test models (Pydantic validation) | `tests/test_models.py` | 1h |
| T1.61 | Test workspace manager CRUD | `tests/test_workspace.py` | 2h |
| T1.62 | Test config loader (hierarchical) | `tests/test_config.py` | 1.5h |
| T1.63 | Test markdown parser | `tests/test_parser.py` | 2h |
| T1.64 | Test frontmatter parser | `tests/test_frontmatter.py` | 1h |
| T1.65 | Test link extractor (relative + wikilinks) | `tests/test_links.py` | 2h |
| T1.66 | Test chunker (heading tree, content types) | `tests/test_chunker.py` | 2h |
| T1.67 | Test CLI workspace commands | `tests/test_cli_workspace.py` | 1.5h |

---

## 5. Files to create

```
mcp-markdown-rag/
├── pyproject.toml
├── README.md
├── config.example.yaml
├── .pre-commit-config.yaml
├── .gitignore
├── src/mcp_markdown_rag/
│   ├── __init__.py
│   ├── models.py
│   ├── config.py
│   ├── workspace/
│   │   ├── __init__.py
│   │   ├── manager.py
│   │   ├── registry.py
│   │   └── lock.py
│   └── ingest/
│       ├── __init__.py
│       ├── parser.py
│       ├── chunker.py
│       ├── frontmatter.py
│       └── links.py
├── cli/
│   ├── __init__.py
│   ├── main.py
│   └── workspace.py
└── tests/
    ├── __init__.py
    ├── conftest.py
    ├── fixtures/
    │   └── sample_docs/
    │       ├── with-frontmatter.md
    │       ├── with-wikilinks.md
    │       ├── with-callouts.md
    │       ├── with-tables.md
    │       └── mood-tracker-mini/
    │           ├── PRD.md
    │           ├── Functional_Requirements.md
    │           └── Use_Cases.md
    ├── test_models.py
    ├── test_workspace.py
    ├── test_config.py
    ├── test_parser.py
    ├── test_frontmatter.py
    ├── test_links.py
    ├── test_chunker.py
    └── test_cli_workspace.py
```

---

## 6. Key Code Snippets (reference)

### 6.1 Pydantic Models (skeleton)

```python
# src/mcp_markdown_rag/models.py
from pydantic import BaseModel, Field
from enum import Enum
from datetime import datetime
from typing import Optional

class ContentType(str, Enum):
    PROSE = "prose"
    CODE = "code"
    TABLE = "table"
    CALLOUT = "callout"
    MIXED = "mixed"
    LIST = "list"

class LinkType(str, Enum):
    RELATIVE = "relative"
    ABSOLUTE = "absolute"
    WIKILINK = "wikilink"
    EXTERNAL = "external"
    UNRESOLVED = "unresolved"

class Frontmatter(BaseModel):
    title: Optional[str] = None
    tags: list[str] = Field(default_factory=list)
    date: Optional[str] = None
    extra: dict = Field(default_factory=dict)

class ExtractedLink(BaseModel):
    source_file: str
    source_chunk_id: Optional[str] = None
    target_file: str
    link_type: LinkType
    anchor: Optional[str] = None
    display_text: str
    context: str = ""

class Chunk(BaseModel):
    id: str
    workspace: str
    file_path: str
    file_name: str
    heading_chain: list[str]
    heading_level: int
    content: str
    content_preview: str
    content_hash: str
    frontmatter: Frontmatter
    content_type: ContentType
    code_languages: list[str] = Field(default_factory=list)
    char_count: int
    token_count: int
    chunk_index: int
    total_chunks: int
    links: list[ExtractedLink] = Field(default_factory=list)
    linked_files: list[str] = Field(default_factory=list)
    created_at: datetime
    updated_at: datetime

class Document(BaseModel):
    file_path: str
    file_name: str
    frontmatter: Frontmatter
    content: str
    raw_markdown: str
    chunks: list[Chunk] = Field(default_factory=list)
    links: list[ExtractedLink] = Field(default_factory=list)
    last_modified: datetime

class WorkspaceInfo(BaseModel):
    name: str
    display_name: str
    path: str
    file_count: int = 0
    chunk_count: int = 0
    last_indexed: Optional[datetime] = None
    mode: str = "hybrid"
    created_at: datetime
```

### 6.2 Workspace Manager (skeleton)

```python
# src/mcp_markdown_rag/workspace/manager.py
import fcntl
from pathlib import Path
from datetime import datetime
from mcp_markdown_rag.models import WorkspaceInfo

class WorkspaceManager:
    def __init__(self, root: Path = Path("~/.mcp-markdown-rag/workspaces").expanduser()):
        self.root = root
        self.root.mkdir(parents=True, exist_ok=True)
        self._active_file = root.parent / "active_workspace"
    
    def add(self, name: str, path: str, config_path: str = None) -> WorkspaceInfo:
        ws_dir = self.root / name
        ws_dir.mkdir(parents=True, exist_ok=True)
        (ws_dir / "index").mkdir(exist_ok=True)
        # Write default config
        if not (ws_dir / "config.yaml").exists():
            (ws_dir / "config.yaml").write_text(self._default_config(path))
        return WorkspaceInfo(
            name=name,
            display_name=name,
            path=path,
            created_at=datetime.now()
        )
    
    def list(self) -> list[WorkspaceInfo]:
        workspaces = []
        for ws_dir in self.root.iterdir():
            if ws_dir.is_dir():
                workspaces.append(self._load_info(ws_dir))
        return workspaces
    
    def use(self, name: str) -> str:
        if not (self.root / name).exists():
            raise ValueError(f"Workspace '{name}' not found")
        self._active_file.write_text(name)
        return name
    
    def get_active(self) -> Optional[str]:
        if self._active_file.exists():
            return self._active_file.read_text().strip()
        return None
    
    def info(self, name: str = None) -> WorkspaceInfo:
        target = name or self.get_active()
        if not target:
            raise ValueError("No active workspace")
        return self._load_info(self.root / target)
    
    def remove(self, name: str) -> bool:
        ws_dir = self.root / name
        if not ws_dir.exists():
            return False
        # Don't delete source files, only index/config
        import shutil
        shutil.rmtree(ws_dir)
        return True
    
    def _load_info(self, ws_dir: Path) -> WorkspaceInfo:
        # Load from config.yaml
        ...
    
    def _default_config(self, watch_path: str) -> str:
        return f"""
workspace:
  name: {ws_dir.name}
  display_name: {ws_dir.name}
watch:
  paths:
    - {watch_path}
  patterns: ["*.md"]
mode: hybrid
"""
```

### 6.3 Markdown Parser (skeleton)

```python
# src/mcp_markdown_rag/ingest/parser.py
from markdown_it import MarkdownIt
from mdit_py_plugins.anchors import anchors
from mdit_py_plugins.front_matter import front_matter
from mdit_py_plugins.container import container
from mdit_py_plugins.footnote import footnote

class MarkdownParser:
    def __init__(self):
        self.md = (
            MarkdownIt("commonmark", {"html": True, "linkify": True, "typographer": True})
            .use(front_matter)
            .use(footnote)
            .use(container, {"name": "warning"})
            .use(container, {"name": "note"})
            .use(container, {"name": "tip"})
            .use(container, {"name": "danger"})
            .use(container, {"name": "info"})
            .use(anchors, {"permalink": False})
            .enable(["table", "strikethrough", "tasklist"])
        )
    
    def parse(self, content: str, file_path: str) -> Document:
        # Pre-process: replace wikilinks
        content = self._preprocess_wikilinks(content)
        
        # Parse
        tokens = self.md.parse(content)
        
        # Extract frontmatter
        frontmatter_data = self._extract_frontmatter(tokens)
        
        # Build document structure
        document = Document(
            file_path=file_path,
            file_name=Path(file_path).name,
            frontmatter=frontmatter_data,
            content="",
            raw_markdown=content,
            ...
        )
        
        return document
    
    def _preprocess_wikilinks(self, content: str) -> str:
        # [[WikiLink]] → [WikiLink](WikiLink.md)
        # [[Note#Heading]] → [Note#Heading](Note.md#heading)
        import re
        pattern = r'\[\[([^\]]+)\]\]'
        def replace(match):
            target = match.group(1)
            if "#" in target:
                name, anchor = target.split("#", 1)
                return f"[{target}]({name}.md#{anchor.lower().replace(' ', '-')})"
            return f"[{target}]({target}.md)"
        return re.sub(pattern, replace, content)
    
    def _extract_frontmatter(self, tokens) -> Frontmatter:
        ...
```

### 6.4 Link Extractor (skeleton)

```python
# src/mcp_markdown_rag/ingest/links.py
import re
from pathlib import Path
from mcp_markdown_rag.models import ExtractedLink, LinkType

class LinkExtractor:
    RELATIVE_PATTERN = re.compile(r'\[([^\]]+)\]\(([^)]+)\)')
    WIKILINK_PATTERN = re.compile(r'\[\[([^\]]+)\]\]')
    EXTERNAL_PATTERN = re.compile(r'^https?://')
    ANCHOR_PATTERN = re.compile(r'^(.+\.md)(#.+)?$')
    
    def extract(
        self,
        content: str,
        source_file: str,
        workspace_root: Path
    ) -> list[ExtractedLink]:
        links = []
        source_dir = Path(source_file).parent
        
        # Standard markdown links
        for match in self.RELATIVE_PATTERN.finditer(content):
            display, target = match.group(1), match.group(2)
            link = self._resolve_link(
                target, display, source_file, source_dir, workspace_root, LinkType.RELATIVE, content, match.start()
            )
            if link:
                links.append(link)
        
        # Wikilinks
        for match in self.WIKILINK_PATTERN.finditer(content):
            target = match.group(1)
            # Parse [[Target|Display]] or [[Target#Anchor]]
            display = target
            if "|" in target:
                target, display = target.split("|", 1)
            
            anchor = None
            if "#" in target:
                target, anchor = target.split("#", 1)
            
            target_path = workspace_root / f"{target}.md"
            link_type = LinkType.WIKILINK if target_path.exists() else LinkType.UNRESOLVED
            
            links.append(ExtractedLink(
                source_file=source_file,
                target_file=str(target_path),
                link_type=link_type,
                anchor=anchor,
                display_text=display,
                context=self._get_context(content, match.start())
            ))
        
        return links
    
    def _resolve_link(self, target, display, source_file, source_dir, workspace_root, link_type, content, pos):
        # Skip external
        if self.EXTERNAL_PATTERN.match(target):
            return None
        # Parse path and anchor
        anchor = None
        path_part = target
        if "#" in target:
            path_part, anchor = target.split("#", 1)
        # Resolve relative
        if path_part.startswith("/"):
            resolved = workspace_root / path_part.lstrip("/")
            link_type = LinkType.ABSOLUTE
        else:
            resolved = (source_dir / path_part).resolve()
            link_type = LinkType.RELATIVE
        if not resolved.exists():
            link_type = LinkType.UNRESOLVED
        return ExtractedLink(
            source_file=source_file,
            target_file=str(resolved),
            link_type=link_type,
            anchor=anchor,
            display_text=display,
            context=self._get_context(content, pos)
        )
    
    def _get_context(self, content: str, pos: int, window: int = 100) -> str:
        start = max(0, pos - window)
        end = min(len(content), pos + window)
        return content[start:end].strip()
```

---

## 7. Test Plan

### 7.1 Unit Tests

| Test | File | Description |
|---|---|---|
| `test_workspace_add_creates_dir` | `test_workspace.py` | Verify directory structure |
| `test_workspace_list_returns_all` | `test_workspace.py` | Verify list works |
| `test_workspace_use_sets_active` | `test_workspace.py` | Verify state file |
| `test_workspace_remove_only_index` | `test_workspace.py` | Verify source files preserved |
| `test_parser_handles_headings` | `test_parser.py` | H1-H6 parsed correctly |
| `test_parser_handles_code_fences` | `test_parser.py` | Code blocks extracted with language |
| `test_parser_handles_tables` | `test_parser.py` | Tables preserved |
| `test_parser_handles_callouts` | `test_parser.py` | Callouts detected |
| `test_parser_handles_task_lists` | `test_parser.py` | Checkbox parsed |
| `test_frontmatter_extracts_title_tags_date` | `test_frontmatter.py` | Standard fields |
| `test_frontmatter_handles_missing` | `test_frontmatter.py` | No frontmatter → defaults |
| `test_frontmatter_handles_extra_fields` | `test_frontmatter.py` | Custom fields preserved |
| `test_links_extract_relative` | `test_links.py` | `./file.md` resolved |
| `test_links_extract_wikilink` | `test_links.py` | `[[Note]]` resolved |
| `test_links_extract_external_skip` | `test_links.py` | `https://...` skipped |
| `test_links_unresolved_target` | `test_links.py` | Marked as UNRESOLVED |
| `test_chunker_splits_on_h2` | `test_chunker.py` | H2 = boundary |
| `test_chunker_preserves_code` | `test_chunker.py` | Code blocks intact |
| `test_chunker_respects_max_tokens` | `test_chunker.py` | Not exceed 800 |
| `test_chunker_overlap` | `test_chunker.py` | 80 token overlap |
| `test_chunker_metadata` | `test_chunker.py` | heading_chain, hashes, etc. |

### 7.2 Integration Test

```python
# tests/test_e2e_parsing.py
def test_parse_mood_tracker_prd():
    """Parse MoodTracker/PRD.md thành công với metadata đầy đủ."""
    parser = MarkdownParser()
    chunker = MarkdownChunker()
    link_extractor = LinkExtractor()
    
    prd_path = "tests/fixtures/sample_docs/mood-tracker-mini/PRD.md"
    content = Path(prd_path).read_text()
    
    # Parse
    document = parser.parse(content, prd_path)
    
    # Chunk
    chunks = chunker.chunk(document)
    
    # Extract links
    links = link_extractor.extract(content, prd_path, workspace_root=Path(prd_path).parent)
    
    # Assertions
    assert len(chunks) > 0
    assert all(c.heading_chain for c in chunks)
    assert all(c.content_hash for c in chunks)
    assert any(c.frontmatter.tags for c in chunks)
    assert len(links) > 0
```

---

## 8. Acceptance Criteria

Phase 1 hoàn thành khi:

- [ ] `pip install -e .` chạy thành công từ source
- [ ] `mcp-markdown-rag --help` hiển thị đầy đủ commands
- [ ] `mcp-markdown-rag workspace add mood-tracker ./MoodTracker` tạo workspace thành công
- [ ] `mcp-markdown-rag workspace list` liệt kê workspaces
- [ ] `mcp-markdown-rag workspace use mood-tracker` switch active
- [ ] `mcp-markdown-rag workspace info` hiển thị thông tin
- [ ] `mcp-markdown-rag workspace remove <name>` xóa (giữ source files)
- [ ] Tất cả tests pass (`pytest tests/`)
- [ ] Coverage ≥ 80% cho Phase 1 modules
- [ ] Pre-commit hooks pass (ruff, mypy)
- [ ] Parse MoodTracker/PRD.md thành công → chunks có metadata đầy đủ
- [ ] Code được review và không có TODO blockers

---

## 9. Risks & Mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| md-it-py không parse được complex markdown | Parser fail | Dùng markdown-it-py có plugin ecosystem rộng; fallback regex cho edge cases |
| Wikilink regex conflict với code blocks | False positives | Parse wikilinks trong code blocks trước khi extract |
| File locking fail trên macOS | Concurrent access issues | Dùng `fcntl.flock` (POSIX), test trên macOS |
| Heading hierarchy phức tạp (skip levels) | Chunk boundaries sai | Track parent chain, không assume strict hierarchy |
| Vietnamese frontmatter với special chars | YAML parse fail | Validate với pydantic, fallback to string |

---

## 10. Dependencies

**Python packages (Phase 1):**

```toml
[project]
dependencies = [
    "mcp[cli]>=1.0.0",           # MCP SDK (chỉ dùng type definitions ở Phase 1)
    "markdown-it-py>=3.0.0",
    "mdit-py-plugins>=0.4.0",
    "python-frontmatter>=1.1.0",
    "pydantic>=2.0",
    "click>=8.0",
    "pyyaml>=6.0",
    "rich>=13.0",
    "tiktoken>=0.5",
    "tenacity>=8.0",
]
```

**Có thể bổ sung Phase 2:** `chromadb`, `sentence-transformers`, `watchdog`

---

## 11. Out of Scope (rõ ràng)

- ❌ Vector store / embeddings → **Phase 2**
- ❌ File watcher / auto-indexing → **Phase 2**
- ❌ FTS5 / Graph store → **Phase 2**
- ❌ Retrieval / search → **Phase 3**
- ❌ MCP server tools → **Phase 3**
- ❌ Cross-encoder reranker → **Phase 3**
- ❌ Query expansion → **Phase 3**
- ❌ Test trên toàn bộ MoodTracker (7 files) → **Phase 4**

---

## 12. Definition of Done

Phase 1 được coi là DONE khi:

1. Tất cả tasks T1.1 → T1.67 hoàn thành
2. Tất cả deliverables đạt acceptance
3. Code coverage ≥ 80% cho Phase 1 modules
4. Pre-commit hooks pass
5. Có thể parse MoodTracker/PRD.md thành chunks có metadata đầy đủ
6. CLI workspace commands hoạt động đúng
7. Commit + push code lên git
8. Update MASTER document nếu có thay đổi architecture

---

## 13. References

- `MASTER_MCP_Markdown_RAG.md` §4 (Markdown Processing Pipeline)
- `MASTER_MCP_Markdown_RAG.md` §11 (Cấu trúc package)
- `MASTER_MCP_Markdown_RAG.md` §13 (Roadmap Week 1)
- [markdown-it-py docs](https://github.com/executablebooks/markdown-it-py)
- [mdit-py-plugins](https://github.com/executablebooks/mdit-py-plugins)
- [python-frontmatter](https://python-frontmatter.readthedocs.io/)
- [Pydantic v2](https://docs.pydantic.dev/latest/)
- [Click documentation](https://click.palletsprojects.com/)
