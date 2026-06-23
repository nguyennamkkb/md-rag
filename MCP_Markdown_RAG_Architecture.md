# MCP-Markdown-RAG Architecture

> Hệ thống RAG cho Markdown files, tích hợp qua MCP (Model Context Protocol) để AI agents tự động index và truy xuất nội dung.

---

## 1. Tổng quan kiến trúc

```
┌──────────────────────────────────────────────────────────────┐
│                      AI Agent                                │
│         (Claude Desktop / Cursor / VS Code / Custom)         │
│         ┌────────────────────────────────────────────┐       │
│         │              MCP Client                    │       │
│         └───────────────────┬────────────────────────┘       │
│                             │                                │
│                    MCP Protocol (JSON-RPC)                   │
└─────────────────────────────┬────────────────────────────────┘
                              │
┌─────────────────────────────▼────────────────────────────────┐
│                    MCP Server (Python)                        │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐   │
│  │   Tools:     │  │  Resources:  │  │   Prompts:       │   │
│  │  search      │  │ markdown://  │  │ project-context  │   │
│  │  get_file    │  │   {path}     │  │                  │   │
│  │  list_files  │  └──────────────┘  └──────────────────┘   │
│  │  search_tag  │                                            │
│  │  reindex     │                                            │
│  └──────┬───────┘                                            │
└─────────┼────────────────────────────────────────────────────┘
          │
┌─────────▼────────────────────────────────────────────────────┐
│                    Retrieval Engine                           │
│                                                              │
│  ┌──────────────────┐  ┌──────────────────┐  ┌───────────┐  │
│  │   Hybrid Search  │  │    Reranker      │  │  Filter   │  │
│  │ Vector + BM25    │  │ Cross-encoder    │  │ tags/path │  │
│  └────────┬─────────┘  └────────┬─────────┘  └─────┬─────┘  │
└───────────┼─────────────────────┼───────────────────┼────────┘
            │                     │                   │
┌───────────▼─────────────────────▼───────────────────▼────────┐
│              Vector Store + Embedding                         │
│                                                              │
│  ┌──────────────────────┐  ┌──────────────────────────────┐ │
│  │   ChromaDB/LanceDB   │  │  Embedding Model /           │ │
│  │   (persisted on disk)│  │  all-MiniLM-L6-v2 / API      │ │
│  │                      │  │  OR: SQLite FTS5 (no AI)     │ │
│  └──────────────────────┘  └──────────────────────────────┘ │
└──────────────────────────┬───────────────────────────────────┘
                           │
┌──────────────────────────▼───────────────────────────────────┐
│                   Markdown Pipeline                           │
│                                                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐   │
│  │   Parser     │  │   Chunker    │  │  Frontmatter     │   │
│  │ markdown-it  │  │ heading-tree │  │  extractor       │   │
│  └──────────────┘  └──────────────┘  └──────────────────┘   │
└──────────────────────────┬───────────────────────────────────┘
                           │
┌──────────────────────────▼───────────────────────────────────┐
│                   File Watcher (watchdog)                     │
│                                                              │
│  create / modify / delete ──── debounce 2s ──── auto-reindex │
└──────────────────────────┬───────────────────────────────────┘
                           │
┌──────────────────────────▼───────────────────────────────────┐
│                📁 Markdown Files (watched dirs)               │
│                                                              │
│  MoodTracker/PRD.md, MoodTracker/Overview.md, ...            │
└──────────────────────────────────────────────────────────────┘
```

---

## 2. Danh sách công nghệ

### 2.1 Core Components

| Thành phần | Công nghệ | Version | Mục đích |
|---|---|---|---|
| MCP Framework | `mcp` (Python SDK) | ≥1.0 | Xây dựng MCP server chính thống từ Anthropic |
| Vector Store | `chromadb` | ≥0.5 | Lưu và search embeddings, persist disk, zero setup |
| Embedding Model | `sentence-transformers` | ≥3.0 | Local embedding: `all-MiniLM-L6-v2` (384 dims) |
| Hybrid Search | `rank-bm25` | ≥0.2 | BM25 keyword search kết hợp với vector search |
| Reranker | `sentence-transformers` cross-encoder | ≥3.0 | `cross-encoder/ms-marco-MiniLM-L-6-v2` |
| **Full-text (no AI)** | **SQLite FTS5** | **built-in** | **Alternative: không cần AI model, search bằng keyword** |

