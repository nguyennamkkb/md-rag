# Phase 2: Storage + Indexing Pipeline

> **Tuần 2** — Storage layer (ChromaDB, SQLite FTS5, Graph), content hashing, embedder, indexer orchestrator, file watcher, CLI index/reindex/stats commands.
>
> Nguồn: `MASTER_MCP_Markdown_RAG.md` §13 (Roadmap Week 2).

---

## 1. Mục tiêu

Xây dựng storage layer hoàn chỉnh và pipeline indexing end-to-end. Cuối tuần có thể re-index MoodTracker workspace trong <5s, search bằng BM25 hoạt động chính xác.

---

## 2. Scope

### Trong scope

- **BaseStore interface** (abstract) với 3 implementations
- **SQLite FTS5 store**: schema, upsert, search, BM25 ranking
- **ChromaDB store**: schema, upsert, vector query, metadata filter
- **Graph store**: schema, add_link, get_neighbors, 1-2 hop traversal
- **Content hasher**: sha256, skip unchanged chunks
- **Embedder**: sentence-transformers với e5 prefix (`passage: `, `query: `)
- **Indexer orchestrator**: file → parse → chunk → hash → embed → store
- **Watcher**: watchdog observer + 2s debouncer + event handling
- **CLI**: `index`, `reindex`, `stats`, `watch`

### Ngoài scope (sang phase sau)

- Hybrid search (Vector + BM25 fusion) → **Phase 3**
- Graph expansion (follow links during search) → **Phase 3**
- Cross-encoder reranker → **Phase 3**
- Query expansion → **Phase 3**
- MCP server → **Phase 3**

---

## 3. Deliverables

| # | Deliverable | Acceptance |
|---|---|---|
| 1 | BaseStore interface (abstract) | 3 implementations kế thừa đúng contract |
| 2 | SQLite FTS5 store | BM25 search với Vietnamese tokenizer |
| 3 | ChromaDB store | Vector search với metadata filter |
| 4 | Graph store (SQLite) | 1-2 hop neighbors, backlinks |
| 5 | Content hasher | sha256, idempotent, skip unchanged |
| 6 | Embedder abstraction | sentence-transformers + e5-small |
| 7 | Indexer orchestrator | Pipeline hoàn chỉnh, error handling |
| 8 | File watcher + debouncer | 2s debounce, batch events |
| 9 | CLI index commands | `index`, `reindex`, `stats`, `watch` |
| 10 | Test trên MoodTracker mini | 7 files → 47+ chunks, index <5s |

---

## 4. Task Breakdown

### 4.1. BaseStore Interface (Day 1)

| ID | Task | File | Estimate |
|---|---|---|---|
| T2.1 | Define `BaseStore` ABC | `src/mcp_markdown_rag/store/base.py` | 1.5h |
| T2.2 | `upsert(chunks: list[Chunk])` method | `src/mcp_markdown_rag/store/base.py` | 30m |
| T2.3 | `delete(chunk_ids: list[str])` method | `src/mcp_markdown_rag/store/base.py` | 30m |
| T2.4 | `query(...)` abstract method | `src/mcp_markdown_rag/store/base.py` | 30m |
| T2.5 | `clear()`, `count()`, `stats()` methods | `src/mcp_markdown_rag/store/base.py` | 1h |
| T2.6 | `StoreError` exception classes | `src/mcp_markdown_rag/store/base.py` | 30m |

### 4.2. SQLite FTS5 Store (Day 1-2)

| ID | Task | File | Estimate |
|---|---|---|---|
| T2.7 | Schema design với FTS5 virtual table | `src/mcp_markdown_rag/store/sqlite_fts.py` | 1.5h |
| T2.8 | `connect()` với workspace-specific path | `src/mcp_markdown_rag/store/sqlite_fts.py` | 1h |
| T2.9 | `upsert()` với batch insert | `src/mcp_markdown_rag/store/sqlite_fts.py` | 2h |
| T2.10 | `delete()` với chunk_ids | `src/mcp_markdown_rag/store/sqlite_fts.py` | 1h |
| T2.11 | `query()` với FTS5 MATCH syntax | `src/mcp_markdown_rag/store/sqlite_fts.py` | 2h |
| T2.12 | Tokenizer: `porter unicode61 remove_diacritics 2` | `src/mcp_markdown_rag/store/sqlite_fts.py` | 1h |
| T2.13 | BM25 ranking (`bm25()` function) | `src/mcp_markdown_rag/store/sqlite_fts.py` | 1.5h |
| T2.14 | Metadata table (chunks_meta) | `src/mcp_markdown_rag/store/sqlite_fts.py` | 1.5h |
| T2.15 | `clear()` cho re-index | `src/mcp_markdown_rag/store/sqlite_fts.py` | 30m |

### 4.3. ChromaDB Vector Store (Day 2-3)

| ID | Task | File | Estimate |
|---|---|---|---|
| T2.16 | ChromaDB PersistentClient setup | `src/mcp_markdown_rag/store/vector_store.py` | 1.5h |
| T2.17 | Collection management (get/create) | `src/mcp_markdown_rag/store/vector_store.py` | 1.5h |
| T2.18 | `upsert()` với embeddings + metadata | `src/mcp_markdown_rag/store/vector_store.py` | 2h |
| T2.19 | `delete()` với chunk_ids | `src/mcp_markdown_rag/store/vector_store.py` | 1h |
| T2.20 | `query()` với cosine distance | `src/mcp_markdown_rag/store/vector_store.py` | 2h |
| T2.21 | Metadata filter support (tags, file_pattern) | `src/mcp_markdown_rag/store/vector_store.py` | 2h |
| T2.22 | Batch upsert (performance) | `src/mcp_markdown_rag/store/vector_store.py` | 1.5h |
| T2.23 | HNSW config (M, ef_construction, ef_search) | `src/mcp_markdown_rag/store/vector_store.py` | 1h |

