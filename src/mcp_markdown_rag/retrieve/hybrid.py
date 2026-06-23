"""Hybrid search: Vector + BM25 + RRF fusion."""

from typing import Optional

from mcp_markdown_rag.ingest.embedder import Embedder
from mcp_markdown_rag.models import SearchResult
from mcp_markdown_rag.store.sqlite_fts import SQLiteFTSStore
from mcp_markdown_rag.store.vector_store import ChromaVectorStore


class HybridSearcher:
    def __init__(
        self,
        vector_store: ChromaVectorStore,
        fts_store: SQLiteFTSStore,
        embedder: Embedder,
        vector_weight: float = 0.6,
        bm25_weight: float = 0.4,
        rrf_k: int = 60,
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
        metadata_filter: Optional[dict] = None,
    ) -> list[SearchResult]:
        query_embedding = self.embedder.embed_query(query)

        vector_results = self.vector_store.query(
            query_embedding=query_embedding,
            top_k=top_k,
            metadata_filter=metadata_filter,
        )
        bm25_results = self.fts_store.query(
            query=query,
            top_k=top_k,
            metadata_filter=metadata_filter,
        )

        return self._rrf_fusion(vector_results, bm25_results)[:top_k]

    def _rrf_fusion(
        self,
        vector_results: list[SearchResult],
        bm25_results: list[SearchResult],
    ) -> list[SearchResult]:
        scores: dict[str, float] = {}
        chunks_map: dict[str, SearchResult] = {}

        for rank, chunk in enumerate(vector_results, start=1):
            cid = chunk.chunk_id
            scores[cid] = scores.get(cid, 0) + self.vector_weight * (1.0 / (self.rrf_k + rank))
            chunks_map[cid] = chunk

        for rank, chunk in enumerate(bm25_results, start=1):
            cid = chunk.chunk_id
            scores[cid] = scores.get(cid, 0) + self.bm25_weight * (1.0 / (self.rrf_k + rank))
            if cid not in chunks_map:
                chunks_map[cid] = chunk

        sorted_chunks = sorted(
            chunks_map.values(),
            key=lambda c: scores[c.chunk_id],
            reverse=True,
        )
        return sorted_chunks
