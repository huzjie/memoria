# -*- coding: utf-8 -*-
"""Dependency-free local embedder: hashed bag-of-words into a fixed vector.

Good enough for keyword-level semantic search without any model or server.
Swap in a real embedder (OpenAI, sentence-transformers) via the Embedder
interface for production-grade semantics.
"""
from __future__ import annotations

import hashlib
import math
import re
from typing import List

from memoria.graph.index import tokenize

_DIM = 256
_WORD = re.compile(r"[\w\u4e00-\u9fff]+")


def _h(word: str, bucket: int) -> int:
    d = hashlib.md5(word.encode("utf-8")).digest()
    return int.from_bytes(d[:4], "big") % bucket


def cosine_similarity(a: List[float], b: List[float]) -> float:
    if not a or not b:
        return 0.0
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)


class LocalEmbedder:
    """Hashed bag-of-words embedding, deterministic and offline."""

    def __init__(self, dim: int = _DIM):
        self.dim = dim

    def embed(self, text: str) -> List[float]:
        vec = [0.0] * self.dim
        for tok in tokenize(text):
            vec[_h(tok, self.dim)] += 1.0
        norm = math.sqrt(sum(v * v for v in vec))
        if norm > 0:
            vec = [v / norm for v in vec]
        return vec
