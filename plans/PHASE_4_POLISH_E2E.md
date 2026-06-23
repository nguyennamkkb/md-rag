# Phase 4: Polish + E2E Test trên MoodTracker

> **Tuần 4** — End-to-end test trên toàn bộ MoodTracker (7 files), performance tuning, error handling polish, documentation, PyPI packaging, integration guides.
>
> Nguồn: `MASTER_MCP_Markdown_RAG.md` §13 (Roadmap Week 4).

---

## 1. Mục tiêu

Validate toàn bộ hệ thống trên dataset thực (MoodTracker với 7 files spec), polish UX, viết documentation, package và distribute. Cuối tuần có một **production-ready**, `pip install` được, fully tested trên real-world data.

---

## 2. Scope

### Trong scope

- **E2E test toàn diện trên MoodTracker** (7 files: PRD, Project_Overview, Functional_Requirements, Use_Cases, Wireframes, UX_Flows, Project_Implementation_Roadmap)
- **Retrieval quality benchmarks** trên 20+ test queries
- **Performance tuning** (profile hot paths, optimize)
- **Error handling polish** (graceful failures, helpful errors)
- **Documentation**: README, integration guides, API docs
- **PyPI packaging**: `pip install mcp-markdown-rag`, `uvx mcp-markdown-rag`
- **Integration guides**: Claude Desktop, Cursor, VS Code
- **Demo video / screenshots** (optional)

### Ngoài scope

- Cloud sync, multi-user → Future
- Custom parsers cho MDX/Jupyter → Future
- Web UI → Future

---

## 3. Deliverables

| # | Deliverable | Acceptance |
|---|---|---|
| 1 | E2E test pass trên 7 MoodTracker files | All test cases pass |
| 2 | 20+ test queries với expected results | nDCG@5 ≥ 0.75, MRR ≥ 0.8 |
| 3 | Performance benchmarks | Search <500ms, Index 7 files <5s |
| 4 | Production-ready error handling | No unhandled exceptions |
| 5 | Comprehensive README | Clear setup + usage |
| 6 | Integration guides (3 clients) | Claude Desktop, Cursor, VS Code |
| 7 | PyPI package published | `pip install mcp-markdown-rag` works |
| 8 | `uvx mcp-markdown-rag` support | Zero-install run |
| 9 | Tests: unit + integration + e2e | Coverage ≥ 85% |
| 10 | CHANGELOG.md | Documented releases |

---

## 4. Task Breakdown

### 4.1. E2E Test trên MoodTracker (Day 1-2)

| ID | Task | File | Estimate |
|---|---|---|---|
| T4.1 | Setup MoodTracker workspace tự động trong test | `tests/e2e/setup_moodtracker.py` | 1.5h |
| T4.2 | Index toàn bộ 7 files | `tests/e2e/test_index_moodtracker.py` | 1h |
| T4.3 | Verify chunk count, link graph | `tests/e2e/test_index_moodtracker.py` | 1h |
| T4.4 | Test query 1: "Tính năng MVP" | `tests/e2e/test_queries.py` | 1h |
| T4.5 | Test query 2: "FR-027 weekly report" | `tests/e2e/test_queries.py` | 1h |
| T4.6 | Test query 3: "Check-in flow" | `tests/e2e/test_queries.py` | 1h |
| T4.7 | Test query 4: "Tại sao local-first?" | `tests/e2e/test_queries.py` | 1h |
| T4.8 | Test query 5: "Weekly Report UI" | `tests/e2e/test_queries.py` | 1h |
| T4.9 | Test query 6: "iOS 16 minimum version" | `tests/e2e/test_queries.py` | 1h |
| T4.10 | Test query 7: "WF-008 wireframe" | `tests/e2e/test_queries.py` | 1h |
| T4.11 | Test query 8: "use case cho check-in" | `tests/e2e/test_queries.py` | 1h |
| T4.12 | Test query 9: "architecture decisions" | `tests/e2e/test_queries.py` | 1h |
| T4.13 | Test query 10: "roadmap phases" | `tests/e2e/test_queries.py` | 1h |
| T4.14 | Build comprehensive query suite (20+) | `tests/e2e/test_queries.py` | 2h |
| T4.15 | Expected results manual curation | `tests/e2e/fixtures/expected.py` | 3h |
| T4.16 | Compute nDCG, MRR, Precision@K | `tests/e2e/test_metrics.py` | 2h |
| T4.17 | Regression test suite | `tests/e2e/test_regression.py` | 2h |

