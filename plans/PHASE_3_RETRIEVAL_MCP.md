# Phase 3: Retrieval + MCP Server

> **Tuần 3** — Hybrid retrieval (Vector + BM25 + RRF), graph expansion, query expansion, cross-encoder reranker, filter engine, FastMCP server với tools/resources/prompts.
>
> Nguồn: `MASTER_MCP_Markdown_RAG.md` §13 (Roadmap Week 3).

---

## 1. Mục tiêu

Xây dựng retrieval pipeline hoàn chỉnh với hybrid search, graph expansion, query expansion, reranker, filter, và expose tất cả qua MCP server. Cuối tuần MCP server chạy được, Claude Desktop connect được, search trả về relevant chunks.

---

## 2. Scope

### Trong scope

- **Hybrid Search**: Vector + BM25 + RRF fusion
- **Query Expander**: glossary + synonyms
- **Graph Expander**: 1-2 hop follow links với score decay
- **Cross-Encoder Reranker**: top 10 → top 5
- **Filter Engine**: tags, file_pattern, modified_after, workspace
- **FastMCP Server**:
  - 12 tools: `workspace_*`, `search_markdown`, `get_markdown_file`, `get_markdown_section`, `list_markdown_files`, `reindex`, `get_project_summary`, `search_by_section`
  - 4 resources: `markdown://{ws}/{path}`, `markdown://{ws}/{path}#{heading}`, `markdown-index://{ws}/summary`, `markdown-graph://{ws}/{file}`
  - 1 prompt: `project_context`
- Tool annotations (readOnlyHint, etc.)
- CLI: `serve`

### Ngoài scope (sang phase sau)

- E2E test toàn diện trên MoodTracker → **Phase 4**
- Performance tuning tối ưu → **Phase 4**
- Documentation, packaging, distribution → **Phase 4**

---

## 3. Deliverables

| # | Deliverable | Acceptance |
|---|---|---|
| 1 | Hybrid search với RRF fusion | Vector + BM25 results merged đúng |
| 2 | Query expander | Glossary lookup, synonym expansion |
| 3 | Graph expander | 1-2 hop với score decay |
| 4 | Cross-encoder reranker | Top 10 → top 5, accuracy tăng ≥15% |
| 5 | Filter engine | Tags, file_pattern, date |
| 6 | FastMCP server | All 12 tools, 4 resources, 1 prompt |
| 7 | Tool annotations | Đúng spec MCP |
| 8 | CLI serve command | Stdio + SSE transport |
| 9 | Integration test với MCP client | Claude Desktop connect OK |
| 10 | Test retrieval quality (nDCG, MRR) | ≥0.7 trên MoodTracker queries |

---

## 4. Task Breakdown

### 4.1. Hybrid Search (Day 1-2)

| ID | Task | File | Estimate |
|---|---|---|---|
| T3.1 | `HybridSearcher.__init__` với stores | `src/mcp_markdown_rag/retrieve/hybrid.py` | 1h |
| T3.2 | Vector search call | `src/mcp_markdown_rag/retrieve/hybrid.py` | 1h |
| T3.3 | BM25 search call | `src/mcp_markdown_rag/retrieve/hybrid.py` | 1h |
| T3.4 | RRF fusion algorithm | `src/mcp_markdown_rag/retrieve/hybrid.py` | 2h |
| T3.5 | Score normalization (vector cosine → [0,1]) | `src/mcp_markdown_rag/retrieve/hybrid.py` | 1h |
| T3.6 | Weight config (vector_weight, bm25_weight) | `src/mcp_markdown_rag/retrieve/hybrid.py` | 1h |
| T3.7 | Deduplicate by chunk_id | `src/mcp_markdown_rag/retrieve/hybrid.py` | 1h |
| T3.8 | Return SearchResult list sorted | `src/mcp_markdown_rag/retrieve/hybrid.py` | 1h |
| T3.9 | Unit tests cho RRF | `tests/test_hybrid.py` | 2h |

### 4.2. Query Expander (Day 2)

| ID | Task | File | Estimate |
|---|---|---|---|
| T3.10 | `QueryExpander.__init__` với config | `src/mcp_markdown_rag/retrieve/query_expander.py` | 1h |
| T3.11 | Glossary expansion (FR → Functional Requirement) | `src/mcp_markdown_rag/retrieve/query_expander.py` | 1.5h |
| T3.12 | Synonym expansion (mood ↔ emotion ↔ cảm xúc) | `src/mcp_markdown_rag/retrieve/query_expander.py` | 1.5h |
| T3.13 | Acronym detection (uppercase tokens) | `src/mcp_markdown_rag/retrieve/query_expander.py` | 1h |
| T3.14 | Combine expanded tokens với original | `src/mcp_markdown_rag/retrieve/query_expander.py` | 1h |
| T3.15 | Tokenize Vietnamese correctly | `src/mcp_markdown_rag/retrieve/query_expander.py` | 1h |
| T3.16 | Unit tests cho expansion | `tests/test_query_expander.py` | 1.5h |