### 4.4. Graph Store (Day 3-4)

| ID | Task | File | Estimate |
|---|---|---|---|
| T2.24 | Schema: `links` table | `src/mcp_markdown_rag/store/graph_store.py` | 1.5h |
| T2.25 | Schema: `link_stats` table | `src/mcp_markdown_rag/store/graph_store.py` | 1h |
| T2.26 | `add_link(link)` với dedup | `src/mcp_markdown_rag/store/graph_store.py` | 1.5h |
| T2.27 | `add_links_batch(links)` bulk insert | `src/mcp_markdown_rag/store/graph_store.py` | 1h |
| T2.28 | `get_outgoing_links(file)` query | `src/mcp_markdown_rag/store/graph_store.py` | 1.5h |
| T2.29 | `get_incoming_links(file)` query (backlinks) | `src/mcp_markdown_rag/store/graph_store.py` | 1.5h |
| T2.30 | `get_neighbors(file, hops=1)` BFS | `src/mcp_markdown_rag/store/graph_store.py` | 2.5h |
| T2.31 | `delete_file_links(file)` cleanup | `src/mcp_markdown_rag/store/graph_store.py` | 1h |
| T2.32 | Indexes cho performance | `src/mcp_markdown_rag/store/graph_store.py` | 1h |

### 4.5. Content Hasher (Day 4)

| ID | Task | File | Estimate |
|---|---|---|---|
| T2.33 | `compute_hash(content: str) -> str` | `src/mcp_markdown_rag/ingest/hasher.py` | 30m |
| T2.34 | Canonical string với file_path + heading_chain | `src/mcp_markdown_rag/ingest/hasher.py` | 1h |
| T2.35 | Hash registry (track current hashes) | `src/mcp_markdown_rag/ingest/hasher.py` | 1.5h |
| T2.36 | `has_changed(chunk) -> bool` logic | `src/mcp_markdown_rag/ingest/hasher.py` | 1h |
| T2.37 | Persist hash registry to disk (SQLite) | `src/mcp_markdown_rag/ingest/hasher.py` | 1.5h |

### 4.6. Embedder (Day 4-5)

| ID | Task | File | Estimate |
|---|---|---|---|
| T2.38 | `Embedder` Protocol/ABC | `src/mcp_markdown_rag/ingest/embedder.py` | 1h |
| T2.39 | `SentenceTransformersEmbedder` class | `src/mcp_markdown_rag/ingest/embedder.py` | 2h |
| T2.40 | Load model với cache directory | `src/mcp_markdown_rag/ingest/embedder.py` | 1.5h |
| T2.41 | E5 prefix logic (`passage: `, `query: `) | `src/mcp_markdown_rag/ingest/embedder.py` | 1h |
| T2.42 | `embed_documents()` batched | `src/mcp_markdown_rag/ingest/embedder.py` | 1.5h |
| T2.43 | `embed_query()` single | `src/mcp_markdown_rag/ingest/embedder.py` | 1h |
| T2.44 | Device detection (cpu/mps/cuda) | `src/mcp_markdown_rag/ingest/embedder.py` | 1.5h |
| T2.45 | Progress callback cho long batches | `src/mcp_markdown_rag/ingest/embedder.py` | 1h |
| T2.46 | Model download với retry (tenacity) | `src/mcp_markdown_rag/ingest/embedder.py` | 1h |

### 4.7. Indexer Orchestrator (Day 5-6)

| ID | Task | File | Estimate |
|---|---|---|---|
| T2.47 | `Indexer.__init__` inject all stores | `src/mcp_markdown_rag/ingest/indexer.py` | 1h |
| T2.48 | `index_file(path)` orchestration | `src/mcp_markdown_rag/ingest/indexer.py` | 2h |
| T2.49 | Read → parse → chunk → hash diff | `src/mcp_markdown_rag/ingest/indexer.py` | 1.5h |
| T2.50 | Embed new/changed chunks | `src/mcp_markdown_rag/ingest/indexer.py` | 1.5h |
| T2.51 | Upsert to vector + FTS5 + graph | `src/mcp_markdown_rag/ingest/indexer.py` | 2h |
| T2.52 | Delete old chunks từ all stores | `src/mcp_markdown_rag/ingest/indexer.py` | 1.5h |
| T2.53 | `index_all()` walk directory | `src/mcp_markdown_rag/ingest/indexer.py` | 1.5h |
| T2.54 | `remove_file(path)` cleanup all stores | `src/mcp_markdown_rag/ingest/indexer.py` | 1h |
| T2.55 | Error handling + retry (tenacity) | `src/mcp_markdown_rag/ingest/indexer.py` | 1.5h |
| T2.56 | Progress reporting (rich.progress) | `src/mcp_markdown_rag/ingest/indexer.py` | 1.5h |
| T2.57 | Return `IndexStatus` với counts | `src/mcp_markdown_rag/ingest/indexer.py` | 1h |

### 4.8. File Watcher (Day 6-7)

| ID | Task | File | Estimate |
|---|---|---|---|
| T2.58 | `MarkdownFileHandler` class | `src/mcp_markdown_rag/watch/watcher.py` | 1.5h |
| T2.59 | `on_created` event → index_file | `src/mcp_markdown_rag/watch/watcher.py` | 1h |
| T2.60 | `on_modified` event → reindex_file | `src/mcp_markdown_rag/watch/watcher.py` | 1h |
| T2.61 | `on_deleted` event → remove_file | `src/mcp_markdown_rag/watch/watcher.py` | 1h |
| T2.62 | `on_moved` event → rename handling | `src/mcp_markdown_rag/watch/watcher.py` | 1.5h |
| T2.63 | Filter by file patterns (*.md) | `src/mcp_markdown_rag/watch/watcher.py` | 1h |
| T2.64 | `MarkdownWatcher` class (Observer wrapper) | `src/mcp_markdown_rag/watch/watcher.py` | 1.5h |
| T2.65 | `Debouncer` class (2s debounce + batch) | `src/mcp_markdown_rag/watch/debouncer.py` | 2h |
| T2.66 | `start()` / `stop()` lifecycle | `src/mcp_markdown_rag/watch/watcher.py` | 1h |
| T2.67 | Background thread cho async processing | `src/mcp_markdown_rag/watch/watcher.py` | 1.5h |
| T2.68 | Event logging với rich | `src/mcp_markdown_rag/watch/watcher.py` | 1h |