### 4.2. Performance Tuning (Day 2-3)

| ID | Task | File | Estimate |
|---|---|---|---|
| T4.18 | Profile indexer (cProfile) | `scripts/profile_indexer.py` | 1.5h |
| T4.19 | Profile retriever (cProfile) | `scripts/profile_retriever.py` | 1.5h |
| T4.20 | Optimize embedder batching | `src/mcp_markdown_rag/ingest/embedder.py` | 1.5h |
| T4.21 | Optimize chunker (lazy token count) | `src/mcp_markdown_rag/ingest/chunker.py` | 1.5h |
| T4.22 | Cache frequent queries (LRU) | `src/mcp_markdown_rag/retrieve/retriever.py` | 1.5h |
| T4.23 | Pre-compute query embeddings | `src/mcp_markdown_rag/retrieve/retriever.py` | 1h |
| T4.24 | Optimize graph expansion BFS | `src/mcp_markdown_rag/retrieve/graph_expander.py` | 1.5h |
| T4.25 | Batch embedding trong reranker | `src/mcp_markdown_rag/retrieve/reranker.py` | 1h |
| T4.26 | Benchmark script với 100 queries | `scripts/benchmark.py` | 2h |
| T4.27 | Memory profiling (tracemalloc) | `scripts/profile_memory.py` | 1.5h |

### 4.3. Error Handling Polish (Day 3)

| ID | Task | File | Estimate |
|---|---|---|---|
| T4.28 | Custom exception hierarchy | `src/mcp_markdown_rag/exceptions.py` | 1.5h |
| T4.29 | Graceful workspace not found | `src/mcp_markdown_rag/server.py` | 1h |
| T4.30 | Graceful file not found in search | `src/mcp_markdown_rag/server.py` | 1h |
| T4.31 | Embedding model not loaded fallback | `src/mcp_markdown_rag/ingest/embedder.py` | 1.5h |
| T4.32 | ChromaDB lock conflict handling | `src/mcp_markdown_rag/store/vector_store.py` | 1h |
| T4.33 | Watcher permission error handling | `src/mcp_markdown_rag/watch/watcher.py` | 1h |
| T4.34 | Helpful error messages (suggest fixes) | All modules | 2.5h |
| T4.35 | Logging với rich (pretty output) | `src/mcp_markdown_rag/logging.py` | 1.5h |
| T4.36 | Test error scenarios | `tests/test_error_handling.py` | 2h |

### 4.4. Documentation (Day 3-4)

| ID | Task | File | Estimate |
|---|---|---|---|
| T4.37 | README.md - intro + features | `README.md` | 2h |
| T4.38 | README.md - quick start | `README.md` | 1.5h |
| T4.39 | README.md - CLI usage | `README.md` | 1.5h |
| T4.40 | README.md - MCP tools reference | `README.md` | 2h |
| T4.41 | README.md - architecture overview | `README.md` | 1.5h |
| T4.42 | README.md - troubleshooting | `README.md` | 1.5h |
| T4.43 | README.md - contributing | `README.md` | 1h |
| T4.44 | docs/CLAUDE_INTEGRATION.md | `docs/CLAUDE_INTEGRATION.md` | 2h |
| T4.45 | docs/CURSOR_INTEGRATION.md | `docs/CURSOR_INTEGRATION.md` | 1.5h |
| T4.46 | docs/VSCODE_INTEGRATION.md | `docs/VSCODE_INTEGRATION.md` | 1.5h |
| T4.47 | docs/CONFIGURATION.md | `docs/CONFIGURATION.md` | 2h |
| T4.48 | docs/PERFORMANCE.md | `docs/PERFORMANCE.md` | 1.5h |
| T4.49 | docs/FAQ.md | `docs/FAQ.md` | 1.5h |
| T4.50 | CHANGELOG.md (v0.1.0 entry) | `CHANGELOG.md` | 1h |

### 4.5. PyPI Packaging (Day 4)

