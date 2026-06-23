import threading
from pathlib import Path
from typing import Callable, Optional

from tenacity import retry, stop_after_attempt, wait_exponential

from mcp_markdown_rag.models import Chunk


class Embedder:
    def __init__(
        self,
        model_name: str = "intfloat/multilingual-e5-small",
        device: str = "auto",
        cache_dir: Optional[Path] = None,
        batch_size: int = 32,
    ):
        self.model_name = model_name
        self.device = device
        self.cache_dir = cache_dir
        self.batch_size = batch_size
        self._model = None
        self._model_lock = threading.Lock()

    def _resolve_device(self) -> str:
        if self.device != "auto":
            return self.device
        import torch

        if torch.backends.mps.is_available():
            return "mps"
        if torch.cuda.is_available():
            return "cuda"
        return "cpu"

    @property
    def model(self):
        if self._model is None:
            with self._model_lock:
                if self._model is None:
                    self._model = self._load_model()
        return self._model

    @retry(stop=stop_after_attempt(3), wait=wait_exponential(min=2, max=10))
    def _load_model(self):
        from sentence_transformers import SentenceTransformer

        return SentenceTransformer(
            self.model_name,
            device=self._resolve_device(),
            cache_folder=str(self.cache_dir) if self.cache_dir else None,
        )

    def _add_prefix(self, text: str, is_query: bool) -> str:
        if "e5" not in self.model_name.lower():
            return text
        return ("query: " if is_query else "passage: ") + text

    def embed_documents(self, texts: list[str]) -> list[list[float]]:
        if not texts:
            return []
        prefixed = [self._add_prefix(t, is_query=False) for t in texts]
        embeddings = self.model.encode(
            prefixed,
            batch_size=self.batch_size,
            show_progress_bar=False,
            convert_to_numpy=True,
            normalize_embeddings=True,
        )
        return embeddings.tolist()

    def embed_query(self, text: str) -> list[float]:
        prefixed = self._add_prefix(text, is_query=True)
        embedding = self.model.encode(
            prefixed,
            convert_to_numpy=True,
            normalize_embeddings=True,
        )
        return embedding.tolist()

    def embed_chunks(self, chunks: list[Chunk], progress_cb: Optional[Callable] = None) -> list[list[float]]:
        if not chunks:
            return []
        texts = [c.content for c in chunks]
        embeddings = self.embed_documents(texts)
        if progress_cb:
            progress_cb(len(chunks), len(chunks))
        return embeddings

    @property
    def dimension(self) -> int:
        return self.model.get_sentence_embedding_dimension()
