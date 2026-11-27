"""Turns text into vectors.

The real app uses all-MiniLM-L6-v2 through fastembed (ONNX runtime, no
PyTorch), which keeps installs small. Tests swap in a tiny fake embedder so
they run offline in a second.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Protocol

import numpy as np

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"


class Embedder(Protocol):
    def embed(self, texts: Sequence[str]) -> np.ndarray:
        """Return one L2-normalised row per text, shape (len(texts), dim)."""
        ...


def normalise(vectors: np.ndarray) -> np.ndarray:
    vectors = np.asarray(vectors, dtype=np.float32)
    norms = np.linalg.norm(vectors, axis=1, keepdims=True)
    norms[norms == 0] = 1.0
    return vectors / norms


class FastEmbedEmbedder:
    """Sentence embeddings from all-MiniLM-L6-v2 (384 dimensions)."""

    def __init__(self, model_name: str = MODEL_NAME):
        from fastembed import TextEmbedding  # imported lazily: heavy

        self._model = TextEmbedding(model_name)

    def embed(self, texts: Sequence[str]) -> np.ndarray:
        if not texts:
            return np.zeros((0, 384), dtype=np.float32)
        return normalise(np.array(list(self._model.embed(list(texts)))))