| ID | Task | File | Estimate |
|---|---|---|---|
| T4.51 | Review pyproject.toml metadata | `pyproject.toml` | 1h |
| T4.52 | Add long_description from README | `pyproject.toml` | 30m |
| T4.53 | Add classifiers, keywords | `pyproject.toml` | 30m |
| T4.54 | Add LICENSE file | `LICENSE` | 30m |
| T4.55 | Build wheel + sdist locally | `dist/` | 1h |
| T4.56 | Test install từ local dist | - | 1h |
| T4.57 | Setup PyPI account + token | - | 30m |
| T4.58 | Publish to Test PyPI first | - | 1h |
| T4.59 | Verify install từ Test PyPI | - | 1h |
| T4.60 | Publish to Production PyPI | - | 1h |
| T4.61 | Tag v0.1.0 trong git | - | 30m |
| T4.62 | Create GitHub release | - | 1h |

### 4.6. uvx Support (Day 4)

| ID | Task | File | Estimate |
|---|---|---|---|
| T4.63 | Verify `uvx mcp-markdown-rag` works | - | 1h |
| T4.64 | Test on different platforms (macOS M1) | - | 1h |
| T4.65 | Add uvx usage to README | `README.md` | 1h |

### 4.7. Final Tests (Day 4-5)

| ID | Task | File | Estimate |
|---|---|---|---|
| T4.66 | Increase coverage to ≥85% | All tests | 3h |
| T4.67 | Test on Python 3.10, 3.11, 3.12 | CI matrix | 1.5h |
| T4.68 | Test on macOS, Linux, Windows | CI matrix | 1.5h |
| T4.69 | Setup GitHub Actions CI | `.github/workflows/ci.yml` | 2h |
| T4.70 | Setup GitHub Actions release | `.github/workflows/release.yml` | 1.5h |
| T4.71 | Pre-commit hooks final | `.pre-commit-config.yaml` | 1h |
| T4.72 | Mypy strict mode | `mypy.ini` | 1.5h |
| T4.73 | Ruff final config | `pyproject.toml` | 30m |

### 4.8. Optional Demo (Day 5)

| ID | Task | File | Estimate |
|---|---|---|---|
| T4.74 | Demo GIF: search workflow | `docs/demo/` | 1.5h |
| T4.75 | Demo GIF: Claude Desktop integration | `docs/demo/` | 1.5h |
| T4.76 | Example workspace config | `examples/mood-tracker-config.yaml` | 1h |
| T4.77 | Example MCP client script | `examples/mcp_client_example.py` | 1.5h |

### 4.9. Release (Day 5)

| ID | Task | File | Estimate |
|---|---|---|---|
| T4.78 | Final commit + tag v0.1.0 | - | 30m |
| T4.79 | GitHub release v0.1.0 | - | 1h |
| T4.80 | Announce trên social (optional) | - | 30m |

---

## 5. Files to create/update

```
mcp-markdown-rag/
├── README.md                          # UPDATE
├── CHANGELOG.md                       # NEW
├── LICENSE                            # NEW
├── pyproject.toml                     # UPDATE
├── mypy.ini                           # NEW
├── .github/
│   └── workflows/
│       ├── ci.yml                      # NEW
│       └── release.yml                 # NEW
├── docs/
│   ├── CLAUDE_INTEGRATION.md          # NEW
│   ├── CURSOR_INTEGRATION.md          # NEW
│   ├── VSCODE_INTEGRATION.md          # NEW
│   ├── CONFIGURATION.md               # NEW
│   ├── PERFORMANCE.md                 # NEW
│   ├── FAQ.md                         # NEW
│   └── demo/                          # NEW (optional)
│       ├── search.gif
│       └── claude-desktop.gif
├── examples/
│   ├── mood-tracker-config.yaml       # NEW
│   └── mcp_client_example.py          # NEW
├── scripts/
│   ├── profile_indexer.py             # NEW
│   ├── profile_retriever.py           # NEW
│   ├── profile_memory.py              # NEW
│   └── benchmark.py                   # NEW
├── src/mcp_markdown_rag/
│   ├── exceptions.py                  # NEW
│   └── logging.py                     # NEW
└── tests/
    ├── e2e/                           # NEW
    │   ├── setup_moodtracker.py
    │   ├── test_index_moodtracker.py
    │   ├── test_queries.py
    │   ├── test_metrics.py
    │   ├── test_regression.py
    │   └── fixtures/
    │       └── expected.py
    └── test_error_handling.py         # NEW
```

---

## 6. E2E Test Plan chi tiết

### 6.1 Test Queries Suite (20 queries)

