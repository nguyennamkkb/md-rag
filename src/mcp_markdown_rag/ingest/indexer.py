from pathlib import Path
from typing import Callable, Optional

from mcp_markdown_rag.ingest.chunker import MarkdownChunker
from mcp_markdown_rag.ingest.embedder import Embedder
from mcp_markdown_rag.ingest.hasher import ContentHasher
from mcp_markdown_rag.ingest.links import LinkExtractor
from mcp_markdown_rag.ingest.parser import MarkdownParser
from mcp_markdown_rag.models import IndexStatus
from mcp_markdown_rag.store.graph_store import GraphStore
from mcp_markdown_rag.store.sqlite_fts import SQLiteFTSStore
from mcp_markdown_rag.store.vector_store import ChromaVectorStore


class Indexer:
    def __init__(
        self,
        workspace_name: str,
        workspace_path: Path,
        vector_store: ChromaVectorStore,
        fts_store: SQLiteFTSStore,
        graph_store: GraphStore,
        embedder: Embedder,
        chunker: Optional[MarkdownChunker] = None,
        index_dir: Optional[Path] = None,
    ):
        self.workspace_name = workspace_name
        self.workspace_path = workspace_path
        self.vector_store = vector_store
        self.fts_store = fts_store
        self.graph_store = graph_store
        self.embedder = embedder
        self.parser = MarkdownParser()
        self.chunker = chunker or MarkdownChunker(max_tokens=800, min_tokens=2, overlap_tokens=80)
        self.link_extractor = LinkExtractor()
        hash_db_path = (index_dir or workspace_path) / "hashes.db"
        self.hasher = ContentHasher(hash_db_path)

    def index_file(self, file_path: Path) -> IndexStatus:
        try:
            content = file_path.read_text(encoding="utf-8")

            document = self.parser.parse(content, str(file_path))

            chunks = self.chunker.chunk(document)
            for chunk in chunks:
                chunk.workspace = self.workspace_name

            new_chunks, removed_ids = self.hasher.diff_chunks(chunks, scope_file=str(file_path))

            links = self.link_extractor.extract(content, str(file_path), self.workspace_path)
            for chunk in chunks:
                chunk.links = list(links)
                chunk.linked_files = list(set(link.target_file for link in links))

            if new_chunks:
                embeddings = self.embedder.embed_chunks(new_chunks)
                self.vector_store.upsert(new_chunks, embeddings)

            self.fts_store.upsert(new_chunks)

            if removed_ids:
                self.vector_store.delete(removed_ids)
                self.fts_store.delete(removed_ids)

            self.graph_store.delete_file_links(str(file_path), self.workspace_name)
            link_count = self.graph_store.add_links_batch(links, self.workspace_name)

            self.hasher.update_hashes(chunks)

            return IndexStatus(
                file=str(file_path),
                chunks_added=len(new_chunks),
                chunks_removed=len(removed_ids),
                links_added=link_count,
                success=True,
            )
        except Exception as e:
            return IndexStatus(
                file=str(file_path),
                chunks_added=0,
                chunks_removed=0,
                links_added=0,
                success=False,
                error=str(e),
            )

    def index_all(
        self, pattern: str = "*.md", progress_cb: Optional[Callable[[int, int], None]] = None
    ) -> tuple[list[IndexStatus], int, int]:
        statuses: list[IndexStatus] = []
        total_added = 0
        total_removed = 0
        md_files = list(self.workspace_path.rglob(pattern))
        total = len(md_files)

        for idx, md_file in enumerate(sorted(md_files)):
            status = self.index_file(md_file)
            statuses.append(status)
            total_added += status.chunks_added
            total_removed += status.chunks_removed
            if progress_cb and idx % 10 == 0:
                progress_cb(idx + 1, total)

        return statuses, total_added, total_removed

    def remove_file(self, file_path: str, chunk_ids: Optional[list[str]] = None) -> None:
        self.graph_store.delete_file_links(file_path, self.workspace_name)
        if chunk_ids:
            self.vector_store.delete(chunk_ids)
            self.fts_store.delete(chunk_ids)

    def reindex(self) -> tuple[list[IndexStatus], int, int]:
        self.vector_store.clear()
        self.fts_store.clear()
        self.graph_store.clear()
        self.hasher.clear()
        return self.index_all()
