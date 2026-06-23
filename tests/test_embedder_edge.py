"""Edge case tests for Embedder."""

from mcp_markdown_rag.ingest.embedder import Embedder
from mcp_markdown_rag.models import Chunk


class TestEmbedderEdgeCases:
    def test_empty_texts_list(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        result = embedder.embed_documents([])
        assert result == []

    def test_single_document(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        result = embedder.embed_documents(["Hello world"])
        assert len(result) == 1
        assert len(result[0]) == 384

    def test_batch_documents(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2", batch_size=2)
        texts = [f"Document number {i}" for i in range(5)]
        result = embedder.embed_documents(texts)
        assert len(result) == 5
        assert all(len(e) == 384 for e in result)

    def test_embed_query_single(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        result = embedder.embed_query("test query")
        assert len(result) == 384
        assert all(isinstance(v, float) for v in result)

    def test_embed_chunks_empty(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        result = embedder.embed_chunks([])
        assert result == []

    def test_embed_chunks_with_data(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        chunks = [
            Chunk(
                id="c1",
                file_path="/a.md",
                file_name="a.md",
                heading_chain=["a.md", "S1"],
                heading_level=2,
                content="Content one",
            ),
            Chunk(
                id="c2",
                file_path="/b.md",
                file_name="b.md",
                heading_chain=["b.md", "S1"],
                heading_level=2,
                content="Content two",
            ),
        ]
        result = embedder.embed_chunks(chunks)
        assert len(result) == 2
        assert all(len(e) == 384 for e in result)

    def test_progress_callback(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        calls = []

        def cb(done, total):
            calls.append((done, total))

        chunks = [
            Chunk(
                id="c1",
                file_path="/a.md",
                file_name="a.md",
                heading_chain=["a.md"],
                heading_level=2,
                content="Hello world A",
            ),
            Chunk(
                id="c2",
                file_path="/b.md",
                file_name="b.md",
                heading_chain=["b.md"],
                heading_level=2,
                content="Hello world B",
            ),
        ]
        embedder.embed_chunks(chunks, progress_cb=cb)
        assert len(calls) > 0
        assert calls[-1] == (2, 2)

    def test_e5_prefix_passage(self):
        embedder = Embedder(model_name="intfloat/multilingual-e5-small")
        text = "Some passage text"
        prefix = embedder._add_prefix(text, is_query=False)
        assert prefix.startswith("passage: ")
        assert "Some passage text" in prefix

    def test_e5_prefix_query(self):
        embedder = Embedder(model_name="intfloat/multilingual-e5-small")
        text = "search query"
        prefix = embedder._add_prefix(text, is_query=True)
        assert prefix.startswith("query: ")
        assert "search query" in prefix

    def test_non_e5_no_prefix(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        assert embedder._add_prefix("hello", is_query=False) == "hello"
        assert embedder._add_prefix("hello", is_query=True) == "hello"

    def test_embed_normalized(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        emb = embedder.embed_query("test")
        magnitude = sum(v * v for v in emb) ** 0.5
        assert abs(magnitude - 1.0) < 0.01

    def test_embed_deterministic(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        e1 = embedder.embed_query("consistent text")
        e2 = embedder.embed_query("consistent text")
        assert e1 == e2

    def test_different_queries_different_embeddings(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        e1 = embedder.embed_query("mood tracking application")
        e2 = embedder.embed_query("weather forecast report")
        dot = sum(a * b for a, b in zip(e1, e2))
        assert dot < 0.9

    def test_similar_queries_similar_embeddings(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        e1 = embedder.embed_query("mood tracking")
        e2 = embedder.embed_query("mood tracker")
        dot = sum(a * b for a, b in zip(e1, e2))
        assert dot > 0.7

    def test_dimension_property(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        assert embedder.dimension == 384

    def test_multilingual_embedding(self):
        embedder = Embedder(model_name="intfloat/multilingual-e5-small")
        embs = embedder.embed_documents(["Xin chào thế giới", "Hello world", "こんにちは世界"])
        assert len(embs) == 3
        assert all(len(e) == 384 for e in embs)

    def test_long_text_embedding(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        long_text = "word " * 5000
        emb = embedder.embed_query(long_text)
        assert len(emb) == 384

    def test_progress_callback_zero_chunks(self):
        embedder = Embedder(model_name="all-MiniLM-L6-v2")
        calls = []

        def cb(done, total):
            calls.append((done, total))

        result = embedder.embed_chunks([], progress_cb=cb)
        assert result == []
        assert calls == []