```python
# tests/e2e/fixtures/expected.py

EXPECTED_QUERIES = [
    {
        "id": "Q01",
        "query": "tính năng MVP",
        "expected_files": [
            "PRD.md",  # Section 3.1 MVP Features
            "Project_Overview.md",  # Core features
            "Functional_Requirements.md",  # FR-001 to FR-011
        ],
        "expected_headings": [
            "3. Features > 3.1 MVP",
            "Core MVP Features",
        ],
        "min_relevance_score": 0.7,
    },
    {
        "id": "Q02",
        "query": "FR-027 weekly report",
        "expected_files": ["Functional_Requirements.md"],
        "expected_headings": ["FR-027"],
        "min_relevance_score": 0.95,  # exact match expected
    },
    {
        "id": "Q03",
        "query": "check-in flow",
        "expected_files": [
            "Use_Cases.md",
            "Wireframes.md",
            "UX_Flows.md",
        ],
        "expected_headings": [
            "UC-001",  # or similar check-in use case
            "WF-003",  # Check-in screen
            "Check-in",
        ],
        "min_relevance_score": 0.7,
    },
    {
        "id": "Q04",
        "query": "tại sao chọn local-first",
        "expected_files": [
            "Project_Overview.md",
            "PRD.md",
        ],
        "expected_headings": [
            "3 Key Architectural Decisions",
            "Privacy Baseline",
        ],
        "min_relevance_score": 0.7,
    },
    {
        "id": "Q05",
        "query": "weekly report UI",
        "expected_files": [
            "Functional_Requirements.md",  # FR-027
            "Wireframes.md",  # WF-008
            "UX_Flows.md",  # Weekly Report flow
        ],
        "expected_headings": ["FR-027", "WF-008"],
        "min_relevance_score": 0.7,
    },
    # ... 15 more queries
]
```

### 6.2 Test Metrics Implementation

```python
# tests/e2e/test_metrics.py
import math
from typing import List

def compute_ndcg(relevance: List[int], k: int = 5) -> float:
    """Compute nDCG@k."""
    dcg = sum(rel / math.log2(rank + 2) for rank, rel in enumerate(relevance[:k]))
    ideal_relevance = sorted(relevance, reverse=True)[:k]
    idcg = sum(rel / math.log2(rank + 2) for rank, rel in enumerate(ideal_relevance))
    return dcg / idcg if idcg > 0 else 0.0

def compute_mrr(relevance_list: List[List[int]]) -> float:
    """Compute Mean Reciprocal Rank."""
    rr_sum = 0.0
    for relevance in relevance_list:
        for rank, rel in enumerate(relevance, start=1):
            if rel > 0:
                rr_sum += 1.0 / rank
                break
    return rr_sum / len(relevance_list) if relevance_list else 0.0

def compute_precision_at_k(relevance: List[int], k: int = 5) -> float:
    """Compute Precision@k."""
    return sum(relevance[:k]) / k if k > 0 else 0.0


def test_e2e_retrieval_quality():
    """Run all 20 queries và compute metrics."""
    ndcg_scores = []
    mrr_relevances = []
    
    for test_case in EXPECTED_QUERIES:
        results = retriever.search(test_case["query"], top_k=5)
        
        # Compute relevance for each result
        relevance = []
        for r in results:
            is_relevant = (
                any(exp in r.file_path for exp in test_case["expected_files"]) and
                any(exp in "#".join(r.heading_chain) for exp in test_case["expected_headings"])
            )
            relevance.append(1 if is_relevant else 0)
        
        ndcg_scores.append(compute_ndcg(relevance, k=5))
        mrr_relevances.append(relevance)
    
    avg_ndcg = sum(ndcg_scores) / len(ndcg_scores)
    mrr = compute_mrr(mrr_relevances)
    
    # Acceptance
    assert avg_ndcg >= 0.75, f"nDCG@5 = {avg_ndcg:.3f}, expected ≥ 0.75"
    assert mrr >= 0.8, f"MRR = {mrr:.3f}, expected ≥ 0.8"
    
    print(f"\n{'='*60}")
    print(f"E2E Retrieval Quality Report")
    print(f"{'='*60}")
    print(f"nDCG@5: {avg_ndcg:.3f} (target ≥ 0.75)")
    print(f"MRR:    {mrr:.3f} (target ≥ 0.80)")
    print(f"Queries: {len(EXPECTED_QUERIES)}")
```

### 6.3 E2E Test Runner