### 4.9. CLI Commands (Day 7)

| ID | Task | File | Estimate |
|---|---|---|---|
| T2.69 | `index [workspace]` command | `cli/index.py` | 1.5h |
| T2.70 | `index --path FILE` specific file | `cli/index.py` | 1h |
| T2.71 | `reindex [workspace]` command (force) | `cli/index.py` | 1h |
| T2.72 | `stats [workspace]` command | `cli/index.py` | 1.5h |
| T2.73 | `watch [workspace]` foreground watcher | `cli/index.py` | 2h |
| T2.74 | Rich progress bars cho indexing | `cli/index.py` | 1h |
| T2.75 | Error reporting với pretty output | `cli/index.py` | 1h |

### 4.10. Tests (Day 7-8)

| ID | Task | File | Estimate |
|---|---|---|---|
| T2.76 | Test BaseStore contract | `tests/test_stores_base.py` | 1h |
| T2.77 | Test SQLite FTS5 store | `tests/test_sqlite_fts.py` | 2.5h |
| T2.78 | Test ChromaDB store | `tests/test_vector_store.py` | 2.5h |
| T2.79 | Test Graph store (1-hop, 2-hop) | `tests/test_graph_store.py` | 2.5h |
| T2.80 | Test hasher (idempotency) | `tests/test_hasher.py` | 1h |
| T2.81 | Test embedder (batch + single) | `tests/test_embedder.py` | 1.5h |
| T2.82 | Test indexer (mock stores) | `tests/test_indexer.py` | 2.5h |
| T2.83 | Test watcher (mock events) | `tests/test_watcher.py` | 2h |
| T2.84 | Test debouncer (timing) | `tests/test_debouncer.py` | 1h |
| T2.85 | Test CLI index commands | `tests/test_cli_index.py` | 1.5h |
| T2.86 | Integration test: index MoodTracker mini | `tests/test_e2e_indexing.py` | 2h |

---

## 5. Files to create

```
src/mcp_markdown_rag/
├── store/
│   ├── __init__.py
│   ├── base.py                   # BaseStore ABC
│   ├── vector_store.py           # ChromaDB
│   ├── sqlite_fts.py             # SQLite FTS5
│   ├── graph_store.py            # Link graph
│   └── content_cache.py          # Optional: cache raw chunks
├── ingest/
│   ├── __init__.py
│   ├── hasher.py                 # NEW
│   ├── embedder.py               # NEW
│   └── indexer.py                # NEW
└── watch/
    ├── __init__.py
    ├── watcher.py                # NEW
    └── debouncer.py              # NEW

cli/
├── __init__.py
└── index.py                      # NEW (index, reindex, stats, watch)

tests/
├── test_stores_base.py
├── test_sqlite_fts.py
├── test_vector_store.py
├── test_graph_store.py
├── test_hasher.py
├── test_embedder.py
├── test_indexer.py
├── test_watcher.py
├── test_debouncer.py
├── test_cli_index.py
└── test_e2e_indexing.py          # NEW
```

---

## 6. Key Code Snippets

### 6.1 BaseStore Interface

```python
# src/mcp_markdown_rag/store/base.py
from abc import ABC, abstractmethod
from typing import Optional
from mcp_markdown_rag.models import Chunk, SearchResult

class BaseStore(ABC):
    @abstractmethod
    def upsert(self, chunks: list[Chunk], embeddings: Optional[list[list[float]]] = None) -> None:
        """Insert or update chunks. Idempotent on chunk_id."""
        ...
    
    @abstractmethod
    def delete(self, chunk_ids: list[str]) -> None:
        """Delete chunks by ID. No-op if not exists."""
        ...
    
    @abstractmethod
    def query(
        self,
        query: str = None,
        query_embedding: list[float] = None,
        top_k: int = 10,
        filter: dict = None
    ) -> list[SearchResult]:
        """Search chunks. Either query (text) or query_embedding (vector)."""
        ...
    
    @abstractmethod
    def clear(self) -> None:
        """Delete all chunks. Used for full re-index."""
        ...
    
    @abstractmethod
    def count(self) -> int:
        """Return total chunk count."""
        ...
```

### 6.2 SQLite FTS5 Store