### 2.2 Markdown Processing

| Thành phần | Công nghệ | Mục đích |
|---|---|---|
| Parser | `markdown-it-py` + `mdit-plain` | Parse markdown thành cấu trúc AST |
| Frontmatter | `python-frontmatter` | Trích xuất YAML frontmatter (tags, title, date) |
| Chunker | Custom (heading-tree based) | Chia nhỏ markdown theo cấu trúc heading |

### 2.3 File Watching

| Thành phần | Công nghệ | Mục đích |
|---|---|---|
| File watcher | `watchdog` | Phát hiện file changes trên filesystem |
| Debounce | Custom (2s timer) | Tránh re-index liên tục khi file đang ghi |

### 2.4 Packaging & CLI

| Thành phần | Công nghệ | Mục đích |
|---|---|---|
| Build | `hatchling` | Package Python project |
| CLI | `click` | CLI flags cho user |
| Config | `pyyaml` | Config file (paths, model, chunk size) |

---

## 3. Cấu trúc package

```
mcp-markdown-rag/
├── server.py                     # Entry point: CLI + MCP server run
├── pyproject.toml                # Dependencies, metadata, entry points
├── config.yaml                   # File config mặc định
├── README.md                     # Hướng dẫn sử dụng
├── mcp_markdown_rag/
│   ├── __init__.py
│   ├── __main__.py               # python -m mcp_markdown_rag
│   ├── server.py                 # MCP tool/resource/prompt definitions
│   ├── indexer.py                # Indexing pipeline orchestration
│   ├── chunker.py                # Markdown-aware chunker
│   ├── retriever.py              # Hybrid search + reranking
│   ├── watcher.py                # File system watcher (watchdog)
│   ├── embedder.py               # Embedding interface abstraction
│   ├── store.py                  # Vector store abstraction
│   ├── config.py                 # Config loader (YAML + env)
│   └── models.py                 # Pydantic models cho types
└── data/
    └── chroma_db/                # ChromaDB persist directory
```

---

## 4. MCP Tools & Resources

### 4.1 Tools

| Tool | Parameters | Returns | Description |
|---|---|---|---|
| `search_markdown` | `query: str`, `top_k: int=5`, `tags: list[str]=None`, `file_pattern: str=None` | `list[DocResult]` | Search semantically qua markdown files |
| `get_markdown_file` | `path: str` | `str` | Lấy full content của một file |
| `list_markdown_files` | `tag: str=None`, `modified_after: str=None` | `list[FileInfo]` | Liệt kê tất cả indexed files |
| `search_by_section` | `heading: str`, `file_path: str=None` | `list[SectionResult]` | Search theo heading/section |
| `reindex` | `path: str=None` | `IndexStatus` | Force re-index (specific file hoặc all) |
| `get_project_summary` | - | `str` | Tóm tắt project structure |

### 4.2 Resources

| Resource URI | Description |
|---|---|
| `markdown://{path}` | Expose markdown file content như MCP resource |
| `markdown://{path}#{heading}` | Expose specific section |
| `markdown-index://summary` | Index metadata (count, tags, last indexed) |

### 4.3 Prompts

| Prompt | Description |
|---|---|
| `project-context` | Auto-generate system prompt với project overview |

---

## 5. Chiến lược Chunking

### 5.1 Headling-tree chunking

```
PRD.md
├── ## 1. Product Vision           → chunk 1
│   Content...
├── ## 2. Target Market            → chunk 2
│   ├── ### 2.1 Demographics      → chunk 3
│   └── ### 2.2 Psychographics    → chunk 4
└── ## 3. Features                → chunk 5
    ├── ### 3.1 MVP              → chunk 6
    └── ### 3.2 Post-MVP         → chunk 7
```

### 5.2 Metadata trên mỗi chunk

```json
{
  "id": "prd_md_3_1_mvp",
  "file_path": "MoodTracker/PRD.md",
  "file_name": "PRD.md",
  "heading_chain": ["PRD.md", "3. Features", "3.1 MVP"],
  "heading_level": 3,
  "content": "...",
  "content_preview": "Có 11 core MVP features...",
  "tags": ["requirement", "mvp"],
  "char_count": 1240,
  "chunk_index": 6,
  "total_chunks": 7,
  "last_modified": "2025-01-15T10:30:00"
}
```