### 4.3. Graph Expander (Day 2-3)

| ID | Task | File | Estimate |
|---|---|---|---|
| T3.17 | `GraphExpander.__init__` với stores | `src/mcp_markdown_rag/retrieve/graph_expander.py` | 1h |
| T3.18 | `expand(initial_chunks, hops, decay)` | `src/mcp_markdown_rag/retrieve/graph_expander.py` | 2h |
| T3.19 | BFS traversal với visited set | `src/mcp_markdown_rag/retrieve/graph_expander.py` | 1.5h |
| T3.20 | Score decay theo hop distance | `src/mcp_markdown_rag/retrieve/graph_expander.py` | 1h |
| T3.21 | Get top chunk từ linked files | `src/mcp_markdown_rag/retrieve/graph_expander.py` | 1.5h |
| T3.22 | Merge với initial results | `src/mcp_markdown_rag/retrieve/graph_expander.py` | 1h |
| T3.23 | Prevent cycles (visited set) | `src/mcp_markdown_rag/retrieve/graph_expander.py` | 1h |
| T3.24 | Time budget để tránh long traversal | `src/mcp_markdown_rag/retrieve/graph_expander.py` | 1.5h |
| T3.25 | Unit tests cho graph expansion | `tests/test_graph_expander.py` | 2h |

### 4.4. Cross-Encoder Reranker (Day 3-4)

| ID | Task | File | Estimate |
|---|---|---|---|
| T3.26 | `CrossEncoderReranker` class | `src/mcp_markdown_rag/retrieve/reranker.py` | 1h |
| T3.27 | Load `cross-encoder/ms-marco-MiniLM-L-6-v2` | `src/mcp_markdown_rag/retrieve/reranker.py` | 1h |
| T3.28 | `rerank(query, chunks, top_n)` method | `src/mcp_markdown_rag/retrieve/reranker.py` | 2h |
| T3.29 | Batch predict với progress callback | `src/mcp_markdown_rag/retrieve/reranker.py` | 1.5h |
| T3.30 | Score normalization | `src/mcp_markdown_rag/retrieve/reranker.py` | 1h |
| T3.31 | Fallback nếu model fail | `src/mcp_markdown_rag/retrieve/reranker.py` | 1h |
| T3.32 | Unit tests cho reranker | `tests/test_reranker.py` | 1.5h |

### 4.5. Filter Engine (Day 4)

| ID | Task | File | Estimate |
|---|---|---|---|
| T3.33 | `FilterEngine` class | `src/mcp_markdown_rag/retrieve/filter.py` | 1h |
| T3.34 | Filter by tags (OR logic) | `src/mcp_markdown_rag/retrieve/filter.py` | 1h |
| T3.35 | Filter by file_pattern (glob) | `src/mcp_markdown_rag/retrieve/filter.py` | 1.5h |
| T3.36 | Filter by modified_after (date) | `src/mcp_markdown_rag/retrieve/filter.py` | 1h |
| T3.37 | Filter by workspace | `src/mcp_markdown_rag/retrieve/filter.py` | 1h |
| T3.38 | Combine multiple filters (AND) | `src/mcp_markdown_rag/retrieve/filter.py` | 1h |
| T3.39 | Unit tests cho filter | `tests/test_filter.py` | 1.5h |

### 4.6. Unified Retriever (Day 4-5)

| ID | Task | File | Estimate |
|---|---|---|---|
| T3.40 | `Retriever` class (orchestrates all) | `src/mcp_markdown_rag/retrieve/retriever.py` | 1.5h |
| T3.41 | `search(query, top_k, ...)` main method | `src/mcp_markdown_rag/retrieve/retriever.py` | 2h |
| T3.42 | Pipeline: expand → hybrid search → graph expand → rerank → filter | `src/mcp_markdown_rag/retrieve/retriever.py` | 2.5h |
| T3.43 | Cache results (LRU) cho repeated queries | `src/mcp_markdown_rag/retrieve/retriever.py` | 1.5h |
| T3.44 | Return enriched `SearchResult` với full chunk | `src/mcp_markdown_rag/retrieve/retriever.py` | 1.5h |
| T3.45 | Telemetry (timing, counts) | `src/mcp_markdown_rag/retrieve/retriever.py` | 1h |
| T3.46 | Integration tests | `tests/test_retriever.py` | 2.5h |

### 4.7. FastMCP Server - Core (Day 5-6)