```python
# src/mcp_markdown_rag/store/sqlite_fts.py
import sqlite3
from pathlib import Path
from mcp_markdown_rag.store.base import BaseStore
from mcp_markdown_rag.models import Chunk, SearchResult

class SQLiteFTSStore(BaseStore):
    def __init__(self, db_path: Path):
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()
    
    def _init_schema(self):
        with self._connect() as conn:
            conn.execute("""
                CREATE VIRTUAL TABLE IF NOT EXISTS chunks_fts USING fts5(
                    chunk_id UNINDEXED,
                    content,
                    heading_chain,
                    file_path UNINDEXED,
                    tags,
                    tokenize='porter unicode61 remove_diacritics 2'
                )
            """)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS chunks_meta (
                    chunk_id TEXT PRIMARY KEY,
                    file_path TEXT,
                    heading_chain TEXT,
                    content_hash TEXT,
                    workspace TEXT,
                    frontmatter_json TEXT,
                    created_at TIMESTAMP,
                    updated_at TIMESTAMP
                )
            """)
            conn.execute("CREATE INDEX IF NOT EXISTS idx_chunks_file ON chunks_meta(file_path)")
            conn.commit()
    
    def _connect(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def upsert(self, chunks: list[Chunk], embeddings=None) -> None:
        with self._connect() as conn:
            for chunk in chunks:
                conn.execute("""
                    INSERT OR REPLACE INTO chunks_fts 
                    (chunk_id, content, heading_chain, file_path, tags)
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    chunk.id,
                    chunk.content,
                    " > ".join(chunk.heading_chain),
                    chunk.file_path,
                    ",".join(chunk.frontmatter.tags)
                ))
                conn.execute("""
                    INSERT OR REPLACE INTO chunks_meta
                    (chunk_id, file_path, heading_chain, content_hash, workspace, frontmatter_json, created_at, updated_at)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    chunk.id,
                    chunk.file_path,
                    json.dumps(chunk.heading_chain),
                    chunk.content_hash,
                    chunk.workspace,
                    chunk.frontmatter.model_dump_json(),
                    chunk.created_at,
                    chunk.updated_at
                ))
            conn.commit()
    
    def delete(self, chunk_ids: list[str]) -> None:
        if not chunk_ids:
            return
        with self._connect() as conn:
            placeholders = ",".join("?" * len(chunk_ids))
            conn.execute(f"DELETE FROM chunks_fts WHERE chunk_id IN ({placeholders})", chunk_ids)
            conn.execute(f"DELETE FROM chunks_meta WHERE chunk_id IN ({placeholders})", chunk_ids)
            conn.commit()
    
    def query(
        self,
        query: str = None,
        query_embedding=None,
        top_k: int = 10,
        filter: dict = None
    ) -> list[SearchResult]:
        if not query:
            raise ValueError("SQLiteFTSStore requires text query")
        
        # Build FTS5 query - escape special chars
        fts_query = self._build_fts_query(query)
        
        # Add metadata filter
        where_clauses = ["chunks_fts MATCH ?"]
        params = [fts_query]
        
        if filter:
            if "tags" in filter and filter["tags"]:
                tag_conds = []
                for tag in filter["tags"]:
                    tag_conds.append("tags LIKE ?")
                    params.append(f"%{tag}%")
                where_clauses.append("(" + " OR ".join(tag_conds) + ")")
        
        where_sql = " AND ".join(where_clauses)
        
        sql = f"""
            SELECT chunk_id, bm25(chunks_fts) AS score, file_path, heading_chain
            FROM chunks_fts
            WHERE {where_sql}
            ORDER BY score
            LIMIT ?
        """
        params.append(top_k)
        
        with self._connect() as conn:
            rows = conn.execute(sql, params).fetchall()
        
        return [
            SearchResult(
                chunk_id=row["chunk_id"],
                score=-row["score"],  # BM25 returns negative, negate for consistency
                file_path=row["file_path"],
                heading_chain=json.loads(row["heading_chain"]) if row["heading_chain"] else []
            )
            for row in rows
        ]
    
    def _build_fts_query(self, query: str) -> str:
        """Convert user query to FTS5 syntax. Support AND, OR, phrase."""
        # Simple: wrap each word with implicit AND
        words = query.split()
        # Add prefix match for partial words
        return " ".join(f'"{w}"*' for w in words if w)
    
    def clear(self) -> None:
        with self._connect() as conn:
            conn.execute("DELETE FROM chunks_fts")
            conn.execute("DELETE FROM chunks_meta")
            conn.commit()
    
    def count(self) -> int:
        with self._connect() as conn:
            return conn.execute("SELECT COUNT(*) FROM chunks_fts").fetchone()[0]
```

### 6.3 ChromaDB Vector Store

```python
# src/mcp_markdown_rag/store/vector_store.py
import chromadb
from chromadb.config import Settings
from pathlib import Path
from mcp_markdown_rag.store.base import BaseStore
from mcp_markdown_rag.models import Chunk, SearchResult

class ChromaVectorStore(BaseStore):
    def __init__(self, persist_dir: Path, collection_name: str = "chunks"):
        self.persist_dir = persist_dir
        self.persist_dir.mkdir(parents=True, exist_ok=True)
        self.client = chromadb.PersistentClient(
            path=str(persist_dir),
            settings=Settings(anonymized_telemetry=False)
        )
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"}
        )
    
    def upsert(self, chunks: list[Chunk], embeddings: list[list[float]] = None) -> None:
        if not chunks:
            return
        if not embeddings:
            raise ValueError("ChromaVectorStore requires embeddings")
        
        ids = [c.id for c in chunks]
        documents = [c.content for c in chunks]
        metadatas = [
            {
                "file_path": c.file_path,
                "file_name": c.file_name,
                "heading_chain": " > ".join(c.heading_chain),
                "heading_level": c.heading_level,
                "workspace": c.workspace,
                "content_type": c.content_type.value,
                "tags": ",".join(c.frontmatter.tags),
                "chunk_index": c.chunk_index,
                "total_chunks": c.total_chunks,
                "content_hash": c.content_hash,
                "char_count": c.char_count,
                "token_count": c.token_count,
            }
            for c in chunks
        ]
        
        # ChromaDB batch limit
        batch_size = 5000
        for i in range(0, len(chunks), batch_size):
            self.collection.upsert(
                ids=ids[i:i+batch_size],
                embeddings=embeddings[i:i+batch_size],
                documents=documents[i:i+batch_size],
                metadatas=metadatas[i:i+batch_size]
            )
    
    def delete(self, chunk_ids: list[str]) -> None:
        if not chunk_ids:
            return
        self.collection.delete(ids=chunk_ids)
    
    def query(
        self,
        query: str = None,
        query_embedding: list[float] = None,
        top_k: int = 10,
        filter: dict = None
    ) -> list[SearchResult]:
        if query_embedding is None:
            raise ValueError("ChromaVectorStore requires query_embedding")
        
        where = None
        if filter:
            where = self._build_where_clause(filter)
        
        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            where=where
        )
        
        search_results = []
        if results and results["ids"]:
            for i, chunk_id in enumerate(results["ids"][0]):
                metadata = results["metadatas"][0][i]
                distance = results["distances"][0][i]
                search_results.append(SearchResult(
                    chunk_id=chunk_id,
                    score=1.0 - distance,  # Convert distance to similarity
                    file_path=metadata.get("file_path", ""),
                    heading_chain=metadata.get("heading_chain", "").split(" > "),
                    content=results["documents"][0][i] if "documents" in results else None
                ))
        return search_results
    
    def _build_where_clause(self, filter: dict) -> dict:
        """Build ChromaDB where clause from filter dict."""
        conditions = []
        if "file_path" in filter:
            conditions.append({"file_path": filter["file_path"]})
        if "tags" in filter and filter["tags"]:
            # OR across tags
            tag_conds = [{"tags": {"$contains": tag}} for tag in filter["tags"]]
            if len(tag_conds) == 1:
                conditions.append(tag_conds[0])
            else:
                conditions.append({"$or": tag_conds})
        if "workspace" in filter:
            conditions.append({"workspace": filter["workspace"]})
        
        if not conditions:
            return None
        if len(conditions) == 1:
            return conditions[0]
        return {"$and": conditions}
    
    def clear(self) -> None:
        # Delete and recreate collection
        self.client.delete_collection(self.collection.name)
        self.collection = self.client.get_or_create_collection(
            name=self.collection.name,
            metadata={"hnsw:space": "cosine"}
        )
    
    def count(self) -> int:
        return self.collection.count()
```

