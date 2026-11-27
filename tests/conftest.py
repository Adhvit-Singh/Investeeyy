"""Shared fixtures. Tests use a tiny bag-of-words embedder so they run offline."""

import hashlib
import re
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from investeeyy import Matcher, load_investors  # noqa: E402
from investeeyy.embedder import normalise  # noqa: E402

DIM = 512


class FakeEmbedder:
    """Hashes each word into a bucket. Texts that share words get similar vectors."""

    def embed(self, texts):
        out = np.zeros((len(texts), DIM), dtype=np.float32)
        for row, text in enumerate(texts):
            for word in re.findall(r"[a-z0-9]+", text.lower()):
                if len(word) > 2:
                    bucket = int(hashlib.md5(word.encode()).hexdigest(), 16) % DIM
                    out[row, bucket] += 1.0
        return normalise(out)


@pytest.fixture(scope="session")
def investors():
    return load_investors()


@pytest.fixture(scope="session")
def matcher(investors):
    return Matcher(FakeEmbedder(), investors)