| ID | Task | File | Estimate |
|---|---|---|---|
| T3.47 | Setup FastMCP với workspace context | `src/mcp_markdown_rag/server.py` | 1.5h |
| T3.48 | Server lifespan management (init/teardown) | `src/mcp_markdown_rag/server.py` | 1.5h |
| T3.49 | Load active workspace on startup | `src/mcp_markdown_rag/server.py` | 1h |
| T3.50 | Stdio transport setup | `src/mcp_markdown_rag/server.py` | 1h |
| T3.51 | SSE transport setup (optional) | `src/mcp_markdown_rag/server.py` | 1.5h |
| T3.52 | Error handling + logging | `src/mcp_markdown_rag/server.py` | 1.5h |

### 4.8. MCP Tools (Day 6-7)

| ID | Task | File | Estimate |
|---|---|---|---|
| T3.53 | `workspace_list` tool | `src/mcp_markdown_rag/server.py` | 1h |
| T3.54 | `workspace_use` tool | `src/mcp_markdown_rag/server.py` | 1h |
| T3.55 | `workspace_add` tool | `src/mcp_markdown_rag/server.py` | 1.5h |
| T3.56 | `workspace_remove` tool | `src/mcp_markdown_rag/server.py` | 1h |
| T3.57 | `workspace_info` tool | `src/mcp_markdown_rag/server.py` | 1h |
| T3.58 | `search_markdown` tool (main) | `src/mcp_markdown_rag/server.py` | 2.5h |
| T3.59 | `get_markdown_file` tool | `src/mcp_markdown_rag/server.py` | 1.5h |
| T3.60 | `get_markdown_section` tool | `src/mcp_markdown_rag/server.py` | 1.5h |
| T3.61 | `list_markdown_files` tool | `src/mcp_markdown_rag/server.py` | 1.5h |
| T3.62 | `reindex` tool | `src/mcp_markdown_rag/server.py` | 1.5h |
| T3.63 | `get_project_summary` tool | `src/mcp_markdown_rag/server.py` | 2h |
| T3.64 | `search_by_section` tool | `src/mcp_markdown_rag/server.py` | 1.5h |
| T3.65 | Tool annotations (`readOnlyHint`, etc.) | `src/mcp_markdown_rag/server.py` | 1.5h |
| T3.66 | Tool descriptions (docstrings) | `src/mcp_markdown_rag/server.py` | 1.5h |

### 4.9. MCP Resources (Day 7)

| ID | Task | File | Estimate |
|---|---|---|---|
| T3.67 | `markdown://{ws}/{path}` resource | `src/mcp_markdown_rag/server.py` | 2h |
| T3.68 | `markdown://{ws}/{path}#{heading}` resource | `src/mcp_markdown_rag/server.py` | 2h |
| T3.69 | `markdown-index://{ws}/summary` resource | `src/mcp_markdown_rag/server.py` | 1.5h |
| T3.70 | `markdown-graph://{ws}/{file}` resource | `src/mcp_markdown_rag/server.py` | 1.5h |

### 4.10. MCP Prompts (Day 7)

| ID | Task | File | Estimate |
|---|---|---|---|
| T3.71 | `project_context` prompt template | `src/mcp_markdown_rag/server.py` | 2h |
| T3.72 | Auto-fill với project info từ workspace | `src/mcp_markdown_rag/server.py` | 1.5h |

### 4.11. CLI Serve (Day 7)

| ID | Task | File | Estimate |
|---|---|---|---|
| T3.73 | `serve` command với transport flag | `cli/serve.py` | 1.5h |
| T3.74 | `--workspace` flag | `cli/serve.py` | 1h |
| T3.75 | `--port` flag (SSE) | `cli/serve.py` | 1h |
| T3.76 | Rich logging output | `cli/serve.py` | 1h |

### 4.12. Tests (Day 7-8)

| ID | Task | File | Estimate |
|---|---|---|---|
| T3.77 | Test hybrid search RRF | `tests/test_hybrid.py` | 2h |
| T3.78 | Test query expansion | `tests/test_query_expander.py` | 1.5h |
| T3.79 | Test graph expansion | `tests/test_graph_expander.py` | 2h |
| T3.80 | Test reranker | `tests/test_reranker.py` | 1.5h |
| T3.81 | Test filter engine | `tests/test_filter.py` | 1.5h |
| T3.82 | Test unified retriever | `tests/test_retriever.py` | 2.5h |
| T3.83 | Test MCP server tools (mock) | `tests/test_server.py` | 3h |
| T3.84 | Test MCP resources | `tests/test_server_resources.py` | 2h |
| T3.85 | Test MCP prompts | `tests/test_server_prompts.py` | 1.5h |
| T3.86 | Integration test với MCP client | `tests/test_mcp_integration.py` | 2.5h |
| T3.87 | Retrieval quality metrics (nDCG, MRR) | `tests/test_retrieval_quality.py` | 2.5h |

---