### 5.3 Rules

| Rule | Giá trị | Lý do |
|---|---|---|
| Max chunk size | 1000 tokens | Đủ dài cho context, đủ ngắn để retrieve chính xác |
| Min chunk size | 50 tokens | Tránh chunk quá ngắn vô nghĩa |
| Overlap | 100 tokens | Giữ context giữa các chunks |
| Heading splitting | Theo `##` và `###` | Cân bằng giữa granularity và context |
| Code blocks | Giữ nguyên, không split | Tránh code bị cắt giữa chừng |
| Tables | Giữ nguyên trong 1 chunk | Table nhỏ, cần giữ nguyên cấu trúc |

---

## 6. Auto-indexing Pipeline

```
📁 File created / modified / deleted
        │
        ▼
  [Watchdog observer]
        │
        ▼
  [Debounce 2 giây] ── Đợi file ghi xong, tránh re-index liên tục
        │
        ▼
  [Parse markdown] ── markdown-it-py → AST
        │
        ▼
  [Extract frontmatter] ── python-frontmatter → tags, title, date
        │
        ▼
  [Chunk theo heading tree] ── sections → list of chunks
        │
        ▼
  [Embed chunks batch] ── sentence-transformers → vectors (384d)
        │
        ▼
  [Upsert vào ChromaDB] ── batch upsert, tránh duplicate
        │
        ▼
  [Xóa chunks cũ nếu file bị xóa]
        │
        ▼
  ✅ Ready for retrieval
```

### 6.1 Event handling matrix

| Event | Action |
|---|---|
| `on_created` | Index file mới |
| `on_modified` | Re-index file (xóa chunks cũ + upsert mới) |
| `on_deleted` | Xóa tất cả chunks của file |
| `on_moved` | Xóa chunks ở path cũ + index ở path mới |

---

## 7. Retrieval Pipeline

```
User query: "MoodTracker có những tính năng MVP nào?"
        │
        ▼
  ┌─────────────────┐
  │   Query encode   │  sentence-transformers → query vector (384d)
  └────────┬────────┘
           │
           ▼
  ┌─────────────────┐     ┌─────────────────┐
  │  Vector search   │     │   BM25 search   │
  │  ChromaDB        │     │   rank-bm25     │
  │  top_k = 20      │     │   top_k = 20    │
  └────────┬────────┘     └────────┬────────┘
           │                       │
           └──────────┬────────────┘
                      │
              Reciprocal Rank Fusion (RRF)
                      │
                      ▼
           ┌─────────────────┐
           │   Reranker      │  cross-encoder → score lại top 10
           │  top_n = 5      │
           └────────┬────────┘
                    │
                    ▼
           ┌─────────────────┐
           │   Format       │  Chunk → Markdown string + metadata
           └────────┬────────┘
                    │
                    ▼
         Return cho AI Agent qua MCP
```

### 7.1 RRF Scoring

```
score = 1 / (k + rank_vector) + 1 / (k + rank_bm25)
với k = 60 (constant mặc định)
```

---

## 8. Config mẫu

```yaml
# config.yaml
watch:
  directories:
    - ./MoodTracker
    - ./docs
  patterns:
    - "*.md"
    - "*.mdx"
  ignore:
    - "node_modules"
    - ".git"
    - "dist"

chunking:
  max_tokens: 1000
  min_tokens: 50
  overlap_tokens: 100
  split_on_headings:
    - "##"
    - "###"
  preserve_code_blocks: true
  preserve_tables: true

embedding:
  provider: sentence-transformers
  model: all-MiniLM-L6-v2
  device: cpu  # cpu / mps (Apple Silicon) / cuda
  batch_size: 32

vector_store:
  provider: chromadb
  persist_directory: ./data/chroma_db
  collection_name: markdown-rag
  distance: cosine

retrieval:
  hybrid:
    enabled: true
    vector_top_k: 20
    bm25_top_k: 20
    rrf_k: 60
  reranker:
    enabled: true
    model: cross-encoder/ms-marco-MiniLM-L-6-v2
    top_n: 5

server:
  transport: stdio  # stdio / sse
  host: localhost
  port: 8765
```