```python
# tests/e2e/test_index_moodtracker.py
import time
import subprocess
from pathlib import Path

def test_index_moodtracker_workspace(tmp_path):
    """End-to-end: tạo workspace, index MoodTracker, verify."""
    
    # 1. Setup workspace
    mood_path = Path("MoodTracker")
    assert mood_path.exists(), "MoodTracker folder not found"
    
    # Add workspace via CLI
    result = subprocess.run([
        "mcp-markdown-rag", "workspace", "add",
        "mood-tracker-e2e",
        str(mood_path.absolute())
    ], capture_output=True, text=True)
    assert result.returncode == 0
    
    # 2. Index
    start = time.time()
    result = subprocess.run([
        "mcp-markdown-rag", "index", "mood-tracker-e2e"
    ], capture_output=True, text=True)
    elapsed = time.time() - start
    
    assert result.returncode == 0
    assert "Indexed" in result.stdout
    assert elapsed < 10.0, f"Indexing took {elapsed}s, expected <10s"
    
    # 3. Verify stats
    result = subprocess.run([
        "mcp-markdown-rag", "stats", "mood-tracker-e2e"
    ], capture_output=True, text=True)
    
    assert "Files: 7" in result.stdout or "Files: 8" in result.stdout  # 7 docs
    assert "Chunks:" in result.stdout
    assert "Links:" in result.stdout
    
    # 4. Test search
    result = subprocess.run([
        "mcp-markdown-rag", "search",
        "weekly report requirements",
        "mood-tracker-e2e",
        "--top-k", "3"
    ], capture_output=True, text=True)
    
    assert "FR-027" in result.stdout or "Weekly Report" in result.stdout
```

---

## 7. Performance Benchmarks

### 7.1 Benchmark Script

```python
# scripts/benchmark.py
import time
import statistics
from pathlib import Path

def benchmark_search(retriever, queries: list[str], iterations: int = 100):
    """Benchmark search latency."""
    latencies = []
    
    for _ in range(iterations):
        for query in queries:
            start = time.time()
            retriever.search(query, top_k=5)
            latencies.append((time.time() - start) * 1000)
    
    return {
        "p50": statistics.median(latencies),
        "p95": statistics.quantiles(latencies, n=20)[18],
        "p99": statistics.quantiles(latencies, n=100)[98],
        "mean": statistics.mean(latencies),
        "max": max(latencies),
    }


def benchmark_indexing(indexer, files: list[Path]):
    """Benchmark indexing throughput."""
    start = time.time()
    for file in files:
        indexer.index_file(file)
    elapsed = time.time() - start
    
    return {
        "total_time_s": elapsed,
        "files_per_s": len(files) / elapsed,
        "ms_per_file": (elapsed / len(files)) * 1000,
    }
```

### 7.2 Performance Targets

| Metric | Target | Stretch |
|---|---|---|
| Search p50 | <300ms | <100ms |
| Search p95 | <500ms | <300ms |
| Search p99 | <1000ms | <500ms |
| Index 7 files | <5s | <3s |
| Memory (idle) | <500MB | <300MB |
| Memory (searching) | <1GB | <700MB |
| Cold start (load model) | <10s | <5s |

---

## 8. CI/CD Setup

### 8.1 GitHub Actions CI

```yaml
# .github/workflows/ci.yml
name: CI

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ${{ matrix.os }}
    strategy:
      matrix:
        os: [ubuntu-latest, macos-latest, windows-latest]
        python-version: ["3.10", "3.11", "3.12"]
    
    steps:
      - uses: actions/checkout@v4
      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: ${{ matrix.python-version }}
      
      - name: Install dependencies
        run: |
          pip install -e ".[dev]"
      
      - name: Run tests
        run: |
          pytest tests/ -v --cov=mcp_markdown_rag --cov-report=xml
      
      - name: Upload coverage
        uses: codecov/codecov-action@v3
```

### 8.2 Release Workflow

```yaml
# .github/workflows/release.yml
name: Release

on:
  push:
    tags: ["v*"]

jobs:
  release:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
      - run: pip install build
      - run: python -m build
      - uses: pypa/gh-action-pypi-publish@release/v1
        with:
          password: ${{ secrets.PYPI_TOKEN }}
```

---

## 9. Documentation Structure

### 9.1 README.md Outline