## 5. Files to create

```
src/mcp_markdown_rag/
├── retrieve/
│   ├── __init__.py
│   ├── hybrid.py                 # NEW: Vector + BM25 + RRF
│   ├── query_expander.py         # NEW
│   ├── graph_expander.py         # NEW
│   ├── reranker.py               # NEW
│   ├── filter.py                 # NEW
│   └── retriever.py              # NEW: orchestrator
└── server.py                     # NEW: FastMCP server

cli/
├── __init__.py
└── serve.py                      # NEW

tests/
├── test_hybrid.py
├── test_query_expander.py
├── test_graph_expander.py
├── test_reranker.py
├── test_filter.py
├── test_retriever.py
├── test_server.py
├── test_server_resources.py
├── test_server_prompts.py
├── test_mcp_integration.py
└── test_retrieval_quality.py
```

---

## 6. Key Code Snippets

### 6.1 Hybrid Search with RRF

```python
# src/mcp_markdown_rag/retrieve/hybrid.py
from mcp_markdown_rag.store.vector_store import ChromaVectorStore
from mcp_markdown_rag.store.sqlite_fts import SQLiteFTSStore
from mcp_markdown_rag.ingest.embedder import Embedder
from mcp_markdown_rag.models import SearchResult
from typing import Optional

class HybridSearcher:
    def __init__(
        self,
        vector_store: ChromaVectorStore,
        fts_store: SQLiteFTSStore,
        embedder: Embedder,
        vector_weight: float = 0.6,
        bm25_weight: float = 0.4,
        rrf_k: int = 60
    ):
        self.vector_store = vector_store
        self.fts_store = fts_store
        self.embedder = embedder
        self.vector_weight = vector_weight
        self.bm25_weight = bm25_weight
        self.rrf_k = rrf_k
    
    def search(
        self,
        query: str,
        top_k: int = 20,
        filter: Optional[dict] = None
    ) -> list[SearchResult]:
        """Hybrid search: vector + BM25, merged với RRF."""
        
        # 1. Vector search
        query_embedding = self.embedder.embed_query(query)
        vector_results = self.vector_store.query(
            query_embedding=query_embedding,
            top_k=top_k,
            filter=filter
        )
        
        # 2. BM25 search
        bm25_results = self.fts_store.query(
            query=query,
            top_k=top_k,
            filter=filter
        )
        
        # 3. RRF fusion
        merged = self._rrf_fusion(vector_results, bm25_results)
        return merged[:top_k]
    
    def _rrf_fusion(
        self,
        vector_results: list[SearchResult],
        bm25_results: list[SearchResult]
    ) -> list[SearchResult]:
        scores: dict[str, float] = {}
        chunks_map: dict[str, SearchResult] = {}
        
        # Vector results
        for rank, chunk in enumerate(vector_results, start=1):
            cid = chunk.chunk_id
            scores[cid] = scores.get(cid, 0) + self.vector_weight * (1.0 / (self.rrf_k + rank))
            chunks_map[cid] = chunk
        
        # BM25 results
        for rank, chunk in enumerate(bm25_results, start=1):
            cid = chunk.chunk_id
            scores[cid] = scores.get(cid, 0) + self.bm25_weight * (1.0 / (self.rrf_k + rank))
            if cid not in chunks_map:
                chunks_map[cid] = chunk
        
        # Sort by RRF score
        sorted_chunks = sorted(
            chunks_map.values(),
            key=lambda c: scores[c.chunk_id],
            reverse=True
        )
        return sorted_chunks
```

### 6.2 Query Expander

```python
# src/mcp_markdown_rag/retrieve/query_expander.py
import re
from typing import Optional
from dataclasses import dataclass

@dataclass
class ExpansionConfig:
    glossary: dict[str, str]  # "FR" → "Functional Requirement"
    synonyms: dict[str, list[str]]  # "mood" → ["emotion", "feeling", "cảm xúc"]
    enabled: bool = True

class QueryExpander:
    def __init__(self, config: ExpansionConfig):
        self.config = config
        # Build reverse synonyms: "cảm xúc" → "mood"
        self._reverse_synonyms = {}
        for key, vals in config.synonyms.items():
            for v in vals:
                self._reverse_synonyms[v.lower()] = key
            self._reverse_synonyms[key.lower()] = key
    
    def expand(self, query: str) -> str:
        if not self.config.enabled:
            return query
        
        tokens = self._tokenize(query)
        expanded_tokens = set()
        
        for token in tokens:
            expanded_tokens.add(token)
            
            # Glossary expansion (case-sensitive for acronyms)
            if token in self.config.glossary:
                expanded_tokens.add(self.config.glossary[token])
            
            # Synonym expansion (case-insensitive)
            token_lower = token.lower()
            if token_lower in self._reverse_synonyms:
                expanded_tokens.add(self._reverse_synonyms[token_lower])
                key = self._reverse_synonyms[token_lower]
                if key in self.config.synonyms:
                    expanded_tokens.update(self.config.synonyms[key])
            
            # Acronym detection (all uppercase, 2-5 chars)
            if token.isupper() and 2 <= len(token) <= 5:
                if token in self.config.glossary:
                    expanded_tokens.add(self.config.glossary[token])
        
        return " ".join(expanded_tokens)
    
    def _tokenize(self, query: str) -> list[str]:
        # Simple tokenize: split by whitespace and punctuation
        return [t for t in re.split(r'[\s,.!?;:()\[\]]+', query) if t]
```