---

## 9. Integration Guide

### 9.1 Claude Desktop

```json
// ~/Library/Application Support/Claude/claude_desktop_config.json
{
  "mcpServers": {
    "markdown-rag": {
      "command": "uvx",
      "args": [
        "mcp-markdown-rag@latest",
        "--watch", "/Users/namnl/Documents/namnl/Web/MCP-Markdown-RAG",
        "--config", "/Users/namnl/Documents/namnl/Web/MCP-Markdown-RAG/config.yaml"
      ]
    }
  }
}
```

### 9.2 Cursor

```json
// .cursor/mcp.json
{
  "mcpServers": {
    "markdown-rag": {
      "command": "uvx",
      "args": ["mcp-markdown-rag@latest", "--watch", "."]
    }
  }
}
```

### 9.3 VS Code (Cline / Continue)

```json
// .vscode/mcp.json
{
  "servers": {
    "markdown-rag": {
      "type": "stdio",
      "command": "uvx",
      "args": ["mcp-markdown-rag@latest", "--watch", "."]
    }
  }
}
```

### 9.4 CLI trực tiếp

```bash
# Install từ PyPI
pip install mcp-markdown-rag

# Chạy với stdio transport (mặc định cho MCP)
mcp-markdown-rag --watch ./MoodTracker

# Chạy với SSE transport (cho HTTP clients)
mcp-markdown-rag --watch . --transport sse --port 8765

# Re-index specific file
mcp-markdown-rag reindex --path ./MoodTracker/PRD.md

# Search thử (standalone mode)
mcp-markdown-rag search "tính năng MVP"
```

### 9.5 Tích hợp vào Python project

```python
from mcp_markdown_rag import MarkdownRAG

rag = MarkdownRAG(
    watch_dirs=["./MoodTracker", "./docs"],
    config_path="./config.yaml"
)

# Start file watching (blocking)
rag.start()

# Hoặc index thủ công
rag.index_file("MoodTracker/PRD.md")
rag.index_all()

# Search
results = rag.search("tính năng MVP", top_k=5)
for r in results:
    print(f"[{r.file_path}#{r.heading_chain[-1]}] {r.score:.3f}")
    print(r.content[:200])
    print("---")
```

---

## 10. So sánh Vector Store

| Store | Loại | Search | Persist | Setup | Lang | Ghi chú |
|---|---|---|---|---|---|---|
| **ChromaDB** ✅ | Embedded | Semantic + metadata filter | Disk | `pip install` | Python | Khuyên dùng cho giai đoạn đầu |
| **LanceDB** | Embedded | Semantic + Fulltext | Disk | `pip install` | Python/Rust | Nhanh hơn, hỗ trợ hybrid search native |
| **Qdrant** | Client-Server | Semantic + filter | Disk/Docker | Cần run service | Python/Rust | Phù hợp production nhiều data |
| **SQLite + FTS5** | Embedded | Fulltext only | File | Built-in Python | Python | Đơn giản nhất, không vector |

**Recommendation:** Bắt đầu với **ChromaDB** (zero setup), nâng cấp lên **LanceDB** nếu cần performance cao hơn.

---

## 11. So sánh Embedding Model

| Model | Dimensions | Local | Quality | Speed | Size |
|---|---|---|---|---|---|
| `all-MiniLM-L6-v2` ✅ | 384 | ✅ | Tốt | ⚡ Rất nhanh | 90MB |
| `BAAI/bge-small-en-v1.5` | 384 | ✅ | Tốt | ⚡ Nhanh | 33MB |
| `intfloat/multilingual-e5-small` | 384 | ✅ | Rất tốt (đa ngôn ngữ) | ⚡ Nhanh | 118MB |
| `text-embedding-3-small` (API) | 512-1536 | ❌ | Xuất sắc | 🐢 Cần network | - |
| `text-embedding-3-large` (API) | 256-3072 | ❌ | Tốt nhất | 🐢 Cần network | - |

**Recommendation:** Dùng `all-MiniLM-L6-v2` cho local (free, fast, đủ tốt). Nếu data có tiếng Việt, dùng `intfloat/multilingual-e5-small`.

