# MASTER: MCP-Markdown-RAG

> Hệ thống RAG chuyên nghiệp cho tài liệu Markdown, tích hợp qua MCP (Model Context Protocol) để AI agents tự động index và truy xuất nội dung. Hỗ trợ multi-workspace (mỗi project là 1 workspace riêng biệt) và knowledge graph (follow markdown links).

---

## 1. Mục tiêu & Phạm vi

### 1.1 Mục tiêu chính

| # | Mục tiêu | Mô tả |
|---|---|---|
| 1 | **Context-aware** | Không cắt chữ theo độ dài — hiểu cấu trúc tài liệu (heading tree, code blocks, tables, callouts) |
| 2 | **Resource flexibility** | Chạy mượt trên CPU-only laptop lẫn Mac Apple Silicon. Có 2 mode: AI (hybrid) và No-AI (keyword only) |
| 3 | **Plug & Play** | Tích hợp qua MCP chuẩn — Claude Desktop, Cursor, VS Code kết nối ngay |
| 4 | **Multi-workspace** | Mỗi project = 1 workspace riêng (config + index riêng), switch qua MCP tool |
| 5 | **Knowledge graph** | Follow markdown links (`[text](./file.md)`, `[[WikiLink]]`) để expand context retrieval |
| 6 | **Tách code/config** | Codebase giữ nguyên, chuyển project hoặc đổi model chỉ qua `config.yaml` |

### 1.2 Phạm vi Markdown được hỗ trợ

**Giới hạn:** chỉ file `.md` (CommonMark + GFM + extensions phổ biến).

