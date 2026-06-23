from pathlib import Path
from typing import Optional

import chromadb
from chromadb.config import Settings

from mcp_markdown_rag.models import Chunk, SearchResult
from mcp_markdown_rag.store.base import BaseStore


class ChromaVectorStore(BaseStore):
    def __init__(self, persist_dir: Path, collection_name: str = "chunks"):
        self.persist_dir = persist_dir
        self.persist_dir.mkdir(parents=True, exist_ok=True)
        self.client = chromadb.PersistentClient(
            path=str(persist_dir),
            settings=Settings(anonymized_telemetry=False),
        )
        self.collection = self.client.get_or_create_collection(
            name=collection_name,
            metadata={"hnsw:space": "cosine"},
        )

    def upsert(self, chunks: list[Chunk], embeddings: Optional[list[list[float]]] = None) -> None:
        if not chunks:
            return
        if not embeddings:
            raise ValueError("ChromaVectorStore requires embeddings")
        if len(embeddings) != len(chunks):
            raise ValueError(f"embeddings count ({len(embeddings)}) != chunks count ({len(chunks)})")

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

        batch_size = 5000
        for i in range(0, len(chunks), batch_size):
            self.collection.upsert(
                ids=ids[i : i + batch_size],
                embeddings=embeddings[i : i + batch_size],
                documents=documents[i : i + batch_size],
                metadatas=metadatas[i : i + batch_size],
            )

    def delete(self, chunk_ids: list[str]) -> None:
        if not chunk_ids:
            return
        self.collection.delete(ids=chunk_ids)

    def query(
        self,
        query: str = "",
        query_embedding: Optional[list[float]] = None,
        top_k: int = 10,
        metadata_filter: Optional[dict] = None,
    ) -> list[SearchResult]:
        if query_embedding is None:
            raise ValueError("ChromaVectorStore requires query_embedding")

        where = self._build_where(metadata_filter or {})

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            where=where,
        )

        search_results = []
        if results and results.get("ids"):
            for i, chunk_id in enumerate(results["ids"][0]):
                meta = results["metadatas"][0][i] if results.get("metadatas") else {}
                distance = results["distances"][0][i] if results.get("distances") else 0.0
                doc = results["documents"][0][i] if results.get("documents") else ""
                search_results.append(
                    SearchResult(
                        chunk_id=chunk_id,
                        score=max(0.0, 1.0 - distance),
                        file_path=meta.get("file_path", ""),
                        heading_chain=meta.get("heading_chain", "").split(" > "),
                        content=doc,
                    )
                )
        return search_results

    def _build_where(self, filter: dict) -> Optional[dict]:
        """Build ChromaDB-compatible where clause.

        ChromaDB 1.5.x supports implicit equals: {'field': 'value'}
        and $and/$or for combining conditions.
        """
        conditions = []
        for key in ("file_path", "workspace", "content_type"):
            if key in filter and filter[key]:
                conditions.append({key: filter[key]})
        if "tags" in filter and filter["tags"]:
            if len(filter["tags"]) == 1:
                conditions.append({"tags": filter["tags"][0]})
            else:
                tag_conds = [{"tags": t} for t in filter["tags"]]
                conditions.append({"$or": tag_conds})

        if not conditions:
            return None
        if len(conditions) == 1:
            return conditions[0]
        return {"$and": conditions}

    def clear(self) -> None:
        self.client.delete_collection(self.collection.name)
        self.collection = self.client.get_or_create_collection(
            name=self.collection.name,
            metadata={"hnsw:space": "cosine"},
        )

    def count(self) -> int:
        return self.collection.count()

    def stats(self) -> dict:
        return {"chunks": self.count(), "type": "chroma"}
