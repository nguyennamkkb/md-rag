import sqlite3
from pathlib import Path
from typing import Optional

from mcp_markdown_rag.models import ExtractedLink, LinkType


class GraphStore:
    def __init__(self, db_path: Path):
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    def _init_schema(self):
        conn = sqlite3.connect(str(self.db_path))
        try:
            conn.execute("PRAGMA journal_mode=WAL")
            conn.execute("""
                CREATE TABLE IF NOT EXISTS links (
                    id INTEGER PRIMARY KEY,
                    source_file TEXT NOT NULL,
                    source_chunk_id TEXT,
                    target_file TEXT NOT NULL,
                    target_chunk_id TEXT,
                    link_type TEXT NOT NULL DEFAULT 'relative',
                    anchor TEXT,
                    display_text TEXT DEFAULT '',
                    context TEXT DEFAULT '',
                    workspace TEXT NOT NULL DEFAULT '',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            conn.execute("CREATE INDEX IF NOT EXISTS idx_links_source ON links(source_file, workspace)")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_links_target ON links(target_file, workspace)")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_links_source_chunk ON links(source_chunk_id, workspace)")
            conn.execute("""
                CREATE TABLE IF NOT EXISTS link_stats (
                    source_file TEXT,
                    target_file TEXT,
                    workspace TEXT,
                    count INTEGER DEFAULT 1,
                    PRIMARY KEY (source_file, target_file, workspace)
                )
            """)
            conn.execute("""
                CREATE UNIQUE INDEX IF NOT EXISTS idx_links_unique
                ON links(source_file, target_file, COALESCE(anchor, ''), workspace)
            """)
            conn.commit()
        finally:
            conn.close()

    def _connect(self):
        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        return conn

    def add_links_batch(self, links: list[ExtractedLink], workspace: str = "") -> int:
        conn = self._connect()
        try:
            for link in links:
                conn.execute(
                    "INSERT OR IGNORE INTO links "
                    "(source_file, source_chunk_id, target_file, target_chunk_id, "
                    "link_type, anchor, display_text, context, workspace) "
                    "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (
                        link.source_file,
                        link.source_chunk_id,
                        link.target_file,
                        link.target_chunk_id,
                        link.link_type.value,
                        link.anchor,
                        link.display_text,
                        link.context[:500] if link.context else "",
                        workspace,
                    ),
                )
            conn.commit()
        finally:
            conn.close()

        return self.count()

    def _run_query(self, sql: str, params=None, fetch_one=False):
        conn = self._connect()
        try:
            cursor = conn.execute(sql, params or [])
            if fetch_one:
                return cursor.fetchone()
            return cursor.fetchall()
        finally:
            conn.close()

    def _run_write(self, sql: str, params=None, multiple: Optional[list[tuple]] = None) -> None:
        conn = self._connect()
        try:
            if multiple:
                conn.executemany(sql, multiple)
            else:
                conn.execute(sql, params or [])
            conn.commit()
        finally:
            conn.close()

    def get_outgoing_links(self, file: str, workspace: str = "") -> list[ExtractedLink]:
        rows = self._run_query(
            "SELECT DISTINCT source_file, target_file, link_type, anchor, display_text, context "
            "FROM links WHERE source_file = ? AND workspace = ? "
            "ORDER BY target_file",
            (file, workspace),
        )
        return [self._row_to_link(row, file) for row in rows]

    def get_incoming_links(self, file: str, workspace: str = "") -> list[ExtractedLink]:
        rows = self._run_query(
            "SELECT DISTINCT source_file, target_file, link_type, anchor, display_text, context "
            "FROM links WHERE target_file = ? AND workspace = ? "
            "ORDER BY source_file",
            (file, workspace),
        )
        return [self._row_to_link(row, file, is_incoming=True) for row in rows]

    def get_neighbors(self, file: str, workspace: str = "", hops: int = 1) -> dict[int, set[str]]:
        visited: set[str] = {file}
        frontier: set[str] = {file}
        result: dict[int, set[str]] = {}

        for hop in range(1, hops + 1):
            next_frontier: set[str] = set()
            for f in frontier:
                rows = self._run_query(
                    "SELECT target_file FROM links WHERE source_file = ? AND workspace = ? "
                    "UNION SELECT source_file FROM links WHERE target_file = ? AND workspace = ?",
                    (f, workspace, f, workspace),
                )
                for row in rows:
                    target = row[0]
                    if target not in visited:
                        next_frontier.add(target)
                        visited.add(target)
            result[hop] = next_frontier
            frontier = next_frontier
            if not frontier:
                break

        return result

    def delete_file_links(self, file: str, workspace: str = "") -> None:
        self._run_write("DELETE FROM links WHERE source_file = ? AND workspace = ?", (file, workspace))
        self._run_write("DELETE FROM links WHERE target_file = ? AND workspace = ?", (file, workspace))

    def count(self) -> int:
        result = self._run_query("SELECT COUNT(*) FROM links", fetch_one=True)
        if result is None:
            return 0
        return result[0]

    def stats(self) -> dict:
        total = self._run_query("SELECT COUNT(*) FROM links", fetch_one=True)
        us = self._run_query("SELECT COUNT(DISTINCT source_file) FROM links", fetch_one=True)
        ut = self._run_query("SELECT COUNT(DISTINCT target_file) FROM links", fetch_one=True)
        return {
            "links": total[0] if total else 0,
            "unique_sources": us[0] if us else 0,
            "unique_targets": ut[0] if ut else 0,
            "type": "graph",
        }

    def clear(self) -> None:
        self._run_write("DELETE FROM links")
        self._run_write("DELETE FROM link_stats")

    def _row_to_link(self, row, source_file: str, is_incoming: bool = False) -> ExtractedLink:
        if is_incoming:
            return ExtractedLink(
                source_file=row["source_file"],
                target_file=source_file,
                link_type=LinkType(row["link_type"]) if row["link_type"] else LinkType.RELATIVE,
                anchor=row["anchor"],
                display_text=row["display_text"] or "",
                context=row["context"] or "",
            )
        return ExtractedLink(
            source_file=source_file,
            target_file=row["target_file"],
            link_type=LinkType(row["link_type"]) if row["link_type"] else LinkType.RELATIVE,
            anchor=row["anchor"],
            display_text=row["display_text"] or "",
            context=row["context"] or "",
        )
