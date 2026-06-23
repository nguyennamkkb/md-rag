import json
import re
import sqlite3
from pathlib import Path
from typing import Optional

from mcp_markdown_rag.models import Chunk, SearchResult
from mcp_markdown_rag.store.base import BaseStore


class SQLiteFTSStore(BaseStore):
    def __init__(self, db_path: Path):
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _init_schema(self):
        conn = sqlite3.connect(str(self.db_path))
        try:
            conn.execute("PRAGMA journal_mode=WAL")
            conn.execute("PRAGMA synchronous=OFF")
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
                    char_count INTEGER DEFAULT 0,
                    token_count INTEGER DEFAULT 0,
                    created_at TEXT,
                    updated_at TEXT
                )
            """)
            conn.execute("CREATE INDEX IF NOT EXISTS idx_chunk_meta_file ON chunks_meta(file_path)")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_chunk_meta_ws ON chunks_meta(workspace)")
            conn.commit()
        finally:
            conn.close()

    def _connect(self):
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        return conn

    def _query(self, sql: str, params=None, fetch_one=False):
        conn = self._connect()
        try:
            cur = conn.execute(sql, params or [])
            return cur.fetchone() if fetch_one else cur.fetchall()
        finally:
            conn.close()

    def _execute(self, sql: str, params=None, executemany: bool = False, many_params: Optional[list] = None):
        conn = self._connect()
        try:
            if executemany and many_params:
                conn.executemany(sql, many_params)
            else:
                conn.execute(sql, params or [])
            conn.commit()
        finally:
            conn.close()

    def upsert(self, chunks: list[Chunk], embeddings: Optional[list[list[float]]] = None) -> None:
        if not chunks:
            return
        ids = [c.id for c in chunks]
        conn = self._connect()
        try:
            placeholders = ",".join("?" * len(ids))
            conn.execute(f"DELETE FROM chunks_fts WHERE chunk_id IN ({placeholders})", ids)
            conn.execute(f"DELETE FROM chunks_meta WHERE chunk_id IN ({placeholders})", ids)

            for chunk in chunks:
                tags_str = ",".join(chunk.frontmatter.tags)
                conn.execute(
                    "INSERT INTO chunks_fts (chunk_id, content, heading_chain, file_path, tags) VALUES (?, ?, ?, ?, ?)",
                    (chunk.id, chunk.content, " > ".join(chunk.heading_chain), chunk.file_path, tags_str),
                )
                conn.execute(
                    "INSERT INTO chunks_meta "
                    "(chunk_id, file_path, heading_chain, content_hash, workspace, frontmatter_json, "
                    "char_count, token_count, created_at, updated_at) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (
                        chunk.id,
                        chunk.file_path,
                        json.dumps(chunk.heading_chain),
                        chunk.content_hash,
                        chunk.workspace,
                        chunk.frontmatter.model_dump_json(),
                        chunk.char_count,
                        chunk.token_count,
                        chunk.created_at.isoformat(),
                        chunk.updated_at.isoformat(),
                    ),
                )
            conn.commit()
        finally:
            conn.close()

    def delete(self, chunk_ids: list[str]) -> None:
        if not chunk_ids:
            return
        placeholders = ",".join("?" * len(chunk_ids))
        conn = self._connect()
        try:
            conn.execute(f"DELETE FROM chunks_fts WHERE chunk_id IN ({placeholders})", chunk_ids)
            conn.execute(f"DELETE FROM chunks_meta WHERE chunk_id IN ({placeholders})", chunk_ids)
            conn.commit()
        finally:
            conn.close()

    def query(
        self,
        query: str = "",
        query_embedding: Optional[list[float]] = None,
        top_k: int = 10,
        metadata_filter: Optional[dict] = None,
    ) -> list[SearchResult]:
        fts_query = self._build_fts_query(query)
        if not fts_query:
            return []

        params: list = [fts_query]
        meta_params: list = []
        meta_conditions: list[str] = []

        if metadata_filter:
            if "file_path" in metadata_filter and metadata_filter["file_path"]:
                meta_conditions.append("file_path = ?")
                meta_params.append(metadata_filter["file_path"])

        if meta_conditions:
            meta_sql = f"SELECT chunk_id FROM chunks_meta WHERE {' AND '.join(meta_conditions)}"
            meta_ids = [r[0] for r in self._query(meta_sql, meta_params)]
            if not meta_ids:
                return []
            placeholders = ",".join("?" * len(meta_ids))
            params.extend(meta_ids)
            fts_sql = (
                "SELECT chunk_id, bm25(chunks_fts) AS score, file_path FROM chunks_fts "
                f"WHERE chunks_fts MATCH ? AND chunk_id IN ({placeholders}) ORDER BY score LIMIT ?"
            )
        else:
            fts_sql = (
                "SELECT chunk_id, bm25(chunks_fts) AS score, file_path FROM chunks_fts "
                "WHERE chunks_fts MATCH ? ORDER BY score LIMIT ?"
            )

        params.append(top_k)

        rows = self._query(fts_sql, params)
        if not rows:
            return []

        chunk_ids = [r["chunk_id"] for r in rows]
        meta_placeholders = ",".join("?" * len(chunk_ids))
        meta_rows = self._query(
            f"SELECT chunk_id, file_path, heading_chain FROM chunks_meta WHERE chunk_id IN ({meta_placeholders})",
            chunk_ids,
        )
        meta_map = {r["chunk_id"]: r for r in meta_rows}

        result = []
        for r in rows:
            meta = meta_map.get(r["chunk_id"])
            heading_chain = json.loads(meta["heading_chain"]) if meta and meta["heading_chain"] else []
            result.append(
                SearchResult(
                    chunk_id=r["chunk_id"],
                    score=-r["score"],
                    file_path=r["file_path"],
                    heading_chain=heading_chain,
                )
            )
        return result

    FTS5_SPECIAL = re.compile(r'["()*\-]')

    def _build_fts_query(self, query: str) -> str:
        if not query.strip():
            return ""
        safe = self.FTS5_SPECIAL.sub(" ", query)
        words = [w for w in safe.split() if w]
        if not words:
            return ""
        return " AND ".join(f'"{w}"*' for w in words)

    def clear(self) -> None:
        self._execute("DELETE FROM chunks_fts")
        self._execute("DELETE FROM chunks_meta")

    def count(self) -> int:
        row = self._query("SELECT COUNT(*) FROM chunks_fts", fetch_one=True)
        return row[0] if row else 0

    def stats(self) -> dict:
        total = self._query("SELECT COUNT(*) FROM chunks_fts", fetch_one=True)
        files = self._query("SELECT COUNT(DISTINCT file_path) FROM chunks_meta", fetch_one=True)
        return {"chunks": total[0] if total else 0, "files": files[0] if files else 0, "type": "fts5"}