### 6.3 Graph Expander

```python
# src/mcp_markdown_rag/retrieve/graph_expander.py
from mcp_markdown_rag.store.graph_store import GraphStore
from mcp_markdown_rag.store.vector_store import ChromaVectorStore
from mcp_markdown_rag.models import SearchResult
from typing import Optional

class GraphExpander:
    def __init__(
        self,
        graph_store: GraphStore,
        vector_store: ChromaVectorStore,
        max_hops: int = 1,
        decay: float = 0.5,
        top_k_per_neighbor: int = 1
    ):
        self.graph_store = graph_store
        self.vector_store = vector_store
        self.max_hops = max_hops
        self.decay = decay
        self.top_k_per_neighbor = top_k_per_neighbor
    
    def expand(
        self,
        initial_chunks: list[SearchResult],
        query_embedding: Optional[list[float]] = None,
        workspace: str = None
    ) -> list[SearchResult]:
        """Follow links từ initial chunks, expand 1-2 hops với score decay."""
        visited = {c.chunk_id: c for c in initial_chunks}
        expanded = list(initial_chunks)
        frontier = initial_chunks
        
        for hop in range(1, self.max_hops + 1):
            next_frontier = []
            for chunk in frontier:
                # Get linked files
                linked_files = self.graph_store.get_outgoing_links(
                    chunk.file_path, workspace or ""
                )
                
                for link in linked_files:
                    # Skip external/unresolved
                    if not link.target_file or link.target_file == chunk.file_path:
                        continue
                    
                    # Get best chunk from linked file (by semantic similarity if embedding)
                    if query_embedding:
                        neighbors = self.vector_store.query(
                            query_embedding=query_embedding,
                            top_k=self.top_k_per_neighbor,
                            filter={"file_path": link.target_file}
                        )
                    else:
                        # Fallback: take first chunk
                        neighbors = self.vector_store.query(
                            query="",  # BM25 not available here, just get any
                            top_k=self.top_k_per_neighbor,
                            filter={"file_path": link.target_file}
                        )
                    
                    for neighbor in neighbors:
                        if neighbor.chunk_id not in visited:
                            neighbor.score = chunk.score * (self.decay ** hop)
                            visited[neighbor.chunk_id] = neighbor
                            next_frontier.append(neighbor)
                            expanded.append(neighbor)
            
            frontier = next_frontier
            if not frontier:
                break
        
        return expanded
```

### 6.4 Cross-Encoder Reranker

```python
# src/mcp_markdown_rag/retrieve/reranker.py
from sentence_transformers import CrossEncoder
from mcp_markdown_rag.models import SearchResult

class CrossEncoderReranker:
    def __init__(
        self,
        model_name: str = "cross-encoder/ms-marco-MiniLM-L-6-v2",
        device: str = "auto"
    ):
        self.model_name = model_name
        self.device = device
        self._model = None
    
    @property
    def model(self) -> CrossEncoder:
        if self._model is None:
            self._model = CrossEncoder(self.model_name, device=self.device)
        return self._model
    
    def rerank(
        self,
        query: str,
        chunks: list[SearchResult],
        top_n: int = 5
    ) -> list[SearchResult]:
        if not chunks:
            return chunks
        
        pairs = [(query, c.content) for c in chunks]
        scores = self.model.predict(pairs, show_progress_bar=False)
        
        for chunk, score in zip(chunks, scores):
            chunk.score = float(score)
        
        chunks.sort(key=lambda c: c.score, reverse=True)
        return chunks[:top_n]
```

### 6.5 Unified Retriever

