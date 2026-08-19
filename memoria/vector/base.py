# -*- coding: utf-8 -*-
"""Embedder interface."""
from __future__ import annotations

from typing import List


class Embedder:
    def embed(self, text: str) -> List[float]:
        raise NotImplementedError

    def embed_batch(self, texts: List[str]) -> List[List[float]]:
        return [self.embed(t) for t in texts]
