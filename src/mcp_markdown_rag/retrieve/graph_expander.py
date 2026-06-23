"""Expand search results by following markdown links (1-2 hops)."""

from typing import Optional

from mcp_markdown_rag.models import SearchResult
from mcp_markdown_rag.store.graph_store import GraphStore
from mcp_markdown_rag.store.vector_store import ChromaVectorStore


class GraphExpander:
    def __init__(
        self,
        graph_store: GraphStore,
        vector_store: ChromaVectorStore,
        max_hops: int = 1,
        decay: float = 0.5,
        top_k_per_neighbor: int = 1,
    ):
        self.graph_store = graph_store
        self.vector_store = vector_store
        self.max_hops = max_hops
        self.decay = decay
        self.top_k_per_neighbor = top_k_per_neighbor

    def expand(
        self,
        initial_chunks: list[SearchResult],
        query: str = "",
        query_embedding: Optional[list[float]] = None,
        workspace: Optional[str] = None,
    ) -> list[SearchResult]:
        visited: set[str] = {c.chunk_id for c in initial_chunks}
        expanded = list(initial_chunks)
        frontier = initial_chunks

        for hop in range(1, self.max_hops + 1):
            next_frontier: list[SearchResult] = []
            for chunk in frontier:
                linked_files = self.graph_store.get_outgoing_links(chunk.file_path, workspace or "")

                for link in linked_files:
                    if not link.target_file or link.target_file == chunk.file_path:
                        continue

                    if query_embedding:
                        neighbors = self.vector_store.query(
                            query_embedding=query_embedding,
                            top_k=self.top_k_per_neighbor,
                            metadata_filter={"file_path": link.target_file},
                        )
                    else:
                        neighbors = []

                    for neighbor in neighbors:
                        if neighbor.chunk_id not in visited:
                            neighbor.score = chunk.score * (self.decay**hop)
                            visited.add(neighbor.chunk_id)
                            next_frontier.append(neighbor)
                            expanded.append(neighbor)

            frontier = next_frontier
            if not frontier:
                break

        return expanded
