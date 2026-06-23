# Implementation Plans — Index

> 4 phases breakdown từ `MASTER_MCP_Markdown_RAG.md` §13 (Roadmap). Mỗi phase là 1 tuần (~5 ngày làm việc).

---

## 📅 Timeline tổng quan

| Week | Phase | Status | Output chính |
|---|---|---|---|
| 1 | [Phase 1: Foundation + Parsing](./PHASE_1_FOUNDATION_PARSING.md) | 📋 Planned | Project setup, parser, chunker, link extractor, workspace CLI |
| 2 | [Phase 2: Storage + Indexing](./PHASE_2_STORAGE_INDEXING.md) | 📋 Planned | ChromaDB, FTS5, Graph, embedder, indexer, watcher, indexing CLI |
| 3 | [Phase 3: Retrieval + MCP](./PHASE_3_RETRIEVAL_MCP.md) | 📋 Planned | Hybrid search, reranker, FastMCP server, tools, resources, prompts |
| 4 | [Phase 4: Polish + E2E Test](./PHASE_4_POLISH_E2E.md) | 📋 Planned | E2E test MoodTracker, benchmarks, docs, PyPI, release v0.1.0 |

---

## 🎯 Mục tiêu cuối cùng (end of Week 4)

Một hệ thống **production-ready**:

- ✅ `pip install mcp-markdown-rag` chạy được
- ✅ `uvx mcp-markdown-rag` chạy được (zero-install)
- ✅ Tích hợp Claude Desktop / Cursor / VS Code qua MCP
- ✅ E2E test pass trên MoodTracker (7 files, 47+ chunks)
- ✅ Retrieval quality: **nDCG@5 ≥ 0.75, MRR ≥ 0.8**
- ✅ Performance: **search p95 < 500ms, index 7 files < 5s**
- ✅ Coverage ≥ 85%, CI passes trên 3 OS × 3 Python versions
- ✅ Documentation đầy đủ (README + 6 integration guides)

---

## 📊 Phase breakdown chi tiết

### Phase 1 — Foundation + Parsing (Week 1)
**Focus:** Setup project, parse markdown thành chunks, extract links, CLI workspace commands

**Tasks:** T1.1 → T1.67 (~67 tasks)
**Effort:** ~5 days
**Output:** Parse MoodTracker/PRD.md thành công với metadata đầy đủ

**Key deliverables:**
- `pyproject.toml` + `src/` layout
- Workspace Manager (CRUD)
- Markdown Parser (md-it-py + plugins)
- Frontmatter Parser
- Link Extractor (relative + wikilinks)
- Chunker (heading-tree + content-type preservation)
- CLI: `workspace add/list/use/info/remove`

### Phase 2 — Storage + Indexing (Week 2)
**Focus:** Storage layer (vector, FTS5, graph), indexer, watcher

**Tasks:** T2.1 → T2.86 (~86 tasks)
**Effort:** ~6 days
**Output:** Re-index MoodTracker <5s, BM25 search works

**Key deliverables:**
- BaseStore interface
- SQLite FTS5 store
- ChromaDB store
- Graph store
- Content hasher
- Embedder (e5-small)
- Indexer orchestrator
- File watcher + debouncer
- CLI: `index`, `reindex`, `stats`, `watch`

### Phase 3 — Retrieval + MCP (Week 3)
**Focus:** Hybrid search, graph expansion, reranker, MCP server

**Tasks:** T3.1 → T3.87 (~87 tasks)
**Effort:** ~6 days
**Output:** Claude Desktop connects, search trả relevant chunks

**Key deliverables:**
- Hybrid search (Vector + BM25 + RRF)
- Query expander (glossary + synonyms)
- Graph expander (1-2 hop + decay)
- Cross-encoder reranker
- Filter engine
- FastMCP server
- 12 tools, 4 resources, 1 prompt
- CLI: `serve`

### Phase 4 — Polish + E2E (Week 4)
**Focus:** E2E test MoodTracker, performance, docs, packaging, release

**Tasks:** T4.1 → T4.80 (~80 tasks)
**Effort:** ~6 days
**Output:** Production v0.1.0 released trên PyPI

**Key deliverables:**
- E2E test MoodTracker (20+ queries)
- nDCG@5 ≥ 0.75, MRR ≥ 0.8
- Performance benchmarks
- Error handling polish
- README + 6 docs files
- PyPI package
- GitHub release v0.1.0
- CI/CD (3 OS × 3 Python)

---

## 📈 Total effort

| Metric | Value |
|---|---|
| Total tasks | ~320 |
| Total days | ~23 (3 weeks + buffer) |
| Lines of code (estimate) | ~4,000-5,000 |
| Test coverage target | ≥ 85% |
| Files to create | ~80 |

---

## 🔗 Phụ thuộc giữa các phases

```
Phase 1 (Foundation)
    ↓
Phase 2 (Storage + Indexing)
    ↓
Phase 3 (Retrieval + MCP)
    ↓
Phase 4 (Polish + E2E + Release)
```