### 6.4 Graph Store

```python
# src/mcp_markdown_rag/store/graph_store.py
import sqlite3
from pathlib import Path
from collections import defaultdict, deque
from mcp_markdown_rag.models import ExtractedLink

class GraphStore:
    def __init__(self, db_path: Path):
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()
    
    def _init_schema(self):
        with self._connect() as conn:
            conn.executescript("""
                CREATE TABLE IF NOT EXISTS links (
                    id INTEGER PRIMARY KEY,
                    source_file TEXT NOT NULL,
                    source_chunk_id TEXT,
                    target_file TEXT NOT NULL,
                    target_chunk_id TEXT,
                    link_type TEXT,
                    anchor TEXT,
                    display_text TEXT,
                    context TEXT,
                    workspace TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    UNIQUE(source_file, target_file, anchor, workspace)
                );
                CREATE INDEX IF NOT EXISTS idx_links_source ON links(source_file, workspace);
                CREATE INDEX IF NOT EXISTS idx_links_target ON links(target_file, workspace);
                CREATE INDEX IF NOT EXISTS idx_links_source_chunk ON links(source_chunk_id);
                
                CREATE TABLE IF NOT EXISTS link_stats (
                    source_file TEXT,
                    target_file TEXT,
                    workspace TEXT,
                    count INTEGER,
                    PRIMARY KEY (source_file, target_file, workspace)
                );
            """)
            conn.commit()
    
    def _connect(self):
        return sqlite3.connect(self.db_path)
    
    def add_links_batch(self, links: list[ExtractedLink], workspace: str) -> None:
        with self._connect() as conn:
            for link in links:
                conn.execute("""
                    INSERT OR IGNORE INTO links 
                    (source_file, source_chunk_id, target_file, target_chunk_id, link_type, anchor, display_text, context, workspace)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    link.source_file,
                    link.source_chunk_id,
                    link.target_file,
                    link.target_chunk_id,
                    link.link_type.value,
                    link.anchor,
                    link.display_text,
                    link.context,
                    workspace
                ))
            # Update stats
            conn.execute("""
                INSERT INTO link_stats (source_file, target_file, workspace, count)
                SELECT source_file, target_file, workspace, COUNT(*)
                FROM links WHERE workspace = ?
                GROUP BY source_file, target_file, workspace
                ON CONFLICT(source_file, target_file, workspace) 
                DO UPDATE SET count = excluded.count
            """, (workspace,))
            conn.commit()
    
    def get_outgoing_links(self, file: str, workspace: str) -> list[ExtractedLink]:
        with self._connect() as conn:
            conn.row_factory = sqlite3.Row
            rows = conn.execute("""
                SELECT * FROM links 
                WHERE source_file = ? AND workspace = ?
                GROUP BY target_file
            """, (file, workspace)).fetchall()
        return [self._row_to_link(row) for row in rows]
    
    def get_incoming_links(self, file: str, workspace: str) -> list[ExtractedLink]:
        with self._connect() as conn:
            conn.row_factory = sqlite3.Row
            rows = conn.execute("""
                SELECT * FROM links 
                WHERE target_file = ? AND workspace = ?
                GROUP BY source_file
            """, (file, workspace)).fetchall()
        return [self._row_to_link(row) for row in rows]
    
    def get_neighbors(self, file: str, workspace: str, hops: int = 1) -> dict[int, set[str]]:
        """BFS up to N hops. Returns {hop_level: set of files}."""
        visited = {file}
        frontier = {file}
        result = defaultdict(set)
        
        for hop in range(1, hops + 1):
            next_frontier = set()
            with self._connect() as conn:
                for f in frontier:
                    rows = conn.execute("""
                        SELECT DISTINCT target_file FROM links
                        WHERE source_file = ? AND workspace = ?
                        UNION
                        SELECT DISTINCT source_file FROM links
                        WHERE target_file = ? AND workspace = ?
                    """, (f, workspace, f, workspace)).fetchall()
                    for row in rows:
                        target = row[0]
                        if target not in visited:
                            next_frontier.add(target)
                            visited.add(target)
            result[hop] = next_frontier
            frontier = next_frontier
            if not frontier:
                break
        
        return dict(result)
    
    def delete_file_links(self, file: str, workspace: str) -> None:
        with self._connect() as conn:
            conn.execute("DELETE FROM links WHERE source_file = ? AND workspace = ?", (file, workspace))
            conn.execute("DELETE FROM links WHERE target_file = ? AND workspace = ?", (file, workspace))
            conn.commit()
    
    def count(self) -> int:
        with self._connect() as conn:
            return conn.execute("SELECT COUNT(*) FROM links").fetchone()[0]
    
    def _row_to_link(self, row) -> ExtractedLink:
        return ExtractedLink(
            source_file=row["source_file"],
            source_chunk_id=row["source_chunk_id"],
            target_file=row["target_file"],
            link_type=LinkType(row["link_type"]),
            anchor=row["anchor"],
            display_text=row["display_text"],
            context=row["context"]
        )
```