```python
# src/mcp_markdown_rag/retrieve/retriever.py
from functools import lru_cache
from mcp_markdown_rag.retrieve.hybrid import HybridSearcher
from mcp_markdown_rag.retrieve.query_expander import QueryExpander, ExpansionConfig
from mcp_markdown_rag.retrieve.graph_expander import GraphExpander
from mcp_markdown_rag.retrieve.reranker import CrossEncoderReranker
from mcp_markdown_rag.retrieve.filter import FilterEngine
from mcp_markdown_rag.ingest.embedder import Embedder
from mcp_markdown_rag.store.vector_store import ChromaVectorStore
from mcp_markdown_rag.store.sqlite_fts import SQLiteFTSStore
from mcp_markdown_rag.store.graph_store import GraphStore
from mcp_markdown_rag.models import SearchResult
from typing import Optional
import time

class Retriever:
    def __init__(
        self,
        workspace: str,
        vector_store: ChromaVectorStore,
        fts_store: SQLiteFTSStore,
        graph_store: GraphStore,
        embedder: Embedder,
        expansion_config: Optional[ExpansionConfig] = None,
        enable_reranker: bool = True,
        enable_graph_expansion: bool = True
    ):
        self.workspace = workspace
        self.vector_store = vector_store
        self.fts_store = fts_store
        self.graph_store = graph_store
        self.embedder = embedder
        self.hybrid = HybridSearcher(vector_store, fts_store, embedder)
        self.query_expander = QueryExpander(expansion_config or ExpansionConfig({}, {}))
        self.graph_expander = GraphExpander(graph_store, vector_store)
        self.reranker = CrossEncoderReranker() if enable_reranker else None
        self.filter_engine = FilterEngine()
        self.enable_graph_expansion = enable_graph_expansion
    
    def search(
        self,
        query: str,
        top_k: int = 5,
        tags: Optional[list[str]] = None,
        file_pattern: Optional[str] = None,
        expand_graph: bool = True,
        expand_hops: int = 1,
        enable_rerank: bool = True
    ) -> list[SearchResult]:
        start = time.time()
        telemetry = {}
        
        # 1. Query expansion
        expanded_query = self.query_expander.expand(query)
        telemetry["expanded_query"] = expanded_query
        
        # 2. Build filter
        filter_dict = {"workspace": self.workspace}
        if tags:
            filter_dict["tags"] = tags
        if file_pattern:
            filter_dict["file_pattern"] = file_pattern
        
        # 3. Hybrid search (top 20)
        hybrid_results = self.hybrid.search(
            expanded_query, 
            top_k=20, 
            filter=filter_dict
        )
        telemetry["hybrid_count"] = len(hybrid_results)
        
        # 4. Graph expansion
        if expand_graph and self.enable_graph_expansion:
            query_embedding = self.embedder.embed_query(expanded_query)
            expanded = self.graph_expander.expand(
                hybrid_results, 
                query_embedding=query_embedding,
                workspace=self.workspace,
                max_hops=expand_hops
            )
        else:
            expanded = hybrid_results
        telemetry["expanded_count"] = len(expanded)
        
        # 5. Rerank
        if enable_rerank and self.reranker:
            final = self.reranker.rerank(query, expanded, top_n=top_k)
        else:
            final = expanded[:top_k]
        telemetry["final_count"] = len(final)
        
        telemetry["total_time_ms"] = int((time.time() - start) * 1000)
        # Attach telemetry to first result for debugging
        if final:
            final[0].telemetry = telemetry
        
        return final
```

### 6.6 FastMCP Server