```markdown
# MCP-Markdown-RAG

> Professional RAG for Markdown docs via MCP

## Features
- Hybrid search (semantic + keyword)
- Multi-workspace
- Knowledge graph
- Auto-indexing
- Cross-encoder reranking
- Vietnamese support

## Quick Start
\`\`\`bash
pip install mcp-markdown-rag
# or
uvx mcp-markdown-rag

# Setup
mcp-markdown-rag workspace add myproject ~/docs

# Use
mcp-markdown-rag search "my query"
\`\`\`

## Integration with AI Agents
- Claude Desktop
- Cursor
- VS Code (Cline/Continue)

## Architecture
[Link to MASTER doc]

## Configuration
[Link to docs/CONFIGURATION.md]

## Performance
[Link to docs/PERFORMANCE.md]

## Contributing
[Link to CONTRIBUTING.md]

## License
MIT
```

### 9.2 Claude Desktop Integration Guide

```markdown
# Claude Desktop Integration

## 1. Install
\`\`\`bash
pip install mcp-markdown-rag
\`\`\`

## 2. Configure Claude Desktop
Edit `~/Library/Application Support/Claude/claude_desktop_config.json`:

\`\`\`json
{
  "mcpServers": {
    "markdown-rag": {
      "command": "uvx",
      "args": ["mcp-markdown-rag", "serve", "--workspace", "mood-tracker"]
    }
  }
}
\`\`\`

## 3. Restart Claude Desktop

## 4. Test
Ask Claude: "What are the MVP features in my project?"
→ Claude will use search_markdown tool automatically
```

---

## 10. Acceptance Criteria

Phase 4 hoàn thành khi:

- [ ] E2E test pass trên MoodTracker (7 files indexed, search works)
- [ ] 20+ test queries, nDCG@5 ≥ 0.75, MRR ≥ 0.8
- [ ] Performance targets đạt: search <500ms p95, index <5s
- [ ] Memory <500MB idle, <1GB searching
- [ ] Tất cả exception paths có error handling
- [ ] Helpful error messages
- [ ] README đầy đủ + clear
- [ ] 3 integration guides (Claude, Cursor, VS Code)
- [ ] PyPI package published
- [ ] `pip install mcp-markdown-rag` works
- [ ] `uvx mcp-markdown-rag` works
- [ ] GitHub release v0.1.0 created
- [ ] CI passes trên 3 OS × 3 Python versions
- [ ] Code coverage ≥ 85%
- [ ] Mypy strict pass
- [ ] Ruff pass
- [ ] Pre-commit hooks pass

---

## 11. Risks & Mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| PyPI publish fail | Delay release | Test on TestPyPI first, fix issues |
| Performance không đạt target | Bad UX | Profile, optimize, fallback options |
| E2E test fail unexpectedly | Block release | Manual review, fix code not test |
| Cross-platform bug | User complaints | Test matrix, careful platform-specific code |
| E2E queries kém chất lượng | Bad metrics | Manual curation by human |
| Memory leak trong long-running | Server crash | Memory profiling, cleanup |
| Documentation outdated | Bad onboarding | Generate from docstrings |

---

## 12. Definition of Done

1. Tất cả tasks T4.1 → T4.80 hoàn thành
2. E2E test pass trên MoodTracker thực tế
3. Retrieval quality: nDCG@5 ≥ 0.75
4. Performance: search <500ms p95, index <5s
5. Code coverage ≥ 85%
6. CI passes trên 3 OS × 3 Python versions
7. PyPI package published
8. GitHub release v0.1.0 created
9. Documentation đầy đủ (README + 6 docs files)
10. Production-ready: zero known blockers

---

## 13. Post-Release (future)

- [ ] User feedback collection
- [ ] Performance v2 (HNSW tuning, async batch)
- [ ] Multi-modal support (images via OCR)
- [ ] Custom parser plugins
- [ ] Web UI (FastAPI + React)
- [ ] Cloud sync (optional)
- [ ] Team collaboration features

---

## 14. References

- `MASTER_MCP_Markdown_RAG.md` §13 (Roadmap Week 4)
- `MASTER_MCP_Markdown_RAG.md` §14 (Use Cases)
- `plans/PHASE_1_FOUNDATION_PARSING.md`
- `plans/PHASE_2_STORAGE_INDEXING.md`
- `plans/PHASE_3_RETRIEVAL_MCP.md`
- [PyPI publishing guide](https://packaging.python.org/tutorials/packaging-projects/)
- [GitHub Actions Python](https://docs.github.com/en/actions/automating-builds-and-tests/building-and-testing-python)
- [nDCG metric](https://en.wikipedia.org/wiki/Discounted_cumulative_gain)
- [MRR metric](https://en.wikipedia.org/wiki/Mean_reciprocal_rank)