### 6.5 Embedder

```python
# src/mcp_markdown_rag/ingest/embedder.py
from sentence_transformers import SentenceTransformer
from tenacity import retry, stop_after_attempt, wait_exponential
from pathlib import Path
from typing import Callable, Optional
import torch

class Embedder:
    """Sentence-transformers embedder với E5 prefix support."""
    
    def __init__(
        self,
        model_name: str = "intfloat/multilingual-e5-small",
        device: str = "auto",
        cache_dir: Optional[Path] = None,
        batch_size: int = 32
    ):
        self.model_name = model_name
        self.device = self._resolve_device(device)
        self.cache_dir = cache_dir
        self.batch_size = batch_size
        self._model = None
        self.is_e5 = "e5" in model_name.lower()
    
    def _resolve_device(self, device: str) -> str:
        if device != "auto":
            return device
        if torch.backends.mps.is_available():
            return "mps"
        if torch.cuda.is_available():
            return "cuda"
        return "cpu"
    
    @property
    def model(self) -> SentenceTransformer:
        if self._model is None:
            self._model = self._load_model()
        return self._model
    
    @retry(stop=stop_after_attempt(3), wait=wait_exponential(min=1, max=10))
    def _load_model(self) -> SentenceTransformer:
        return SentenceTransformer(
            self.model_name,
            device=self.device,
            cache_folder=str(self.cache_dir) if self.cache_dir else None
        )
    
    def _add_prefix(self, text: str, is_query: bool) -> str:
        if not self.is_e5:
            return text
        prefix = "query: " if is_query else "passage: "
        return prefix + text
    
    def embed_documents(
        self,
        texts: list[str],
        progress_callback: Optional[Callable[[int, int], None]] = None
    ) -> list[list[float]]:
        prefixed = [self._add_prefix(t, is_query=False) for t in texts]
        embeddings = self.model.encode(
            prefixed,
            batch_size=self.batch_size,
            show_progress_bar=False,
            convert_to_numpy=True,
            normalize_embeddings=True
        )
        if progress_callback:
            progress_callback(len(texts), len(texts))
        return embeddings.tolist()
    
    def embed_query(self, text: str) -> list[float]:
        prefixed = self._add_prefix(text, is_query=True)
        embedding = self.model.encode(
            prefixed,
            convert_to_numpy=True,
            normalize_embeddings=True
        )
        return embedding.tolist()
    
    @property
    def dimension(self) -> int:
        return self.model.get_sentence_embedding_dimension()
```

### 6.6 Indexer

```python
# src/mcp_markdown_rag/ingest/indexer.py
from pathlib import Path
from datetime import datetime
from mcp_markdown_rag.models import Chunk, IndexStatus
from mcp_markdown_rag.ingest.parser import MarkdownParser
from mcp_markdown_rag.ingest.chunker import MarkdownChunker
from mcp_markdown_rag.ingest.links import LinkExtractor
from mcp_markdown_rag.ingest.hasher import ContentHasher
from mcp_markdown_rag.ingest.embedder import Embedder
from mcp_markdown_rag.store.vector_store import ChromaVectorStore
from mcp_markdown_rag.store.sqlite_fts import SQLiteFTSStore
from mcp_markdown_rag.store.graph_store import GraphStore

class Indexer:
    def __init__(
        self,
        workspace_name: str,
        workspace_path: Path,
        vector_store: ChromaVectorStore,
        fts_store: SQLiteFTSStore,
        graph_store: GraphStore,
        embedder: Embedder
    ):
        self.workspace_name = workspace_name
        self.workspace_path = workspace_path
        self.vector_store = vector_store
        self.fts_store = fts_store
        self.graph_store = graph_store
        self.embedder = embedder
        self.parser = MarkdownParser()
        self.chunker = MarkdownChunker()
        self.link_extractor = LinkExtractor()
        self.hasher = ContentHasher(workspace_path / "index" / "hashes.db")
    
    def index_file(self, file_path: Path) -> IndexStatus:
        """Index a single markdown file."""
        try:
            content = file_path.read_text(encoding="utf-8")
            
            # 1. Parse
            document = self.parser.parse(content, str(file_path))
            
            # 2. Chunk
            chunks = self.chunker.chunk(document)
            
            # 3. Hash diff - only process changed chunks
            new_chunks, removed_ids = self.hasher.diff_chunks(chunks)
            
            # 4. Extract links
            links = self.link_extractor.extract(
                content, str(file_path), self.workspace_path
            )
            for chunk in chunks:
                chunk.workspace = self.workspace_name
            
            # 5. Embed new/changed chunks
            if new_chunks:
                texts = [c.content for c in new_chunks]
                embeddings = self.embedder.embed_documents(texts)
            else:
                embeddings = []
            
            # 6. Delete old chunks
            if removed_ids:
                self.vector_store.delete(removed_ids)
                self.fts_store.delete(removed_ids)
            
            # 7. Upsert new chunks to all stores
            self.vector_store.upsert(new_chunks, embeddings)
            self.fts_store.upsert(new_chunks)
            
            # 8. Update graph
            self.graph_store.delete_file_links(str(file_path), self.workspace_name)
            self.graph_store.add_links_batch(links, self.workspace_name)
            
            # 9. Update hash registry
            self.hasher.update_hashes(chunks)
            
            return IndexStatus(
                file=str(file_path),
                chunks_added=len(new_chunks),
                chunks_removed=len(removed_ids),
                links_added=len(links),
                success=True
            )
        except Exception as e:
            return IndexStatus(
                file=str(file_path),
                chunks_added=0,
                chunks_removed=0,
                links_added=0,
                success=False,
                error=str(e)
            )
    
    def index_all(self) -> list[IndexStatus]:
        """Index all .md files in workspace."""
        statuses = []
        md_files = list(self.workspace_path.rglob("*.md"))
        for md_file in md_files:
            statuses.append(self.index_file(md_file))
        return statuses
    
    def remove_file(self, file_path: str) -> None:
        """Remove file from all stores."""
        # Find all chunk_ids for this file
        # (Implementation depends on store APIs)
        ...
```

