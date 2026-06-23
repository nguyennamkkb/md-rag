"""Unified retriever orchestrating hybrid search + expansion + reranking."""

import time
from typing import Optional

from mcp_markdown_rag.ingest.embedder import Embedder
from mcp_markdown_rag.models import SearchResult
from mcp_markdown_rag.retrieve.filter import FilterEngine
from mcp_markdown_rag.retrieve.graph_expander import GraphExpander
from mcp_markdown_rag.retrieve.hybrid import HybridSearcher
from mcp_markdown_rag.retrieve.query_expander import QueryExpander
from mcp_markdown_rag.retrieve.reranker import CrossEncoderReranker
from mcp_markdown_rag.store.graph_store import GraphStore
from mcp_markdown_rag.store.sqlite_fts import SQLiteFTSStore
from mcp_markdown_rag.store.vector_store import ChromaVectorStore


class Retriever:
    def __init__(
        self,
        workspace: str,
        vector_store: ChromaVectorStore,
        fts_store: SQLiteFTSStore,
        graph_store: GraphStore,
        embedder: Embedder,
        glossary: Optional[dict[str, str]] = None,
        synonyms: Optional[dict[str, list[str]]] = None,
        enable_reranker: bool = True,
        enable_graph_expansion: bool = True,
    ):
        self.workspace = workspace
        self.vector_store = vector_store
        self.fts_store = fts_store
        self.graph_store = graph_store
        self.embedder = embedder
        self.hybrid = HybridSearcher(vector_store, fts_store, embedder)
        self.query_expander = QueryExpander(
            glossary=glossary
            or {
                "FR": "Functional Requirement",
                "UC": "Use Case",
                "WF": "Wireframe",
                "ADR": "Architecture Decision Record",
                "NFR": "Non-Functional Requirement",
                "PRD": "Product Requirements Document",
            },
            synonyms=synonyms
            or {
                "mood": ["emotion", "feeling", "cảm xúc", "tâm trạng"],
                "check-in": ["mood entry", "log", "ghi nhận"],
                "emoji": ["icon", "face", "biểu tượng"],
                "chart": ["graph", "biểu đồ", "visualization"],
                "streak": ["consecutive", "chuỗi", "liên tiếp"],
            },
        )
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
        enable_rerank: bool = True,
    ) -> list[SearchResult]:
        telemetry: dict = {}
        start = time.time()

        expanded_query = self.query_expander.expand(query)
        telemetry["expanded_query"] = expanded_query

        filter_dict: dict = {}
        if tags:
            filter_dict["tags"] = tags
        if file_pattern:
            filter_dict["file_path"] = file_pattern

        hybrid_results = self.hybrid.search(expanded_query, top_k=20, metadata_filter=filter_dict)
        telemetry["hybrid_count"] = len(hybrid_results)

        if expand_graph and self.enable_graph_expansion:
            query_emb = self.embedder.embed_query(expanded_query)
            self.graph_expander.max_hops = expand_hops
            expanded = self.graph_expander.expand(
                hybrid_results,
                query=expanded_query,
                query_embedding=query_emb,
                workspace=self.workspace,
            )
        else:
            expanded = hybrid_results
        telemetry["expanded_count"] = len(expanded)

        if enable_rerank and self.reranker:
            final = self.reranker.rerank(query, expanded, top_n=top_k)
        else:
            final = expanded[:top_k]
        telemetry["final_count"] = len(final)
        telemetry["total_time_ms"] = int((time.time() - start) * 1000)

        if final:
            final[0].telemetry = telemetry

        return final