---

## 11.5 Phương án không dùng AI model

Nếu bạn **không muốn dùng AI/ML models** (không download model, không dependencies nặng, CPU-only tối giản), vẫn xây dựng được RAG hoàn chỉnh chỉ với **SQLite FTS5** + **BM25**.

### Kiến trúc khi không dùng AI

```
┌──────────────────────────────────────────────────────┐
│   Retriever (không AI)                               │
│                                                      │
│  ┌─────────────────────┐  ┌──────────────────────┐  │
│  │   BM25 (rank-bm25)  │  │  SQLite FTS5         │  │
│  │   Tokenize keyword  │  │  Full-text search    │  │
│  │   Ranking theo tf-idf│  │  Prefix/ngram match │  │
│  └──────────┬──────────┘  └──────────┬───────────┘  │
│             │                        │              │
│             └──────────┬─────────────┘              │
│                        ▼                            │
│              Reciprocal Rank Fusion                 │
│                        │                            │
│                        ▼                            │
│               Return chunks sorted                  │
└──────────────────────────────────────────────────────┘
```

### So sánh các approach

| Tiêu chí | Full-text (SQLite FTS5) | BM25 thuần | Hybrid (BM25 + Vector) | Vector AI |
|---|---|---|---|---|
| **Cần AI model** | ❌ Không | ❌ Không | ✅ Có | ✅ Có |
| **Hiểu ngữ nghĩa** | ❌ Keyword exact match | ❌ Keyword match | ✅ Tốt | ✅ Tốt nhất |
| **Typo tolerance** | ❌ Không | ❌ Không | ✅ Có (embedding) | ✅ Có |
| **Speed** | ⚡ Rất nhanh | ⚡ Rất nhanh | 🐢 Trung bình | 🐢 Chậm nhất |
| **RAM** | ~10MB | ~10MB | ~200MB (model) | ~500MB+ (model) |
| **Disk** | ~1MB | ~1MB | ~100MB+ (model) | ~500MB+ |
| **Setup time** | 1 phút | 1 phút | 5-10 phút | 10-30 phút |
| **Privacy** | ✅ 100% local | ✅ 100% local | ✅ 100% local | ✅/❌ Tùy model |
| **Dependencies** | 0 (built-in) | `rank-bm25` nhẹ | Nhiều (torch, transformers) | Nhiều |

### Khi nào dùng approach nào?

| Bạn cần | Dùng |
|---|---|
| "Search chính xác theo từ khóa" | **SQLite FTS5** (đơn giản nhất) |
| "Search keyword có ranking" | **BM25** (tốt hơn FTS5) |
| "Search ngữ nghĩa, 'cảm xúc' ↔ 'mood'" | **Vector AI** |
| "Tốt nhất cả hai" | **Hybrid BM25 + Vector** |
| "Không muốn cài gì nặng, chạy ngay" | **SQLite FTS5** |
| "Codebase lớn, cần accuracy cao" | **Hybrid + Reranker** |

### Dependencies tối thiểu (no-AI mode)

```toml
dependencies = [
    "mcp>=1.0.0",
    "rank-bm25>=0.2.0",      # BM25 ranking (optional, có thể bỏ nếu chỉ dùng FTS5)
    "markdown-it-py>=3.0.0",  # Parse markdown
    "python-frontmatter>=1.1.0",
    "watchdog>=4.0.0",        # File watcher
    "pyyaml>=6.0",
    "click>=8.0",
]
# Không cần torch, transformers, chromadb, sentence-transformers
```

### Code snippet: Search với SQLite FTS5

```python
import sqlite3

DB_PATH = "./data/search.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE VIRTUAL TABLE IF NOT EXISTS chunks 
        USING fts5(
            content, 
            file_path, 
            heading_chain,
            tokenize='porter unicode61'
        )
    """)
    return conn

def search(query: str, top_k: int = 5):
    conn = init_db()
    cur = conn.execute(
        "SELECT file_path, heading_chain, content, rank "
        "FROM chunks WHERE chunks MATCH ? "
        "ORDER BY rank LIMIT ?",
        (query, top_k)
    )
    return cur.fetchall()
```

---

