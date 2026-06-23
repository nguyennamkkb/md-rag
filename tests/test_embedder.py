from mcp_markdown_rag.ingest.embedder import Embedder


class TestEmbedder:
    def test_init(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        assert embedder.model_name == "all-MiniLM-L6-v2"

    def test_dimension(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        assert embedder.dimension == 384

    def test_embed_query(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        emb = embedder.embed_query("test query")
        assert len(emb) == 384
        assert all(isinstance(v, float) for v in emb)

    def test_embed_documents(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        embs = embedder.embed_documents(["doc one", "doc two"])
        assert len(embs) == 2
        assert len(embs[0]) == 384

    def test_embed_normalized(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        emb = embedder.embed_query("test")
        import math

        magnitude = math.sqrt(sum(v * v for v in emb))
        assert abs(magnitude - 1.0) < 0.01

    def test_similar_queries_close(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        emb1 = embedder.embed_query("mood tracking app")
        emb2 = embedder.embed_query("mood tracker app")
        dot = sum(a * b for a, b in zip(emb1, emb2))
        assert dot > 0.8

    def test_diff_queries_far(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        emb1 = embedder.embed_query("mood tracking")
        emb2 = embedder.embed_query("weather forecast")
        dot = sum(a * b for a, b in zip(emb1, emb2))
        assert dot < 0.8

    def test_empty_text(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        emb = embedder.embed_query("")
        assert len(emb) == 384
