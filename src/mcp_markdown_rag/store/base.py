from abc import ABC, abstractmethod
from typing import Optional

from mcp_markdown_rag.models import Chunk, SearchResult


class BaseStore(ABC):
    @abstractmethod
    def upsert(self, chunks: list[Chunk], embeddings: Optional[list[list[float]]] = None) -> None:
        """Insert or update chunks. Idempotent on chunk_id."""

    @abstractmethod
    def delete(self, chunk_ids: list[str]) -> None:
        """Delete chunks by ID. No-op if not exists."""

    @abstractmethod
    def query(
        self,
        query: str = "",
        query_embedding: Optional[list[float]] = None,
        top_k: int = 10,
        metadata_filter: Optional[dict] = None,
    ) -> list[SearchResult]:
        """Search chunks. Either query (text) or query_embedding (vector)."""

    @abstractmethod
    def clear(self) -> None:
        """Delete all chunks. Used for full re-index."""

    @abstractmethod
    def count(self) -> int:
        """Return total chunk count."""

    @abstractmethod
    def stats(self) -> dict:
        """Return store statistics."""