| Feature | Cú pháp | Xử lý |
|---|---|---|
| Heading tree | `# H1` → `###### H6` | Chunk boundary chính (H2 + H3) |
| Code fences | ` ```lang ` | Preserve intact, tag language |
| Tables (GFM) | `\| col \|` | Preserve structure |
| Task lists | `- [ ]` / `- [x]` | Parse thành structured data |
| Links | `[text](url)` | Resolve internal vs external |
| Internal links | `[text](./file.md)` | Knowledge graph edges |
| Wiki-links | `[[Note]]` / `[[Note#H]]` | Graph edges (Obsidian-style) |
| Heading anchors | `[text](file.md#h)` | Resolve to chunk |
| YAML frontmatter | `--- ... ---` | Metadata extraction |
| Callouts | `> [!note]`, `> [!warning]` | Preserve as atomic block |
| Mermaid | ` ```mermaid ` | Preserve intact |
| Math | `$...$` / `$$...$$` | Preserve as text |
| Images | `![alt](path)` | Extract alt text only |
| Blockquotes | `>` | Keep as paragraph |
| Lists nested | `-`, `*`, `1.` | Preserve hierarchy |
| Strikethrough, bold, italic | `~~`, `**`, `*` | Strip trong embedding |

**Không hỗ trợ** (out of scope):
- `.mdx` (JSX components)
- `.ipynb` (Jupyter notebooks)
- `.rst`, `.adoc` (reStructuredText, AsciiDoc)
- Obsidian canvas (`.canvas`)

### 1.3 Những gì KHÔNG thuộc scope

- OCR cho scanned documents
- Tạo/sửa markdown files (chỉ read/index/search)
- LLM generation (đó là việc của AI agent client)
- Multi-user authentication (single-user local tool)
- Cloud hosting (chạy local)

---

## 2. Tổng quan kiến trúc

```
┌──────────────────────────────────────────────────────────────┐
│  AI Agent (Claude Desktop / Cursor / VS Code / Custom)      │
│  ┌────────────────┐  ┌─────────────────────────────────┐    │
│  │  MCP Client    │  │  Gọi: search, get, list,        │    │
│  └───────┬────────┘  │       workspace, reindex        │    │
│          │           └──────────────┬──────────────────┘    │
└──────────┼──────────────────────────┼────────────────────────┘
           │  MCP Protocol (JSON-RPC over stdio/SSE)
┌──────────▼──────────────────────────────────────────────────┐
│                FastMCP Server                                │
│  ┌────────────────┐ ┌────────────────┐ ┌────────────────┐  │
│  │ Tools:         │ │ Resources:     │ │ Prompts:       │  │
│  │ search_        │ │ markdown://    │ │ project_       │  │
│  │   markdown     │ │   {path}       │ │   context      │  │
│  │ get_markdown_  │ │ markdown://    │ └────────────────┘  │
│  │   file         │ │   {path}#{h}   │                     │
│  │ list_markdown_ │ └────────────────┘                     │
│  │   files        │                                         │
│  │ workspace_*    │                                         │
│  │ reindex        │                                         │
│  └────────────────┘                                         │
└──────────┬───────────────────────────────────────────────────┘
           │
┌──────────▼───────────────────────────────────────────────────┐
│              Workspace Manager                                │
│  ~/.mcp-markdown-rag/workspaces/                              │
│    ├── mood-tracker/                                          │
│    │   ├── config.yaml                                        │
│    │   └── index/                                             │
│    │       ├── chroma/        (vector store)                  │
│    │       ├── sqlite/        (BM25 + graph)                  │
│    │       └── content/       (raw chunks cache)              │
│    ├── ecommerce/                                             │
│    │   ├── config.yaml                                        │
│    │   └── index/                                             │
│    └── shared/                                                │
│        └── models/           (HF model cache, shared)         │
└──────────┬───────────────────────────────────────────────────┘
           │
┌──────────▼───────────────────────────────────────────────────┐
│        Ingestion Pipeline                                     │
│                                                                │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐    │
│  │ Watcher  │─→│ Parser   │─→│ Chunker  │─→│ Hasher   │    │
│  │ watchdog │  │ md-it    │  │ heading+ │  │ sha256   │    │
│  └──────────┘  │ +plugins │  │ semantic │  └─────┬────┘    │
│                └────┬─────┘  └────┬─────┘        │         │
│                     │             │              ▼         │
│                     │             │      ┌──────────┐       │
│                     │             │      │ Embedder │       │
│                     │             │      │ e5-small │       │
│                     │             │      └─────┬────┘       │
│                     ▼             ▼            ▼             │
│              ┌──────────────────────────────┐                 │
│              │     Link Extractor           │                 │
│              │  (./file.md, [[WikiLink]])   │                 │
│              └──────────────┬───────────────┘                 │
└─────────────────────────────┼─────────────────────────────────┘
                              │
┌─────────────────────────────▼─────────────────────────────────┐
│                Storage Layer                                   │
│  ┌──────────────────┐  ┌──────────────────┐  ┌────────────┐  │
│  │ Vector Store     │  │ Keyword Store    │  │ Graph      │  │
│  │ ChromaDB         │  │ SQLite FTS5      │  │ SQLite     │  │
│  │ (embeddings)     │  │ (BM25 index)     │  │ (links)    │  │
│  └──────────────────┘  └──────────────────┘  └────────────┘  │
└─────────────────────────────┬─────────────────────────────────┘
                              │
┌─────────────────────────────▼─────────────────────────────────┐
│             Retrieval Pipeline                                │
│                                                                │
│  ┌────────┐  ┌────────┐  ┌────────┐  ┌────────┐              │
│  │ Vector │  │ BM25   │  │ Query  │  │ Graph  │              │
│  │ search │  │ search │  │ expand │  │ expand │              │
│  └────┬───┘  └────┬───┘  └────┬───┘  └────┬───┘              │
│       └──────────┴──────────┴──────────┘                      │
│                       ▼                                       │
│              Reciprocal Rank Fusion                            │
│                       ▼                                       │
│              Cross-Encoder Rerank                             │
│                       ▼                                       │
│              Top-K Results (with metadata)                    │
└────────────────────────────────────────────────────────────────┘
```

---

## 3. Workspace Manager (Multi-project)

### 3.1 Concept

Mỗi project tài liệu là **1 workspace** độc lập, có:
- Config riêng
- Index riêng (vector store + keyword store + graph)
- Path được watch riêng
- Embedding model **chia sẻ** qua cache để tiết kiệm disk

### 3.2 Layout

```
~/.mcp-markdown-rag/
├── config.yaml                # Global defaults (optional)
└── workspaces/
    ├── mood-tracker/
    │   ├── config.yaml        # Project-specific config (overrides global)
    │   ├── index/
    │   │   ├── chroma/        # ChromaDB persist
    │   │   ├── sqlite/
    │   │   │   ├── fts5.db    # BM25 full-text index
    │   │   │   └── graph.db   # Link graph
    │   │   └── content/       # Cached chunk sources
    │   └── lock               # File lock cho concurrent access
    ├── ecommerce/
    │   ├── config.yaml
    │   └── index/
    │       └── ...
    └── shared/
        └── models/            # HuggingFace model cache (shared)
            └── intfloat_multilingual-e5-small/
```

### 3.3 Switching workspace

Qua MCP tool:
```python
workspace_use(name="mood-tracker")    # Switch active
search_markdown(query="...")          # Search trong active workspace
search_markdown(query="...", workspace="ecommerce")  # Explicit
```

Qua CLI:
```bash
mcp-markdown-rag workspace use mood-tracker
mcp-markdown-rag search "weekly report"
```

### 3.4 Workspace isolation

- Mỗi workspace có file lock khi indexing
- MCP server có thể serve **nhiều workspace đồng thời** (multi-tenant)
- Index size giới hạn bởi config (default: 1GB/workspace)

---

## 4. Markdown Processing Pipeline

### 4.1 Pipeline tổng quan

```
📁 .md file changed (create/modify)
        │
        ▼
  ┌──────────────────┐
  │ Watchdog observer │   detect event
  └────────┬─────────┘
           │
           ▼
  ┌──────────────────┐
  │ Debouncer (2s)   │   chờ file ghi xong, batch events
  └────────┬─────────┘
           │
           ▼
  ┌──────────────────┐
  │ Parser           │   md-it-py + extensions
  │ (Markdown → AST) │   - frontmatter
  │                  │   - wikilinks
  │                  │   - callouts
  │                  │   - tables
  └────────┬─────────┘
           │
           ▼
  ┌──────────────────┐
  │ Chunker          │   Heading-tree + semantic
  │ (AST → chunks)   │   - preserve code blocks
  │                  │   - preserve tables
  │                  │   - preserve callouts
  └────────┬─────────┘
           │
           ▼
  ┌──────────────────┐
  │ Link Extractor   │   ./file.md, [[Wiki]]
  │                  │   → graph edges
  └────────┬─────────┘
           │
           ▼
  ┌──────────────────┐
  │ Hasher           │   sha256(content) mỗi chunk
  │                  │   → skip unchanged
  └────────┬─────────┘
           │
           ▼
  ┌──────────────────┐
  │ Embedder         │   e5-small (batched)
  │ (chunk → vector) │
  └────────┬─────────┘
           │
           ▼
  ┌──────────────────┐
  │ Store upsert     │   ChromaDB + FTS5 + Graph
  │ (atomic batch)   │
  └──────────────────┘
```

### 4.2 Markdown Parser

**Library:** `markdown-it-py` với plugins:

```python
# Plugins cần enable
- markdown_it.extensions.front_matter      # YAML frontmatter
- markdown_it.extensions.footnote          # Footnotes
- markdown_it.extensions.deflist           # Definition lists
- markdown_it.extensions.abbr              # Abbreviations
- mdit-py-plugins.container               # Callouts/admonitions
- mdit-py-plugins.anchors                  # Auto heading anchors
```

**Pre-processing (custom):**
- Detect `[[WikiLink]]` trước khi parse (regex)
- Replace wikilinks thành standard links `[Wiki](WikiLink)` để md-it xử lý
- Track wikilinks riêng cho graph

**Post-processing:**
- Walk AST, build heading hierarchy
- Mark code blocks với language tag
- Mark callouts với type (note/warning/tip/danger)
- Mark tables giữ nguyên structure

### 4.3 Chunker

**Strategy: Heading-tree + semantic fallback**

```
PRD.md
├── # PRD                                → (H1, parent=ROOT)
│   ├── ## 1. Product Vision            → chunk 1 (H2)
│   │   Content...                      
│   │   > [!note] Callout                → preserved in chunk
│   │   ```mermaid                       → preserved in chunk
│   │   | Table | → preserved
│   ├── ## 2. Target Market              → chunk 2 (H2)
│   │   ├── ### 2.1 Demographics        → chunk 3 (H3, parent=2)
│   │   └── ### 2.2 Psychographics      → chunk 4 (H3, parent=2)
│   └── ## 3. Features                  → chunk 5 (H2)
│       ├── ### 3.1 MVP                  → chunk 6 (H3, parent=5)
│       └── ### 3.2 Post-MVP             → chunk 7 (H3, parent=5)
```

**Rules:**

| Rule | Value | Lý do |
|---|---|---|
| Max chunk size | 800 tokens | Đủ context, đủ ngắn để precise |
| Min chunk size | 50 tokens | Tránh chunk rỗng/vô nghĩa |
| Overlap | 80 tokens | Giữ continuity |
| Split on | `##` (H2) primary, `###` (H3) secondary | Balance granularity/context |
| Code blocks | Preserve intact | Không split giữa code |
| Tables | Preserve intact | Table structure quan trọng |
| Callouts | Preserve as part of parent | Callout thuộc context |
| Lists | Split by item nếu mỗi item > 200 tokens | Granularity cao hơn |
| Math | Preserve as text | Không quan trọng semantic |
| Images | Alt text only | Không embed binary |

**Chunk metadata:**

```json
{
  "id": "prd_md_3_1_mvp",
  "workspace": "mood-tracker",
  "file_path": "MoodTracker/PRD.md",
  "file_name": "PRD.md",
  "heading_chain": ["PRD.md", "3. Features", "3.1 MVP"],
  "heading_level": 3,
  "content": "...",
  "content_preview": "Có 11 core MVP features...",
  "content_hash": "sha256:abc123...",
  "frontmatter": {
    "title": "PRD",
    "tags": ["requirement", "prd"],
    "date": "2024-01-15"
  },
  "content_type": "mixed",          // prose | code | table | callout | mixed
  "code_languages": ["swift"],      // nếu có
  "char_count": 1240,
  "token_count": 320,
  "chunk_index": 6,
  "total_chunks": 7,
  "links": ["./Functional_Requirements.md#FR-001", "./Use_Cases.md"],
  "linked_files": ["Functional_Requirements.md", "Use_Cases.md"],
  "created_at": "2024-01-15T10:30:00",
  "updated_at": "2024-01-15T10:30:00"
}
```

### 4.4 Link Extractor

**Supported patterns:**

| Pattern | Type | Resolution |
|---|---|---|
| `[text](./relative.md)` | relative | resolve relative to source file |
| `[text](/abs/path.md)` | absolute | use as-is |
| `[text](./other.md#anchor)` | relative + anchor | resolve + chunk lookup |
| `[text](https://...)` | external | skip (not graph edge) |
| `[[WikiLink]]` | wikilink | resolve to `<workspace_root>/WikiLink.md` |
| `[[Note#Heading]]` | wikilink + anchor | resolve + chunk lookup |
| `[[Note\|Display]]` | wikilink + display | resolve, use display as text |

**Output:**

```python
@dataclass
class ExtractedLink:
    source_file: str
    source_chunk_id: str
    target_file: str            # resolved absolute path
    link_type: str              # relative | absolute | wikilink
    anchor: Optional[str]       # heading anchor
    display_text: str
    context: str                # ±100 chars surrounding
```

### 4.5 Hasher (Content-addressable)

```python
import hashlib

def chunk_hash(chunk: Chunk) -> str:
    """Hash dựa trên content + heading chain + file path."""
    canonical = f"{chunk.file_path}|{' > '.join(chunk.heading_chain)}|{chunk.content}"
    return f"sha256:{hashlib.sha256(canonical.encode()).hexdigest()[:16]}"
```

**Khi re-index file:**
1. Chunk mới → tính hash
2. So sánh với hash cũ trong DB
3. Nếu hash giống → skip (không re-embed)
4. Nếu hash khác → upsert mới, xóa cũ

**Lợi ích:**
- File thay đổi 1 dòng → chỉ re-embed chunks thực sự thay đổi
- 1000 files project → chỉ ~5% chunks thay đổi khi edit 1 file
- Tiết kiệm ~95% embedding time

### 4.6 Embedder

**Model mặc định:** `intfloat/multilingual-e5-small`
- Dimensions: 384
- Size: ~120MB
- Languages: English, Vietnamese, 100+ ngôn ngữ
- Apple Silicon MPS support

**Interface:**

```python
class Embedder(Protocol):
    def embed_documents(self, texts: list[str]) -> list[list[float]]: ...
    def embed_query(self, text: str) -> list[float]: ...
    @property
    def dimension(self) -> int: ...
    @property
    def model_name(self) -> str: ...
```

**Implementations:**
- `SentenceTransformersEmbedder` — local model
- `APIEmbedder` — OpenAI/Cohere API (optional)

**E5 model note:** E5 yêu cầu prefix:
- `passage: ` cho documents
- `query: ` cho queries
- Embedder tự động thêm prefix

---

## 5. Storage Layer

### 5.1 Architecture

Mỗi workspace có 3 stores độc lập, cùng interface:

```python
class BaseStore(ABC):
    def upsert(self, chunks: list[Chunk]) -> None: ...
    def delete(self, chunk_ids: list[str]) -> None: ...
    def clear(self) -> None: ...
    def count(self) -> int: ...
```

### 5.2 Vector Store (ChromaDB)

**Lưu:** Embeddings (384-dim float) + metadata + document text.

**Index:**
- HNSW (Hierarchical Navigable Small World) mặc định của ChromaDB
- Cosine distance
- Metadata filter: tags, file_path, frontmatter fields

**Config:**
```yaml
vector_store:
  provider: chroma
  collection_name: chunks
  distance: cosine
  hnsw:
    M: 16
    ef_construction: 100
    ef_search: 50
```

### 5.3 Keyword Store (SQLite FTS5)

**Schema:**
```sql
CREATE VIRTUAL TABLE chunks_fts USING fts5(
    chunk_id UNINDEXED,
    content,
    heading_chain,
    file_path UNINDEXED,
    tags,                    -- comma-separated
    tokenize='porter unicode61 remove_diacritics 2'
);

CREATE TABLE chunks_meta (
    chunk_id TEXT PRIMARY KEY,
    file_path TEXT,
    heading_chain TEXT,
    content_hash TEXT,
    workspace TEXT,
    frontmatter_json TEXT,
    links_json TEXT,
    created_at TIMESTAMP,
    updated_at TIMESTAMP
);

CREATE INDEX idx_chunks_file ON chunks_meta(file_path);
CREATE INDEX idx_chunks_workspace ON chunks_meta(workspace);
```

**Tokenize:** `porter unicode61 remove_diacritics 2` — hỗ trợ tiếng Việt (bỏ dấu).

**Search:**
```sql
SELECT chunk_id, rank, bm25(chunks_fts) AS score
FROM chunks_fts
WHERE chunks_fts MATCH ?
ORDER BY rank
LIMIT ?;
```

### 5.4 Graph Store (SQLite)

**Schema:**
```sql
CREATE TABLE links (
    id INTEGER PRIMARY KEY,
    source_file TEXT NOT NULL,
    source_chunk_id TEXT,
    target_file TEXT NOT NULL,
    target_chunk_id TEXT,
    link_type TEXT,           -- relative | absolute | wikilink
    anchor TEXT,
    display_text TEXT,
    context TEXT,
    workspace TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_links_source ON links(source_file, workspace);
CREATE INDEX idx_links_target ON links(target_file, workspace);
CREATE INDEX idx_links_source_chunk ON links(source_chunk_id);

CREATE TABLE link_stats (
    source_file TEXT,
    target_file TEXT,
    workspace TEXT,
    count INTEGER,
    PRIMARY KEY (source_file, target_file, workspace)
);
```

**Operations:**
- `add_link(link)` — single
- `add_links_batch(links)` — bulk
- `get_outgoing_links(file)` — for graph expansion
- `get_incoming_links(file)` — backlinks
- `get_neighbors(file, hops=1)` — 1-2 hop neighbors
- `delete_file_links(file)` — on file delete

### 5.5 Mode: AI vs No-AI

**AI mode (default):**
- Vector store: ChromaDB
- Keyword store: SQLite FTS5
- Graph store: SQLite
- Hybrid retrieval: Vector + BM25 + Graph + Rerank

**No-AI mode:**
- Vector store: disabled
- Keyword store: SQLite FTS5
- Graph store: SQLite
- Retrieval: BM25 + Graph only

**Switch qua config:**
```yaml
mode: hybrid  # hybrid | vector_only | bm25_only | none
```

---

## 6. Retrieval Pipeline

### 6.1 Flow

```
User query: "Tại sao chọn SwiftUI cho MoodTracker?"
       │
       ▼
┌────────────────────┐
│ Query Expander     │  (optional)
│ - glossary lookup
│ - synonym map
│ - acronym expand
└────────┬───────────┘
         │
         ▼
┌────────────────────┐  ┌────────────────────┐  ┌────────────────────┐
│ Vector Search      │  │ BM25 Search        │  │ Graph Expansion    │
│ ChromaDB           │  │ SQLite FTS5        │  │ (1-2 hop)          │
│ top_k=20           │  │ top_k=20           │  │ - find linked      │
└────────┬───────────┘  └────────┬───────────┘  └────────┬───────────┘
         │                       │                       │
         └───────────────────────┴───────────────────────┘
                                 │
                                 ▼
                  ┌──────────────────────────┐
                  │ Reciprocal Rank Fusion  │
                  │ score = Σ 1/(k + rank)  │
                  │ k = 60                  │
                  └──────────┬───────────────┘
                             │
                             ▼
                  ┌──────────────────────────┐
                  │ Cross-Encoder Rerank     │
                  │ ms-marco-MiniLM-L-6-v2   │
                  │ top_n = 10              │
                  └──────────┬───────────────┘
                             │
                             ▼
                  ┌──────────────────────────┐
                  │ Filter (optional)       │
                  │ - tags                  │
                  │ - file_pattern          │
                  │ - workspace             │
                  └──────────┬───────────────┘
                             │
                             ▼
                  Top-K Results với metadata
```

### 6.2 Query Expander

**Glossary:** Map từ viết tắt ↔ full term.

```yaml
glossary:
  "FR": "Functional Requirement"
  "UC": "Use Case"
  "WF": "Wireframe"
  "ADR": "Architecture Decision Record"
  "NFR": "Non-Functional Requirement"
  "PRD": "Product Requirements Document"
```

**Synonyms:** Map concept ↔ variants.

```yaml
synonyms:
  mood: [emotion, feeling, sentiment, cảm xúc, tâm trạng]
  check-in: [mood entry, log, ghi nhận]
  emoji: [icon, sticker, biểu tượng]
  chart: [graph, biểu đồ, visualization]
```

**Expansion logic:**
```python
def expand_query(query: str, glossary: dict, synonyms: dict) -> str:
    tokens = query.split()
    expanded = []
    for token in tokens:
        expanded.append(token)
        if token in glossary:
            expanded.append(glossary[token])
        for key, vals in synonyms.items():
            if token in vals or token == key:
                expanded.append(key)
                expanded.extend(vals)
    return " ".join(set(expanded))
```

### 6.3 Graph Expansion

**Khi search trả về top chunks, expand 1-2 hop:**

```python
def expand_graph(
    initial_chunks: list[ScoredChunk],
    graph: GraphStore,
    max_hops: int = 1,
    decay: float = 0.5
) -> list[ScoredChunk]:
    """Follow links from initial chunks, decay score by hop distance."""
    visited = {c.chunk_id for c in initial_chunks}
    expanded = list(initial_chunks)

    frontier = initial_chunks
    for hop in range(1, max_hops + 1):
        next_frontier = []
        for chunk in frontier:
            # Get linked chunks
            links = graph.get_outgoing_links(chunk.file_path)
            for link in links:
                # Get best chunk from linked file
                linked_chunks = vector_store.query(
                    filter={"file_path": link.target_file},
                    top_k=1
                )
                for lc in linked_chunks:
                    if lc.chunk_id not in visited:
                        lc.score = chunk.score * (decay ** hop)
                        next_frontier.append(lc)
                        visited.add(lc.chunk_id)
        expanded.extend(next_frontier)
        frontier = next_frontier

    return expanded
```

**Ví dụ:**
```
Initial search: "weekly report requirements"
→ Top 1: chunk in Functional_Requirements.md#FR-027

Graph expansion (1 hop):
→ Follow link from FR-027 to Wireframes.md#WF-008 (linked via "see wireframe")
→ Follow link from FR-027 to UX_Flows.md (linked via "see flow")
→ Add chunks from these files with score * 0.5

Rerank → Final top 5
```

### 6.4 RRF Fusion

```python
def reciprocal_rank_fusion(
    result_lists: list[list[ScoredChunk]],
    k: int = 60
) -> list[ScoredChunk]:
    """Combine multiple ranked lists using RRF."""
    scores: dict[str, float] = {}
    chunks_map: dict[str, ScoredChunk] = {}

    for results in result_lists:
        for rank, chunk in enumerate(results, start=1):
            cid = chunk.chunk_id
            if cid not in scores:
                scores[cid] = 0.0
                chunks_map[cid] = chunk
            scores[cid] += 1.0 / (k + rank)

    # Sort by RRF score
    sorted_chunks = sorted(
        chunks_map.values(),
        key=lambda c: scores[c.chunk_id],
        reverse=True
    )
    return sorted_chunks
```

### 6.5 Cross-Encoder Reranker

**Model:** `cross-encoder/ms-marco-MiniLM-L-6-v2`
- Re-scores query-chunk pairs
- Chậm hơn embedding (~50ms/pair) nhưng chính xác hơn nhiều
- Apply trên top 10-20 candidates từ RRF

```python
def rerank(
    query: str,
    chunks: list[ScoredChunk],
    top_n: int = 5
) -> list[ScoredChunk]:
    """Rerank using cross-encoder."""
    pairs = [(query, c.content) for c in chunks]
    scores = cross_encoder.predict(pairs)

    for chunk, score in zip(chunks, scores):
        chunk.score = float(score)

    chunks.sort(key=lambda c: c.score, reverse=True)
    return chunks[:top_n]
```

### 6.6 Filter Engine

**Metadata filtering:**

```python
filter_chunks(
    chunks: list[ScoredChunk],
    tags: list[str] | None = None,
    file_pattern: str | None = None,
    modified_after: datetime | None = None,
    workspace: str | None = None
) -> list[ScoredChunk]
```

**Example queries:**
- `search_markdown("auth", tags=["security"])` — chỉ security docs
- `search_markdown("...", file_pattern="**/ADR/*.md")` — chỉ ADRs
- `search_markdown("...", modified_after="2024-01-01")` — gần đây

---

## 7. MCP Server Interface

### 7.1 Tools

| Tool | Parameters | Returns | Description |
|---|---|---|---|
| `workspace_list` | - | `list[WorkspaceInfo]` | List tất cả workspaces |
| `workspace_use` | `name: str` | `str` | Switch active workspace |
| `workspace_add` | `name: str`, `path: str`, `config_path: str = None` | `WorkspaceInfo` | Tạo workspace mới |
| `workspace_remove` | `name: str` | `bool` | Xóa workspace (giữ files) |
| `workspace_info` | `name: str = None` | `WorkspaceInfo` | Thông tin workspace (active hoặc specified) |
| `search_markdown` | `query: str`, `workspace: str = None`, `top_k: int = 5`, `tags: list[str] = None`, `file_pattern: str = None`, `expand_graph: bool = True`, `expand_hops: int = 1` | `list[SearchResult]` | Hybrid search |
| `get_markdown_file` | `path: str`, `workspace: str = None` | `str` | Lấy full content |
| `get_markdown_section` | `path: str`, `heading: str`, `workspace: str = None` | `str` | Lấy 1 section cụ thể |
| `list_markdown_files` | `workspace: str = None`, `tag: str = None`, `modified_after: str = None` | `list[FileInfo]` | List files |
| `reindex` | `workspace: str = None`, `path: str = None` | `IndexStatus` | Force re-index |
| `get_project_summary` | `workspace: str = None` | `str` | Auto-generated project overview |
| `search_by_section` | `heading: str`, `file_path: str = None`, `workspace: str = None` | `list[SectionResult]` | Search theo heading |

### 7.2 Resources

| Resource URI | Description |
|---|---|
| `markdown://{workspace}/{path}` | Full content của file |
| `markdown://{workspace}/{path}#{heading}` | 1 section |
| `markdown-index://{workspace}/summary` | Index metadata (file count, tags, last indexed) |
| `markdown-graph://{workspace}/{file}` | Link graph của 1 file (outgoing + incoming) |

### 7.3 Prompts

| Prompt | Description |
|---|---|
| `project_context` | Auto-generate system prompt với project structure + file list + key sections |

### 7.4 Tool Annotations

Theo MCP spec, mỗi tool có annotations:

```python
@mcp.tool(
    name="search_markdown",
    description="Hybrid search across markdown files in the active workspace"
)
async def search_markdown(
    query: str,
    workspace: str = None,
    top_k: int = 5,
    # ...
) -> list[SearchResult]:
    """
    Search semantically and by keyword across indexed markdown files.
    Returns chunks with file path, heading, content, and relevance score.

    Use this when the user asks about project documentation, specs,
    requirements, or any content stored in markdown files.
    """
    pass
```

**Annotations:**
- `readOnlyHint: true` (mặc định cho search/get/list)
- `destructiveHint: true` (cho reindex, workspace_remove)
- `idempotentHint: true` (cho search/get/list)
- `openWorldHint: false` (chỉ work trên local files)

---

## 8. Configuration

### 8.1 Hierarchical config

**Resolution order (override):**
1. CLI flags
2. Environment variables (`MCP_MD_RAG_*`)
3. Workspace `config.yaml`
4. Global `~/.mcp-markdown-rag/config.yaml`
5. Built-in defaults

### 8.2 Global config

```yaml
# ~/.mcp-markdown-rag/config.yaml
global:
  log_level: INFO
  cache_dir: ~/.mcp-markdown-rag/cache
  model_cache_dir: ~/.mcp-markdown-rag/shared/models

defaults:
  mode: hybrid
  embedding:
    provider: sentence-transformers
    model: intfloat/multilingual-e5-small
    device: auto           # auto | cpu | mps | cuda
    batch_size: 32
  reranker:
    enabled: true
    model: cross-encoder/ms-marco-MiniLM-L-6-v2
    top_n: 5
  hybrid:
    vector_weight: 0.6
    bm25_weight: 0.4
    rrf_k: 60
    vector_top_k: 20
    bm25_top_k: 20
  graph:
    enabled: true
    max_hops: 1
    decay: 0.5
  retrieval:
    enable_query_expansion: true
    enable_reranker: true
```

### 8.3 Workspace config

```yaml
# ~/.mcp-markdown-rag/workspaces/mood-tracker/config.yaml
workspace:
  name: mood-tracker
  display_name: MoodTracker iOS Specs

watch:
  paths:
    - ~/Documents/namnl/Web/MCP-Markdown-RAG/MoodTracker
  patterns:
    - "*.md"
  ignore:
    - "node_modules"
    - ".git"
    - "dist"

mode: hybrid                # override global default

# Embedding (override global)
embedding:
  model: intfloat/multilingual-e5-small
  device: mps               # Apple Silicon

# Chunking
chunking:
  max_tokens: 800
  min_tokens: 50
  overlap_tokens: 80
  split_on:
    - "##"
    - "###"
  preserve:
    code_blocks: true
    tables: true
    callouts: true

# Project-specific
glossary:
  FR: Functional Requirement
  WF: Wireframe
  UC: Use Case
  PRD: Product Requirements Document

synonyms:
  mood: [emotion, feeling, cảm xúc]
  check-in: [mood entry, log]
  streak: [chuỗi, consecutive days]
```

### 8.4 CLI flags (override config)

```bash
mcp-markdown-rag serve \
  --workspace mood-tracker \
  --config /path/to/config.yaml \
  --mode hybrid \
  --embedding-model intfloat/multilingual-e5-small \
  --device mps \
  --transport stdio
```

---

## 9. CLI Commands

```bash
# === Workspace management ===
mcp-markdown-rag workspace add <name> <path> [--config CONFIG]
mcp-markdown-rag workspace list
mcp-markdown-rag workspace use <name>
mcp-markdown-rag workspace info [name]
mcp-markdown-rag workspace remove <name>

# === Indexing ===
mcp-markdown-rag index [workspace]              # Index all files
mcp-markdown-rag index [workspace] --path FILE  # Index specific file
mcp-markdown-rag reindex [workspace]            # Force re-index
mcp-markdown-rag watch [workspace]              # Start watcher (foreground)

# === Search (standalone) ===
mcp-markdown-rag search "query" [workspace] \
  [--top-k 5] [--tags TAG] [--file-pattern PATTERN] \
  [--no-graph] [--no-rerank] [--no-expand]

# === Server ===
mcp-markdown-rag serve [--workspace NAME] [--transport stdio|sse] [--port 8765]

# === Debug ===
mcp-markdown-rag stats [workspace]              # Index stats
mcp-markdown-rag config show [workspace]        # Show effective config
mcp-markdown-rag graph [workspace] [--file FILE] # Show link graph
```

### 9.1 CLI example flow

```bash
# 1. Add workspace
$ mcp-markdown-rag workspace add mood-tracker ~/Documents/.../MoodTracker
✓ Created workspace 'mood-tracker' at ~/Documents/.../MoodTracker
✓ Indexing 7 files...
✓ Indexed 47 chunks in 3.2s
✓ Workspace ready

# 2. Search
$ mcp-markdown-rag search "weekly report requirements"
[mood-tracker/Functional_Requirements.md#FR-027:Weekly Report]
  Score: 0.892
  Content: "The system shall generate a weekly report every Sunday at 8pm..."
  ---
[mood-tracker/Use_Cases.md#UC-027]
  Score: 0.847
  Content: "Use case: View weekly insights..."
  ---

# 3. Start MCP server
$ mcp-markdown-rag serve
[INFO] MCP server started on stdio
[INFO] Active workspace: mood-tracker
[INFO] Files indexed: 7
[INFO] Chunks: 47
[INFO] Graph edges: 23
[INFO] Ready for client connections
```

---

## 10. Integration Guides

### 10.1 Claude Desktop

```json
// ~/Library/Application Support/Claude/claude_desktop_config.json
{
  "mcpServers": {
    "markdown-rag": {
      "command": "uvx",
      "args": [
        "mcp-markdown-rag",
        "serve",
        "--workspace", "mood-tracker"
      ],
      "env": {
        "MCP_MD_RAG_CONFIG": "~/.mcp-markdown-rag/config.yaml"
      }
    }
  }
}
```

**Multi-workspace:**

```json
{
  "mcpServers": {
    "markdown-rag-mood": {
      "command": "uvx",
      "args": ["mcp-markdown-rag", "serve", "--workspace", "mood-tracker"]
    },
    "markdown-rag-shop": {
      "command": "uvx",
      "args": ["mcp-markdown-rag", "serve", "--workspace", "ecommerce"]
    }
  }
}
```

### 10.2 Cursor

```json
// .cursor/mcp.json
{
  "mcpServers": {
    "markdown-rag": {
      "command": "uvx",
      "args": ["mcp-markdown-rag", "serve", "--workspace", "mood-tracker"]
    }
  }
}
```

### 10.3 VS Code (Cline / Continue)

```json
// .vscode/mcp.json
{
  "servers": {
    "markdown-rag": {
      "type": "stdio",
      "command": "uvx",
      "args": ["mcp-markdown-rag", "serve", "--workspace", "mood-tracker"]
    }
  }
}
```

### 10.4 Python API

```python
from mcp_markdown_rag import MarkdownRAG

rag = MarkdownRAG(workspace="mood-tracker")

# Search
results = rag.search(
    query="weekly report",
    top_k=5,
    tags=["requirement"],
    expand_graph=True
)
for r in results:
    print(f"[{r.file_path}#{r.heading}] {r.score:.3f}")
    print(r.content[:200])
    print("---")

# Get full file
content = rag.get_file("PRD.md")

# Switch workspace
rag.use_workspace("ecommerce")
```

---

## 11. Cấu trúc package (final)

```
mcp-markdown-rag/
├── pyproject.toml
├── README.md
├── LICENSE
├── config.example.yaml
│
├── src/mcp_markdown_rag/
│   ├── __init__.py
│   ├── __main__.py                  # python -m mcp_markdown_rag
│   ├── server.py                    # FastMCP server (tools, resources, prompts)
│   ├── config.py                    # Hierarchical config loader
│   ├── models.py                    # Pydantic models
│   │
│   ├── workspace/
│   │   ├── __init__.py
│   │   ├── manager.py               # Workspace CRUD
│   │   ├── registry.py              # Workspace discovery
│   │   └── lock.py                  # File locking
│   │
│   ├── ingest/
│   │   ├── __init__.py
│   │   ├── parser.py                # md-it + extensions
│   │   ├── chunker.py               # heading-tree + semantic
│   │   ├── frontmatter.py           # YAML extraction
│   │   ├── links.py                 # Link/wikilink extraction
│   │   ├── hasher.py                # Content-addressable hash
│   │   ├── embedder.py              # Embedding interface
│   │   └── indexer.py               # Pipeline orchestrator
│   │
│   ├── store/
│   │   ├── __init__.py
│   │   ├── base.py                  # Abstract store
│   │   ├── vector_store.py          # ChromaDB
│   │   ├── sqlite_fts.py            # SQLite FTS5
│   │   ├── graph_store.py           # Link graph
│   │   └── content_cache.py         # Source cache
│   │
│   ├── retrieve/
│   │   ├── __init__.py
│   │   ├── hybrid.py                # Vector + BM25 + RRF
│   │   ├── graph_expander.py        # 1-2 hop
│   │   ├── query_expander.py        # Glossary + synonyms
│   │   ├── reranker.py              # Cross-encoder
│   │   └── filter.py                # Metadata filter
│   │
│   └── watch/
│       ├── __init__.py
│       ├── watcher.py               # watchdog observer
│       └── debouncer.py             # 2s debounce + batch
│
├── cli/
│   ├── __init__.py
│   ├── main.py                      # click entry
│   ├── workspace.py
│   ├── index.py
│   ├── search.py
│   ├── serve.py
│   └── debug.py
│
└── tests/
    ├── conftest.py
    ├── fixtures/
    │   └── sample_docs/
    ├── test_parser.py
    ├── test_chunker.py
    ├── test_links.py
    ├── test_workspace.py
    ├── test_hybrid.py
    ├── test_graph.py
    └── test_e2e.py                  # Test trên MoodTracker (week 4)
```

---

## 12. Công nghệ & Dependencies

### 12.1 Core stack

| Component | Tech | Version | Lý do |
|---|---|---|---|
| MCP Framework | `mcp` (Python SDK, FastMCP) | ≥1.0 | Chính thống từ Anthropic, decorator API |
| Vector DB | `chromadb` | ≥0.5 | Embedded, persist disk, zero setup |
| Embedding | `sentence-transformers` + `intfloat/multilingual-e5-small` | ≥3.0 | Tốt cho cả Anh + Việt, 120MB |
| Keyword | `sqlite-fts5` (built-in Python) | 3.10+ | Built-in, không dependencies |
| Graph | `sqlite3` (built-in) | 3.10+ | Built-in |
| Reranker | `sentence-transformers` + `cross-encoder/ms-marco-MiniLM-L-6-v2` | ≥3.0 | 90MB, proven |
| File Watch | `watchdog` | ≥4.0 | Cross-platform file events |
| Markdown Parse | `markdown-it-py` + `mdit-py-plugins` | ≥3.0 | AST parser, plugin ecosystem |
| Frontmatter | `python-frontmatter` | ≥1.1 | YAML frontmatter |
| Validation | `pydantic` | ≥2.0 | Models, validation |
| CLI | `click` | ≥8.0 | CLI framework |
| Config | `pyyaml` + `python-dotenv` | ≥6.0 | YAML + env |

### 12.2 pyproject.toml

```toml
[project]
name = "mcp-markdown-rag"
version = "0.1.0"
description = "Professional RAG for Markdown docs via MCP"
requires-python = ">=3.10"
license = { text = "MIT" }
authors = [
    { name = "NamNL", email = "namnl@example.com" }
]
keywords = ["mcp", "rag", "markdown", "ai", "vector-search", "claude"]

dependencies = [
    "mcp[cli]>=1.0.0",
    "chromadb>=0.5.0",
    "sentence-transformers>=3.0.0",
    "markdown-it-py>=3.0.0",
    "mdit-py-plugins>=0.4.0",
    "python-frontmatter>=1.1.0",
    "watchdog>=4.0.0",
    "pydantic>=2.0",
    "click>=8.0",
    "pyyaml>=6.0",
    "python-dotenv>=1.0",
    "rich>=13.0",           # Pretty CLI output
    "tiktoken>=0.5",        # Token counting
    "tenacity>=8.0",        # Retry logic
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0",
    "pytest-asyncio>=0.23",
    "pytest-cov>=4.0",
    "ruff>=0.3",
    "mypy>=1.8",
    "pre-commit>=3.0",
]
apple-silicon = [
    "accelerate>=0.27",     # MPS acceleration
]

[project.scripts]
mcp-markdown-rag = "cli.main:cli"

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.hatch.build.targets.wheel]
packages = ["src/mcp_markdown_rag", "cli"]
```

---

## 13. Roadmap (4 tuần)

### Week 1: Foundation + Parsing
- [ ] Set up project structure (`src/`, `cli/`, `tests/`)
- [ ] `pyproject.toml` + dependencies + pre-commit hooks
- [ ] **Workspace Manager**: CRUD, registry, file locking
- [ ] **Markdown Parser**: md-it-py với plugins (frontmatter, callouts, footnotes)
- [ ] **Link Extractor**: regex-based, resolve relative + wikilinks
- [ ] **Frontmatter Parser**: YAML extraction với pydantic validation
- [ ] **Chunker**: heading-tree + content-type preservation
- [ ] CLI: `workspace add/list/use/info/remove`

**Deliverable:** Có thể parse MoodTracker/PRD.md thành chunks với metadata chính xác.

### Week 2: Storage + Indexing Pipeline
- [ ] **BaseStore interface** (abstract)
- [ ] **SQLite FTS5 store**: schema, upsert, search với BM25 ranking
- [ ] **ChromaDB store**: schema, upsert, vector query
- [ ] **Graph store**: schema, add_link, get_neighbors
- [ ] **Content hasher**: sha256, skip unchanged chunks
- [ ] **Embedder**: sentence-transformers với e5 prefix
- [ ] **Indexer orchestrator**: file → parse → chunk → hash → embed → store
- [ ] **Watcher**: watchdog + 2s debouncer + event handling
- [ ] CLI: `index`, `reindex`, `stats`, `watch`

**Deliverable:** Re-index MoodTracker workspace trong <5s, search BM25 hoạt động.

### Week 3: Retrieval + MCP Server
- [ ] **Hybrid search**: Vector + BM25 + RRF fusion
- [ ] **Query expander**: glossary + synonyms
- [ ] **Graph expander**: 1-2 hop với score decay
- [ ] **Cross-encoder reranker**: top 10 → top 5
- [ ] **Filter engine**: tags, file_pattern, modified_after
- [ ] **FastMCP server**:
  - Tools: `workspace_*`, `search_markdown`, `get_markdown_file`, `get_markdown_section`, `list_markdown_files`, `reindex`, `get_project_summary`, `search_by_section`
  - Resources: `markdown://{ws}/{path}`, `markdown://{ws}/{path}#{heading}`, `markdown-index://{ws}/summary`, `markdown-graph://{ws}/{file}`
  - Prompts: `project_context`
- [ ] Tool annotations (`readOnlyHint`, etc.)
- [ ] CLI: `serve`

**Deliverable:** MCP server chạy được, Claude Desktop connect được, search trả về relevant chunks.

### Week 4: Polish + E2E Test trên MoodTracker
- [ ] **E2E test trên MoodTracker** (7 files PRD/FR/UC/WF/UX/RM/PO):
  - Test query 1: "Tính năng MVP" → tìm đúng PRD section + 11 features
  - Test query 2: "FR-027" → exact match + graph expansion
  - Test query 3: "Check-in flow" → tìm Use_Cases + Wireframes + UX_Flows
  - Test query 4: "Tại sao local-first?" → PRD architectural decisions
  - Test query 5: "Weekly Report UI" → FR-027 → WF-008 → UX_Flows
- [ ] **Performance tuning**: profile, optimize hot paths
- [ ] **Error handling**: graceful failures, helpful error messages
- [ ] **Documentation**: README, integration guides
- [ ] **PyPI packaging**: `pip install mcp-markdown-rag`, `uvx mcp-markdown-rag`
- [ ] **Integration guides**: Claude Desktop, Cursor, VS Code
- [ ] **Tests**: unit + integration + e2e (≥80% coverage)
- [ ] **Demo video / GIFs** (optional)

**Deliverable:** Production-ready, pip-installable, fully tested trên MoodTracker.

---

## 14. Use Cases (post-implementation)

### 14.1 Onboarding developer mới vào project

```
Agent: "Tóm tắt project MoodTracker"
→ get_project_summary()
→ Trả về:
  - Project: MoodTracker (iOS app, SwiftUI, MVVM)
  - 7 docs: PRD, Project_Overview, Functional_Requirements,
           Use_Cases, Wireframes, UX_Flows, Implementation_Roadmap
  - 31 functional requirements (FR-001 → FR-031)
  - 15 wireframes (WF-001 → WF-015)
  - 12-phase roadmap (10 weeks)
```

### 14.2 Agent implement feature mới

```
Developer: "Implement màn hình Weekly Report"

Agent workflow:
1. search_markdown("weekly report requirements", top_k=3)
   → FR-027, FR-028, FR-029 (top 3)
2. get_markdown_section("Functional_Requirements.md", "FR-027")
   → Full content of FR-027
3. search_markdown("weekly report wireframe")
   → WF-008 section
4. get_markdown_file("Wireframes.md")  # reference
5. search_markdown("weekly report UX flow")
   → UX_Flows section
6. get_markdown_file("Project_Implementation_Roadmap.md")
   → Phase 10: Weekly Report (2 days)

→ Agent giờ có full context để implement.
```

### 14.3 Agent tìm architectural decision

```
Developer: "Tại sao chọn local-first thay vì cloud?"

Agent:
1. search_markdown("local-first architecture decision", top_k=3)
   → Project_Overview.md#Architectural Decisions
   → PRD.md#Privacy Baseline
2. Graph expansion: follow links → Functional_Requirements.md#NFR
3. Rerank → top result: Project_Overview.md#3 Key Architectural Decisions

→ Agent trả lời với context đầy đủ + 3 linked documents.
```

### 14.4 Multi-workspace workflow

```
Developer: "So sánh auth flow giữa MoodTracker và Ecommerce"

Agent:
1. search_markdown(query="auth flow", workspace="mood-tracker", top_k=3)
2. search_markdown(query="auth flow", workspace="ecommerce", top_k=3)
3. So sánh kết quả

→ Cross-workspace retrieval mà không cần switch.
```

### 14.5 Daily development

```
Developer: "FR-027 nói gì?"

Agent:
1. search_by_section(heading="FR-027", workspace="mood-tracker")
   → Direct exact match trong Functional_Requirements.md
2. expand_graph=True → follow links → related FRs, use cases, wireframes

→ Fast, precise, contextual.
```

---

## 15. Risk Analysis & Mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Model download fail | Setup broken | Retry logic, fallback model, clear error msg |
| Out of memory khi embed 1000+ files | Crash | Batch processing, streaming, configurable batch_size |
| File watcher miss events trên network drives | Stale index | Periodic full re-scan, event + mtime check |
| Graph expansion explode (cycles, popular files) | Slow retrieval | Max hops, decay, visited set, time budget |
| ChromaDB lock conflict | Multi-process error | Single-writer pattern, file lock |
| Cross-encoder reranker chậm | Bad UX | Optional, cache results, smaller model option |
| Vietnamese tokenization kém | Bad FTS5 | `remove_diacritics 2` cho FTS, dùng multilingual model cho vector |
| Wikilink resolution fail (file not found) | Broken graph | Mark as unresolved edge, log warning, fallback to text search |

---

## 16. Future Extensions (post-MVP)

- [ ] **Multi-modal**: support images qua OCR/text extraction
- [ ] **Incremental re-ranking**: train custom cross-encoder trên data user
- [ ] **Web UI**: FastAPI + React cho debug/visualization
- [ ] **Cloud sync**: optional Dropbox/Git-based sync của index
- [ ] **Custom parsers**: plugin API cho project-specific markdown extensions
- [ ] **Snippet highlighting**: highlight exact match trong chunks khi display
- [ ] **Query history & analytics**: track queries để improve glossary
- [ ] **Multi-user**: shared workspace cho teams
- [ ] **Export**: export results ra file (JSON, MD, CSV)
- [ ] **Git integration**: auto-detect changed files từ git status

---

## 17. References

- [MCP Specification](https://modelcontextprotocol.io/)
- [FastMCP Documentation](https://github.com/modelcontextprotocol/python-sdk)
- [ChromaDB Documentation](https://docs.trychroma.com/)
- [intfloat/multilingual-e5-small](https://huggingface.co/intfloat/multilingual-e5-small)
- [markdown-it-py](https://github.com/executablebooks/markdown-it-py)
- [Sentence-Transformers](https://www.sbert.net/)
- [RRF Paper](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf)
