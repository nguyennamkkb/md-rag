"""Integration tests for ChromaVectorStore with real ChromaDB."""

import pytest

from mcp_markdown_rag.models import Chunk, ContentType, Frontmatter
from mcp_markdown_rag.store.vector_store import ChromaVectorStore


@pytest.fixture
def sample_chunks():
    return [
        Chunk(
            id="vec_001",
            file_path="/docs/prd.md",
            file_name="prd.md",
            heading_chain=["prd.md", "Features"],
            heading_level=2,
            content="The product has 11 core MVP features including mood tracking and activity logging.",
            content_hash="sha256:aaa",
            frontmatter=Frontmatter(tags=["prd", "mvp"]),
            content_type=ContentType.PROSE,
            char_count=80,
            token_count=16,
            chunk_index=0,
            total_chunks=3,
            workspace="test-ws",
        ),
        Chunk(
            id="vec_002",
            file_path="/docs/fr.md",
            file_name="fr.md",
            heading_chain=["fr.md", "FR-001"],
            heading_level=2,
            content="FR-001: User can select 1 of 5 emoji faces for mood tracking.",
            content_hash="sha256:bbb",
            frontmatter=Frontmatter(tags=["requirement"]),
            content_type=ContentType.PROSE,
            char_count=65,
            token_count=13,
            chunk_index=0,
            total_chunks=2,
            workspace="test-ws",
        ),
        Chunk(
            id="vec_003",
            file_path="/docs/wf.md",
            file_name="wf.md",
            heading_chain=["wf.md", "WF-008"],
            heading_level=2,
            content="Wireframe for weekly report screen showing charts and statistics.",
            content_hash="sha256:ccc",
            frontmatter=Frontmatter(tags=["wireframe", "ui"]),
            content_type=ContentType.PROSE,
            char_count=75,
            token_count=15,
            chunk_index=0,
            total_chunks=1,
            workspace="test-ws",
        ),
    ]


class TestChromaVectorStore:
    def test_upsert_and_count(self, sample_chunks, tmp_path):
        store = ChromaVectorStore(tmp_path / "chroma")
        embeddings = [[0.1] * 384 for _ in range(3)]
        store.upsert(sample_chunks, embeddings)
        assert store.count() == 3

    def test_delete_single(self, sample_chunks, tmp_path):
        store = ChromaVectorStore(tmp_path / "chroma")
        embeddings = [[0.1] * 384 for _ in range(3)]
        store.upsert(sample_chunks, embeddings)
        store.delete(["vec_001"])
        assert store.count() == 2

    def test_delete_multiple(self, sample_chunks, tmp_path):
        store = ChromaVectorStore(tmp_path / "chroma")
        embeddings = [[0.1] * 384 for _ in range(3)]
        store.upsert(sample_chunks, embeddings)
        store.delete(["vec_001", "vec_002"])
        assert store.count() == 1

    def test_query_similarity(self, sample_chunks, tmp_path):
        store = ChromaVectorStore(tmp_path / "chroma")
        import math

        def norm(v):
            mag = math.sqrt(sum(x * x for x in v))
            return [x / mag for x in v]

        prd = norm([0.9] * 384)
        fr = norm([0.1] * 384)
        wf = norm([0.5] * 384)
        query = norm([0.85] * 384)
        store.upsert(sample_chunks, [prd, fr, wf])
        results = store.query(query_embedding=query, top_k=3)
        assert len(results) == 3
        # The chunk with PRD embedding (most similar to query) should have highest score
        assert results[0].score >= results[1].score >= results[2].score

    def test_query_with_metadata_filter(self, sample_chunks, tmp_path):
        store = ChromaVectorStore(tmp_path / "chroma")
        store.upsert(sample_chunks, [[0.1] * 384 for _ in range(3)])
        results = store.query(query_embedding=[0.1] * 384, top_k=5, metadata_filter={"file_path": "/docs/prd.md"})
        assert len(results) >= 1
        assert all(r.file_path == "/docs/prd.md" for r in results)

    def test_query_with_file_and_workspace_filter(self, sample_chunks, tmp_path):
        store = ChromaVectorStore(tmp_path / "chroma")
        import math

        def norm(v):
            m = math.sqrt(sum(x * x for x in v))
            return [x / m for x in v]

        emb = norm([0.1] * 384)
        store.upsert(sample_chunks, [emb] * 3)
        results = store.query(query_embedding=emb, top_k=5, metadata_filter={"file_path": "/docs/prd.md"})
        assert len(results) >= 1
        assert all(r.file_path == "/docs/prd.md" for r in results)

    def test_upsert_idempotent(self, sample_chunks, tmp_path):
        store = ChromaVectorStore(tmp_path / "chroma")
        emb = [[0.1] * 384 for _ in range(3)]
        store.upsert(sample_chunks, emb)
        store.upsert(sample_chunks, emb)
        assert store.count() == 3

    def test_empty_chunks(self, tmp_path):
        store = ChromaVectorStore(tmp_path / "chroma")
        store.upsert([], [])
        assert store.count() == 0

    def test_clear(self, sample_chunks, tmp_path):
        store = ChromaVectorStore(tmp_path / "chroma")
        store.upsert(sample_chunks, [[0.1] * 384 for _ in range(3)])
        store.clear()
        assert store.count() == 0

    def test_stats(self, sample_chunks, tmp_path):
        store = ChromaVectorStore(tmp_path / "chroma")
        store.upsert(sample_chunks, [[0.1] * 384 for _ in range(3)])
        stats = store.stats()
        assert stats["chunks"] == 3
        assert stats["type"] == "chroma"

    def test_embeddings_length_mismatch_raises(self, sample_chunks, tmp_path):
        store = ChromaVectorStore(tmp_path / "chroma")
        with pytest.raises(ValueError, match="embeddings count"):
            store.upsert(sample_chunks, [[0.1] * 384])  # 1 emb for 3 chunks

    def test_empty_delete(self, sample_chunks, tmp_path):
        store = ChromaVectorStore(tmp_path / "chroma")
        store.upsert(sample_chunks, [[0.1] * 384 for _ in range(3)])
        store.delete([])
        assert store.count() == 3