```python
# src/mcp_markdown_rag/server.py
from mcp.server.fastmcp import FastMCP, Context
from mcp.server.fastmcp.utilities.logging import get_logger
from mcp_markdown_rag.workspace.manager import WorkspaceManager
from mcp_markdown_rag.retrieve.retriever import Retriever
from mcp_markdown_rag.ingest.indexer import Indexer
from mcp_markdown_rag.models import SearchResult
from typing import Optional
from contextlib import asynccontextmanager

logger = get_logger(__name__)

@asynccontextmanager
async def lifespan(server: FastMCP):
    """Initialize active workspace on startup."""
    manager = WorkspaceManager()
    active = manager.get_active()
    if active:
        workspace = manager.info(active)
        # Init retriever
        # ... load stores, embedder
        # server.state.retriever = retriever
    yield
    # Cleanup

mcp = FastMCP("markdown-rag", lifespan=lifespan)

# === Workspace tools ===

@mcp.tool(
    name="workspace_list",
    description="List all available markdown workspaces"
)
async def workspace_list() -> list[dict]:
    """Returns list of workspaces with their paths and stats."""
    manager = WorkspaceManager()
    workspaces = manager.list()
    return [
        {
            "name": ws.name,
            "display_name": ws.display_name,
            "path": ws.path,
            "file_count": ws.file_count,
            "chunk_count": ws.chunk_count,
            "last_indexed": ws.last_indexed.isoformat() if ws.last_indexed else None
        }
        for ws in workspaces
    ]

@mcp.tool(
    name="workspace_use",
    description="Switch the active workspace"
)
async def workspace_use(name: str) -> str:
    """Switch active workspace. Returns confirmation message."""
    manager = WorkspaceManager()
    manager.use(name)
    return f"Switched to workspace '{name}'"

# === Search tools ===

@mcp.tool(
    name="search_markdown",
    description="Hybrid semantic + keyword search across markdown files in the active workspace. Returns top relevant chunks with file path, heading, content preview, and score.",
    annotations={"readOnlyHint": True, "idempotentHint": True}
)
async def search_markdown(
    query: str,
    top_k: int = 5,
    tags: Optional[list[str]] = None,
    file_pattern: Optional[str] = None,
    expand_graph: bool = True,
    expand_hops: int = 1,
    workspace: Optional[str] = None
) -> list[dict]:
    """
    Search the indexed markdown files in the active workspace.
    
    Use this when the user asks about project documentation, specifications,
    requirements, or any content stored in markdown files.
    
    Args:
        query: Natural language search query
        top_k: Number of results to return (default 5)
        tags: Optional filter by frontmatter tags
        file_pattern: Optional glob pattern (e.g., "**/ADR/*.md")
        expand_graph: Follow markdown links for context (default True)
        expand_hops: How many hops to follow (1-2, default 1)
        workspace: Override active workspace
    """
    # Get retriever for workspace
    retriever = get_retriever(workspace)
    results = retriever.search(
        query=query,
        top_k=top_k,
        tags=tags,
        file_pattern=file_pattern,
        expand_graph=expand_graph,
        expand_hops=expand_hops
    )
    return [
        {
            "chunk_id": r.chunk_id,
            "score": r.score,
            "file_path": r.file_path,
            "heading_chain": r.heading_chain,
            "content": r.content[:500],  # Truncate for response
            "content_preview": r.content_preview
        }
        for r in results
    ]

@mcp.tool(name="get_markdown_file", description="Get full content of a markdown file")
async def get_markdown_file(
    path: str,
    workspace: Optional[str] = None
) -> str:
    """Read full content of a markdown file by path."""
    # ...
    pass

# === Resources ===

@mcp.resource("markdown://{workspace}/{path}")
async def get_markdown_resource(workspace: str, path: str) -> str:
    """Expose markdown file content as MCP resource."""
    # ...
    pass

@mcp.resource("markdown://{workspace}/{path}#{heading}")
async def get_markdown_section_resource(workspace: str, path: str, heading: str) -> str:
    """Expose a specific section as MCP resource."""
    # ...
    pass

# === Prompts ===

@mcp.prompt()
async def project_context(workspace: Optional[str] = None) -> str:
    """Generate a system prompt with project context from markdown docs."""
    # Get project summary
    # ...
    return f"""
You are working on project {workspace}. The following documentation is available:

{summary}

Use the search_markdown tool to find relevant information before answering.
"""
```

---

## 7. Test Plan

### 7.1 Unit Tests

| Test | File | Description |
|---|---|---|
| `test_hybrid_rrf_basic` | `test_hybrid.py` | Two lists → RRF merged |
| `test_hybrid_rrf_dedup` | `test_hybrid.py` | Same chunk both lists |
| `test_hybrid_weights` | `test_hybrid.py` | Different weights affect ranking |
| `test_query_expand_glossary` | `test_query_expander.py` | FR → Functional Requirement |
| `test_query_expand_synonyms` | `test_query_expander.py` | mood → emotion, cảm xúc |
| `test_graph_expand_1_hop` | `test_graph_expander.py` | Direct links |
| `test_graph_expand_2_hop` | `test_graph_expander.py` | Transitive |
| `test_graph_expand_score_decay` | `test_graph_expander.py` | Score halves per hop |
| `test_graph_expand_prevent_cycles` | `test_graph_expander.py` | A → B → A not duplicated |
| `test_reranker_top_n` | `test_reranker.py` | Reduces 10 → 5 |
| `test_reranker_score_change` | `test_reranker.py` | Scores updated |
| `test_filter_tags` | `test_filter.py` | OR logic |
| `test_filter_file_pattern` | `test_filter.py` | Glob match |
| `test_filter_date` | `test_filter.py` | modified_after |
| `test_retriever_full_pipeline` | `test_retriever.py` | End-to-end search |
| `test_mcp_server_tools` | `test_server.py` | Each tool works |
| `test_mcp_server_resources` | `test_server_resources.py` | URI patterns |
| `test_mcp_server_prompts` | `test_server_prompts.py` | Prompt templates |

### 7.2 Integration Test

```python
# tests/test_mcp_integration.py
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

async def test_mcp_server_integration():
    """Test MCP server via stdio client."""
    server_params = StdioServerParameters(
        command="mcp-markdown-rag",
        args=["serve", "--workspace", "mood-tracker-test"]
    )
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            # Test list tools
            tools = await session.list_tools()
            assert "search_markdown" in [t.name for t in tools]
            
            # Test search
            result = await session.call_tool(
                "search_markdown",
                arguments={"query": "weekly report", "top_k": 3}
            )
            assert len(result.content) > 0
            
            # Test resource
            resource = await session.read_resource(
                "markdown://mood-tracker-test/PRD.md"
            )
            assert "PRD" in resource
```

