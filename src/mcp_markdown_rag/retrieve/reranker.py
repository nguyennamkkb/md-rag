"""Cross-encoder reranker for improving search result accuracy."""

from mcp_markdown_rag.models import SearchResult


class CrossEncoderReranker:
    def __init__(self, model_name: str = "cross-encoder/ms-marco-MiniLM-L-6-v2", device: str = "auto"):
        self.model_name = model_name
        self.device = device
        self._model = None

    def _load_model(self):
        from sentence_transformers import CrossEncoder

        self._model = CrossEncoder(self.model_name, device=self.device)

    def rerank(
        self,
        query: str,
        chunks: list[SearchResult],
        top_n: int = 5,
    ) -> list[SearchResult]:
        if not chunks:
            return chunks

        if self._model is None:
            self._load_model()

        assert self._model is not None
        pairs = [(query, c.content[:512]) for c in chunks]
        scores = self._model.predict(pairs, show_progress_bar=False)

        for chunk, score in zip(chunks, scores):
            chunk.score = float(score)

        chunks.sort(key=lambda c: c.score, reverse=True)
        return chunks[:top_n]
