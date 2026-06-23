import hashlib
import sqlite3
from pathlib import Path
from typing import Optional

from mcp_markdown_rag.models import Chunk


class ContentHasher:
    def __init__(self, db_path: Optional[Path] = None):
        self.db_path = db_path
        path = db_path
        if path is not None:
            path.parent.mkdir(parents=True, exist_ok=True)
            self._init_db()

    def _init_db(self):
        with self._connect() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS hash_registry (
                    chunk_id TEXT PRIMARY KEY,
                    content_hash TEXT NOT NULL,
                    file_path TEXT NOT NULL,
                    updated_at TEXT NOT NULL
                )
            """)
            conn.commit()

    def _connect(self):
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        return conn

    @staticmethod
    def compute_hash(file_path: str, heading_chain: list[str], content: str) -> str:
        canonical = f"{file_path}|{' > '.join(heading_chain)}|{content}"
        return f"sha256:{hashlib.sha256(canonical.encode()).hexdigest()[:16]}"

    def diff_chunks(self, chunks: list[Chunk]) -> tuple[list[Chunk], list[str]]:
        if not self.db_path:
            return chunks, []

        old_hashes: dict[str, str] = {}
        with self._connect() as conn:
            rows = conn.execute("SELECT chunk_id, content_hash FROM hash_registry").fetchall()
            old_hashes = {r["chunk_id"]: r["content_hash"] for r in rows}

        new_chunks: list[Chunk] = []
        removed_ids: list[str] = []
        seen_ids: set[str] = set()

        for chunk in chunks:
            seen_ids.add(chunk.id)
            if chunk.id not in old_hashes or old_hashes[chunk.id] != chunk.content_hash:
                new_chunks.append(chunk)

        for cid in old_hashes:
            if cid not in seen_ids:
                removed_ids.append(cid)

        return new_chunks, removed_ids

    def update_hashes(self, chunks: list[Chunk]) -> None:
        if not self.db_path:
            return
        import datetime

        now = datetime.datetime.now().isoformat()
        with self._connect() as conn:
            for chunk in chunks:
                conn.execute(
                    "INSERT OR REPLACE INTO hash_registry (chunk_id, content_hash, file_path, updated_at) "
                    "VALUES (?, ?, ?, ?)",
                    (chunk.id, chunk.content_hash, chunk.file_path, now),
                )
            conn.commit()

    def delete_hashes(self, chunk_ids: list[str]) -> None:
        if not self.db_path or not chunk_ids:
            return
        with self._connect() as conn:
            placeholders = ",".join("?" * len(chunk_ids))
            conn.execute(f"DELETE FROM hash_registry WHERE chunk_id IN ({placeholders})", chunk_ids)
            conn.commit()

    def clear(self) -> None:
        if not self.db_path:
            return
        with self._connect() as conn:
            conn.execute("DELETE FROM hash_registry")
            conn.commit()