### 7.3 Retrieval Quality Test

```python
# tests/test_retrieval_quality.py
import math

def test_retrieval_ndcg():
    """Test nDCG@5 on MoodTracker queries."""
    queries_with_expected = [
        ("tính năng MVP", ["PRD.md#3. Features#3.1 MVP"]),
        ("FR-027", ["Functional_Requirements.md#FR-027"]),
        ("check-in flow", ["Use_Cases.md#UC-001"]),
        ("weekly report UI", ["Wireframes.md#WF-008"]),
        ("local-first decision", ["Project_Overview.md"]),
    ]
    
    ndcg_scores = []
    for query, expected_files in queries_with_expected:
        results = retriever.search(query, top_k=5)
        # Compute nDCG
        relevance = [
            1 if any(exp in r.file_path + "#" + "#".join(r.heading_chain) for exp in expected_files) else 0
            for r in results
        ]
        ndcg = compute_ndcg(relevance, k=5)
        ndcg_scores.append(ndcg)
    
    avg_ndcg = sum(ndcg_scores) / len(ndcg_scores)
    assert avg_ndcg >= 0.7, f"nDCG@5 = {avg_ndcg}, expected ≥ 0.7"
```

---

## 8. Acceptance Criteria

Phase 3 hoàn thành khi:

- [ ] Hybrid search (Vector + BM25 + RRF) hoạt động đúng
- [ ] Query expansion với glossary + synonyms
- [ ] Graph expansion 1-2 hop với score decay
- [ ] Cross-encoder reranker tăng accuracy ≥15% trên test set
- [ ] Filter engine filter đúng theo tags/file/date
- [ ] FastMCP server chạy được với stdio transport
- [ ] Tất cả 12 tools work, đúng schema
- [ ] Tất cả 4 resources trả về content đúng
- [ ] 1 prompt template hoạt động
- [ ] Tool annotations đúng spec
- [ ] Claude Desktop connect được và call tools thành công
- [ ] nDCG@5 ≥ 0.7 trên MoodTracker test queries
- [ ] Tất cả tests pass, coverage ≥ 80%

---

## 9. Risks & Mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| Cross-encoder download fail | Reranker disabled | Try-catch, fallback to no-rerank, log warning |
| Reranker quá chậm (>2s) | Bad UX | Cache results, async processing, smaller model |
| Graph expansion quá rộng (cycles) | Slow retrieval | Time budget, max_hops limit, visited set |
| MCP protocol version mismatch | Client fail | Pin MCP version, test with multiple clients |
| Vietnamese trong query expansion | Token split sai | Custom tokenizer, test với Vietnamese corpus |
| Memory leak trong retriever | Long-running server crash | Cleanup, explicit dispose |

---

## 10. Dependencies

**Bổ sung vào pyproject.toml:**

```toml
dependencies = [
    "mcp[cli]>=1.0.0",           # FastMCP
    "tenacity>=8.0",             # Already in Phase 1
    "tiktoken>=0.5",             # Already in Phase 1
]
```

---

## 11. Out of Scope (rõ ràng)

- ❌ E2E test toàn diện trên MoodTracker (7 files) → **Phase 4**
- ❌ Performance tuning tối ưu → **Phase 4**
- ❌ Documentation, packaging, distribution → **Phase 4**
- ❌ PyPI publishing → **Phase 4**

---

## 12. Definition of Done

1. Tất cả tasks T3.1 → T3.87 hoàn thành
2. Hybrid search quality: nDCG@5 ≥ 0.7 trên MoodTracker
3. MCP server expose đầy đủ tools/resources/prompts
4. Claude Desktop connect thành công
5. Tool call qua MCP trả về kết quả đúng
6. Code coverage ≥ 80%
7. Pre-commit hooks pass
8. End-to-end test qua MCP client pass

---

## 13. References

- `MASTER_MCP_Markdown_RAG.md` §6 (Retrieval Pipeline)
- `MASTER_MCP_Markdown_RAG.md` §7 (MCP Server Interface)
- `MASTER_MCP_Markdown_RAG.md` §13 (Roadmap Week 3)
- [FastMCP documentation](https://github.com/modelcontextprotocol/python-sdk)
- [MCP Specification](https://modelcontextprotocol.io/)
- [RRF Paper](https://plg.uwaterloo.ca/~gvcormac/cormacksigir09-rrf.pdf)
- [Cross-Encoder models](https://www.sbert.net/docs/pretrained-models/ce-msmarco.html)
- [E5 prefix requirements](https://huggingface.co/intfloat/multilingual-e5-small)