Mỗi phase **phụ thuộc** vào phase trước — không thể skip.

---

## ✅ Acceptance gates

| Gate | Trigger | Criteria |
|---|---|---|
| Phase 1 → 2 | End of Week 1 | Parse MoodTracker → chunks với metadata đầy đủ, CLI works |
| Phase 2 → 3 | End of Week 2 | Index 7 files <5s, BM25 search chính xác |
| Phase 3 → 4 | End of Week 3 | Claude Desktop connects, nDCG@5 ≥ 0.7 |
| Phase 4 → Release | End of Week 4 | All acceptance met, PyPI published, GitHub release |

---

## 📁 File structure sau khi hoàn thành

```
mcp-markdown-rag/
├── README.md
├── MASTER_MCP_Markdown_RAG.md
├── LICENSE
├── CHANGELOG.md
├── pyproject.toml
├── .gitignore
├── .pre-commit-config.yaml
├── mypy.ini
│
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── release.yml
│
├── docs/
│   ├── CLAUDE_INTEGRATION.md
│   ├── CURSOR_INTEGRATION.md
│   ├── VSCODE_INTEGRATION.md
│   ├── CONFIGURATION.md
│   ├── PERFORMANCE.md
│   ├── FAQ.md
│   └── demo/
│
├── examples/
│   ├── mood-tracker-config.yaml
│   └── mcp_client_example.py
│
├── plans/                            # ← current directory
│   ├── README.md (this file)
│   ├── PHASE_1_FOUNDATION_PARSING.md
│   ├── PHASE_2_STORAGE_INDEXING.md
│   ├── PHASE_3_RETRIEVAL_MCP.md
│   └── PHASE_4_POLISH_E2E.md
│
├── scripts/
│   ├── profile_indexer.py
│   ├── profile_retriever.py
│   ├── profile_memory.py
│   └── benchmark.py
│
├── src/mcp_markdown_rag/
│   ├── __init__.py
│   ├── __main__.py
│   ├── server.py
│   ├── config.py
│   ├── models.py
│   ├── exceptions.py
│   ├── logging.py
│   ├── workspace/
│   │   ├── __init__.py
│   │   ├── manager.py
│   │   ├── registry.py
│   │   └── lock.py
│   ├── ingest/
│   │   ├── __init__.py
│   │   ├── parser.py
│   │   ├── chunker.py
│   │   ├── frontmatter.py
│   │   ├── links.py
│   │   ├── hasher.py
│   │   ├── embedder.py
│   │   └── indexer.py
│   ├── store/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── vector_store.py
│   │   ├── sqlite_fts.py
│   │   ├── graph_store.py
│   │   └── content_cache.py
│   ├── retrieve/
│   │   ├── __init__.py
│   │   ├── hybrid.py
│   │   ├── query_expander.py
│   │   ├── graph_expander.py
│   │   ├── reranker.py
│   │   ├── filter.py
│   │   └── retriever.py
│   └── watch/
│       ├── __init__.py
│       ├── watcher.py
│       └── debouncer.py
│
├── cli/
│   ├── __init__.py
│   ├── main.py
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
    ├── unit/
    │   ├── test_models.py
    │   ├── test_workspace.py
    │   ├── test_config.py
    │   ├── test_parser.py
    │   ├── test_chunker.py
    │   ├── test_frontmatter.py
    │   ├── test_links.py
    │   ├── test_sqlite_fts.py
    │   ├── test_vector_store.py
    │   ├── test_graph_store.py
    │   ├── test_hasher.py
    │   ├── test_embedder.py
    │   ├── test_indexer.py
    │   ├── test_watcher.py
    │   ├── test_debouncer.py
    │   ├── test_hybrid.py
    │   ├── test_query_expander.py
    │   ├── test_graph_expander.py
    │   ├── test_reranker.py
    │   ├── test_filter.py
    │   ├── test_retriever.py
    │   ├── test_server.py
    │   ├── test_server_resources.py
    │   ├── test_server_prompts.py
    │   └── test_error_handling.py
    ├── integration/
    │   ├── test_mcp_integration.py
    │   └── test_retrieval_quality.py
    └── e2e/
        ├── setup_moodtracker.py
        ├── test_index_moodtracker.py
        ├── test_queries.py
        ├── test_metrics.py
        ├── test_regression.py
        └── fixtures/
            └── expected.py
```

---

## 🚀 Bắt đầu từ đâu?

Đọc theo thứ tự:

1. **[MASTER_MCP_Markdown_RAG.md](../MASTER_MCP_Markdown_RAG.md)** — source of truth
2. **[Phase 1 plan](./PHASE_1_FOUNDATION_PARSING.md)** — start here
3. Implement Phase 1 tasks
4. Sau khi Phase 1 done → move to Phase 2
5. Tiếp tục cho đến Phase 4

---

## 📞 Liên hệ / Issues

Nếu có thắc mắc trong quá trình implement, mở issue trong GitHub repo hoặc liên hệ maintainer.

---

**Last updated:** 2024-01-15
**Maintained by:** NamNL