### 6.7 Watcher

```python
# src/mcp_markdown_rag/watch/watcher.py
import time
import threading
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from pathlib import Path
from mcp_markdown_rag.watch.debouncer import Debouncer
from mcp_markdown_rag.ingest.indexer import Indexer

class MarkdownFileHandler(FileSystemEventHandler):
    def __init__(self, indexer: Indexer, debouncer: Debouncer):
        self.indexer = indexer
        self.debouncer = debouncer
    
    def on_created(self, event):
        if event.is_directory:
            return
        if not event.src_path.endswith(".md"):
            return
        self.debouncer.add_task(Path(event.src_path), "index")
    
    def on_modified(self, event):
        if event.is_directory:
            return
        if not event.src_path.endswith(".md"):
            return
        self.debouncer.add_task(Path(event.src_path), "reindex")
    
    def on_deleted(self, event):
        if event.is_directory:
            return
        if not event.src_path.endswith(".md"):
            return
        self.debouncer.add_task(Path(event.src_path), "remove")
    
    def on_moved(self, event):
        if event.is_directory:
            return
        if event.src_path.endswith(".md"):
            self.debouncer.add_task(Path(event.src_path), "remove")
        if event.dest_path.endswith(".md"):
            self.debouncer.add_task(Path(event.dest_path), "index")


class MarkdownWatcher:
    def __init__(self, watch_dir: Path, indexer: Indexer, debounce_seconds: float = 2.0):
        self.watch_dir = watch_dir
        self.indexer = indexer
        self.debouncer = Debouncer(
            callback=self._process_task,
            delay=debounce_seconds
        )
        self.observer = Observer()
        self.handler = MarkdownFileHandler(indexer, self.debouncer)
    
    def start(self):
        self.observer.schedule(self.handler, str(self.watch_dir), recursive=True)
        self.observer.start()
        self.debouncer.start()
    
    def stop(self):
        self.observer.stop()
        self.observer.join()
        self.debouncer.stop()
    
    def _process_task(self, file_path: Path, action: str):
        if action == "index" or action == "reindex":
            status = self.indexer.index_file(file_path)
            if status.success:
                print(f"✓ Indexed {file_path} ({status.chunks_added} chunks)")
            else:
                print(f"✗ Failed {file_path}: {status.error}")
        elif action == "remove":
            self.indexer.remove_file(str(file_path))
            print(f"✓ Removed {file_path}")
```

```python
# src/mcp_markdown_rag/watch/debouncer.py
import threading
import time
from collections import defaultdict
from pathlib import Path
from typing import Callable

class Debouncer:
    def __init__(self, callback: Callable, delay: float = 2.0):
        self.callback = callback
        self.delay = delay
        self._pending: dict[Path, tuple[str, float]] = {}
        self._lock = threading.Lock()
        self._stop = threading.Event()
        self._thread = None
    
    def add_task(self, file_path: Path, action: str):
        with self._lock:
            self._pending[file_path] = (action, time.time())
    
    def start(self):
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()
    
    def stop(self):
        self._stop.set()
        if self._thread:
            self._thread.join(timeout=5)
    
    def _run(self):
        while not self._stop.is_set():
            time.sleep(0.5)
            self._process_pending()
    
    def _process_pending(self):
        now = time.time()
        to_process = []
        with self._lock:
            for file_path, (action, ts) in list(self._pending.items()):
                if now - ts >= self.delay:
                    to_process.append((file_path, action))
                    del self._pending[file_path]
        for file_path, action in to_process:
            try:
                self.callback(file_path, action)
            except Exception as e:
                print(f"Error processing {file_path}: {e}")
```

---

## 7. Test Plan

### 7.1 Unit Tests

| Test | File | Description |
|---|---|---|
| `test_base_store_contract` | `test_stores_base.py` | Abstract class |
| `test_fts5_upsert_and_query` | `test_sqlite_fts.py` | Basic FTS |
| `test_fts5_bm25_ranking` | `test_sqlite_fts.py` | Score ordering |
| `test_fts5_tag_filter` | `test_sqlite_fts.py` | Metadata filter |
| `test_fts5_vietnamese_diacritics` | `test_sqlite_fts.py` | remove_diacritics 2 |
| `test_chroma_upsert_and_query` | `test_vector_store.py` | Vector similarity |
| `test_chroma_metadata_filter` | `test_vector_store.py` | Where clauses |
| `test_chroma_batch_upsert` | `test_vector_store.py` | Large batches |
| `test_graph_add_and_get_outgoing` | `test_graph_store.py` | Basic |
| `test_graph_1_hop_neighbors` | `test_graph_store.py` | 1 hop |
| `test_graph_2_hop_neighbors` | `test_graph_store.py` | 2 hops |
| `test_graph_backlinks` | `test_graph_store.py` | Incoming links |
| `test_graph_delete_file_links` | `test_graph_store.py` | Cleanup |
| `test_hasher_idempotent` | `test_hasher.py` | Same content → same hash |
| `test_hasher_diff_chunks` | `test_hasher.py` | Only new chunks |
| `test_embedder_e5_prefix` | `test_embedder.py` | `passage:` and `query:` |
| `test_embedder_batch` | `test_embedder.py` | Batch size |
| `test_embedder_device_detection` | `test_embedder.py` | auto → mps |
| `test_indexer_index_file` | `test_indexer.py` | Full flow |
| `test_indexer_skip_unchanged` | `test_indexer.py` | Hash diff works |
| `test_watcher_created_event` | `test_watcher.py` | on_created |
| `test_watcher_modified_event` | `test_watcher.py` | on_modified |
| `test_watcher_deleted_event` | `test_watcher.py` | on_deleted |
| `test_debouncer_delays_task` | `test_debouncer.py` | 2s wait |
| `test_debouncer_batches_events` | `test_debouncer.py` | Multiple events |

