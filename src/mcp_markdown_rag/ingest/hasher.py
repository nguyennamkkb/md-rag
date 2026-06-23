import datetime
import hashlib
import logging
import sqlite3
from pathlib import Path
from typing import Optional

from mcp_markdown_rag.models import Chunk

logger = logging.getLogger(__name__)


class ContentHasher:
    def __init__(self, db_path: Optional[Path] = None):
        self.db_path = db_path
        path = db_path
        if path is not None:
            path.parent.mkdir(parents=True, exist_ok=True)
            self._init_db()

    def _init_db(self):
        try:
            conn = self._connect()
            try:
                conn.execute("""
                    CREATE TABLE IF NOT EXISTS hash_registry (
                        chunk_id TEXT PRIMARY KEY,
                        content_hash TEXT NOT NULL,
                        file_path TEXT NOT NULL,
                        updated_at TEXT NOT NULL
                    )
                """)
                conn.commit()
            finally:
                conn.close()
        except sqlite3.Error as e:
            logger.error("Failed to init hash DB: %s", e)
            raise

    def _connect(self):
        if self.db_path is None:
            raise ValueError("db_path is not configured — ContentHasher created without persistence")
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        return conn

    @staticmethod
    def compute_hash(file_path: str, heading_chain: list[str], content: str) -> str:
        canonical = f"{file_path}|{' > '.join(heading_chain)}|{content}"
        return f"sha256:{hashlib.sha256(canonical.encode()).hexdigest()[:16]}"

    def diff_chunks(self, chunks: list[Chunk], scope_file: Optional[str] = None) -> tuple[list[Chunk], list[str]]:
        if not self.db_path:
            return chunks, []

        try:
            conn = self._connect()
            try:
                if scope_file:
                    rows = conn.execute(
                        "SELECT chunk_id, content_hash FROM hash_registry WHERE file_path = ?",
                        (scope_file,),
                    ).fetchall()
                else:
                    rows = conn.execute("SELECT chunk_id, content_hash FROM hash_registry").fetchall()
                old_hashes = {r["chunk_id"]: r["content_hash"] for r in rows}
            finally:
                conn.close()
        except sqlite3.Error as e:
            logger.warning("Hash DB read failed, re-indexing all: %s", e)
            old_hashes = {}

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
        now = datetime.datetime.now(datetime.timezone.utc).isoformat()
        try:
            conn = self._connect()
            try:
                for chunk in chunks:
                    conn.execute(
                        "INSERT OR REPLACE INTO hash_registry (chunk_id, content_hash, file_path, updated_at) "
                        "VALUES (?, ?, ?, ?)",
                        (chunk.id, chunk.content_hash, chunk.file_path, now),
                    )
                conn.commit()
            finally:
                conn.close()
        except sqlite3.Error as e:
            logger.error("Failed to update hash registry: %s", e)

    def delete_hashes(self, chunk_ids: list[str]) -> None:
        if not self.db_path or not chunk_ids:
            return
        try:
            conn = self._connect()
            try:
                placeholders = ",".join("?" * len(chunk_ids))
                conn.execute(f"DELETE FROM hash_registry WHERE chunk_id IN ({placeholders})", chunk_ids)
                conn.commit()
            finally:
                conn.close()
        except sqlite3.Error as e:
            logger.error("Failed to delete hashes: %s", e)

    def clear(self) -> None:
        if not self.db_path:
            return
        try:
            conn = self._connect()
            try:
                conn.execute("DELETE FROM hash_registry")
                conn.commit()
            finally:
                conn.close()
        except sqlite3.Error as e:
            logger.error("Failed to clear hash registry: %s", e)