## 12. Dependencies (pyproject.toml)

### Với AI (đầy đủ)

```toml
[project]
name = "mcp-markdown-rag"
version = "0.1.0"
description = "Markdown RAG system via MCP protocol"
requires-python = ">=3.10"
dependencies = [
    "mcp>=1.0.0",
    "chromadb>=0.5.0",
    "rank-bm25>=0.2.0",
    "markdown-it-py>=3.0.0",
    "mdit-plain>=0.2.0",
    "python-frontmatter>=1.1.0",
    "watchdog>=4.0.0",
    "pyyaml>=6.0",
    "click>=8.0",
    "pydantic>=2.0",
]

[project.optional-dependencies]
ai = [
    "sentence-transformers>=3.0.0",
    "torch>=2.0",
]

[project.scripts]
mcp-markdown-rag = "mcp_markdown_rag.server:cli"

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"
```

### Không AI (tối giản)

```toml
# pip install mcp-markdown-rag  → không cần extra
# pip install mcp-markdown-rag[ai]  → nếu muốn thêm vector search

# Chỉ cần 6 dependencies nhẹ, không torch/transformers
dependencies = [
    "mcp>=1.0.0",
    "rank-bm25>=0.2.0",      # Có thể bỏ nếu chỉ dùng SQLite FTS5
    "markdown-it-py>=3.0.0",
    "python-frontmatter>=1.1.0",
    "watchdog>=4.0.0",
    "pyyaml>=6.0",
    "click>=8.0",
]
```

---

## 13. Roadmap phát triển

### Phase 1: Core MCP Server (3-5 ngày)
- [ ] Set up project structure, dependencies
- [ ] Implement basic MCP server with stdio transport
- [ ] Tools: `list_markdown_files`, `get_markdown_file`
- [ ] Resource: `markdown://{path}`
- [ ] CLI entry point

### Phase 2: Indexing Pipeline (3-5 ngày)
- [ ] Implement markdown chunker (heading-tree)
- [ ] Frontmatter extraction
- [ ] Integrate ChromaDB + sentence-transformers
- [ ] Implement index_file / index_all
- [ ] Batch upsert chunks

### Phase 3: File Watching (2 ngày)
- [ ] Integrate watchdog
- [ ] Debounce mechanism
- [ ] Handle create/modify/delete/move
- [ ] Auto-reindex trên file changes
- [ ] Event logging

### Phase 4: Retrieval (2 ngày)
- [ ] Vector search (ChromaDB)
- [ ] BM25 search
- [ ] RRF hybrid fusion
- [ ] Cross-encoder reranker
- [ ] Tool: `search_markdown`
- [ ] Tool: `search_by_section`

### Phase 5: Configuration & DX (2 ngày)
- [ ] YAML config file
- [ ] CLI flags (`--watch`, `--config`, `--transport`)
- [ ] `reindex` tool
- [ ] `get_project_summary` prompt
- [ ] Error handling & logging
- [ ] README với integration guides

### Phase 6: Polish & Distribution (2 ngày)
- [ ] PyPI packaging
- [ ] Claude Desktop config guide
- [ ] Cursor / VS Code integration guide
- [ ] Performance optimization
- [ ] Testing

---

## 14. Use Cases với MoodTracker project

### 14.1 AI Agent hỗ trợ development

```
Developer: "Thêm màn hình weekly report"

AI Agent sẽ tự động:
1. search_markdown("Weekly Report requirements")
   → Tìm thấy Functional_Requirements.md:FR-027 → FR-030
2. search_markdown("Weekly Report wireframe")
   → Tìm thấy Wireframes.md:WF-008
3. search_markdown("Weekly Report UX flow")
   → Tìm thấy UX_Flows.md
4. search_by_section("Weekly Report", file="UX_Flows.md")
   → Lấy navigation flow cụ thể
5. get_markdown_file("Project_Implementation_Roadmap.md")
   → Xem phase nào implement Weekly Report
```

### 14.2 Onboarding new developer

```
AI Agent tự động:
1. get_project_summary()
   → Tóm tắt: project mood tracker iOS, SwiftUI, MVVM, 31 use cases
2. search_markdown("architecture")
   → Lấy architectural decisions từ Project_Overview.md
```

---