### 7.2 Integration Test

```python
# tests/test_e2e_indexing.py
import time
from pathlib import Path
import tempfile

def test_index_mood_tracker_workspace():
    """End-to-end: index MoodTracker/ mini và search BM25."""
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        
        # Setup
        workspace = tmp / "mood"
        workspace.mkdir()
        (workspace / "PRD.md").write_text("""
# PRD
## Features
Tính năng MVP bao gồm mood tracking và check-in hàng ngày.
""")
        (workspace / "Functional_Requirements.md").write_text("""
# FR
## FR-001: Mood Selection
User chọn 1 trong 5 emoji cảm xúc.
""")
        
        # Init stores
        index_dir = workspace / "index"
        vector_store = ChromaVectorStore(index_dir / "chroma")
        fts_store = SQLiteFTSStore(index_dir / "fts5.db")
        graph_store = GraphStore(index_dir / "graph.db")
        embedder = Embedder(cache_dir=tmp / "models")
        
        # Init indexer
        indexer = Indexer("mood", workspace, vector_store, fts_store, graph_store, embedder)
        
        # Index
        start = time.time()
        statuses = indexer.index_all()
        elapsed = time.time() - start
        
        # Assertions
        assert all(s.success for s in statuses)
        assert vector_store.count() == 2
        assert fts_store.count() == 2
        assert elapsed < 5.0
        
        # Search BM25
        results = fts_store.query("mood emoji", top_k=5)
        assert len(results) > 0
        assert any("FR-001" in r.heading_chain[-1] for r in results)
```

---

## 8. Acceptance Criteria

Phase 2 hoàn thành khi:

- [ ] `mcp-markdown-rag index mood-tracker` chạy thành công trong <5s cho 7 files
- [ ] `mcp-markdown-rag stats mood-tracker` hiển thị đúng counts
- [ ] `mcp-markdown-rag watch mood-tracker` start watcher, modify file → tự re-index
- [ ] `mcp-markdown-rag reindex mood-tracker` force re-index
- [ ] BM25 search trả về kết quả chính xác (test 5 queries)
- [ ] ChromaDB vector search hoạt động với embedding
- [ ] Graph store có đầy đủ links từ MoodTracker (≥20 edges)
- [ ] Content hashing skip unchanged chunks (test modify 1 line → 1 chunk changed)
- [ ] Tất cả tests pass, coverage ≥ 80%
- [ ] Pre-commit hooks pass

---

## 9. Risks & Mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| ChromaDB load chậm | Bad UX | Lazy load, cache, progress reporting |
| Embedder download fail lần đầu | Setup broken | Retry logic, clear error msg, mirror support |
| Large workspace (>1000 files) index chậm | Bad UX | Batch processing, parallel embedding, progress bar |
| Watchdog miss events trên network drives | Stale index | Periodic full re-scan fallback |
| SQLite concurrent access | Lock errors | WAL mode, single-writer pattern |
| Vietnamese tokenization kém trong FTS5 | Bad BM25 | `remove_diacritics 2`, fallback to vector search |
| ChromaDB HNSW config sai | Slow search | Test với default first, tune nếu cần |

---

## 10. Dependencies

**Bổ sung vào pyproject.toml:**

```toml
dependencies = [
    "chromadb>=0.5.0",
    "sentence-transformers>=3.0.0",
    "watchdog>=4.0.0",
    # ... previous deps from Phase 1
]
```

**Optional (Apple Silicon):**

```toml
[project.optional-dependencies]
apple-silicon = [
    "accelerate>=0.27",
]
```

---

## 11. Out of Scope (rõ ràng)

- ❌ Hybrid search fusion → **Phase 3**
- ❌ Reranker → **Phase 3**
- ❌ MCP server → **Phase 3**
- ❌ Query expansion → **Phase 3**
- ❌ E2E test toàn diện trên MoodTracker → **Phase 4**

---

## 12. Definition of Done

1. Tất cả tasks T2.1 → T2.86 hoàn thành
2. Index MoodTracker workspace (7 files) trong <5s
3. BM25 search trả về kết quả chính xác
4. Vector search với metadata filter hoạt động
5. Graph store lưu được ≥20 links từ MoodTracker
6. File watcher detect và re-index trong <3s
7. Content hashing skip unchanged chunks
8. Code coverage ≥ 80%
9. Pre-commit hooks pass
10. Tất cả CLI commands hoạt động đúng

---

## 13. References

- `MASTER_MCP_Markdown_RAG.md` §5 (Storage Layer)
- `MASTER_MCP_Markdown_RAG.md` §6 (Retrieval Pipeline — stores only)
- `MASTER_MCP_Markdown_RAG.md` §13 (Roadmap Week 2)
- [ChromaDB docs](https://docs.trychroma.com/)
- [SQLite FTS5 docs](https://www.sqlite.org/fts5.html)
- [sentence-transformers](https://www.sbert.net/)
- [watchdog docs](https://pythonhosted.org/watchdog/)
- [E5 paper](https://arxiv.org/abs/2212.03533)
