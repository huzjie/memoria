# -*- coding: utf-8 -*-
"""Memory asset interface."""
from __future__ import annotations

from typing import Any, Dict, List, Optional

from memoria.graph.base import GraphStore


class MemoryAsset:
    """A named view over the graph store (one of the four assets)."""

    name = "base"

    def __init__(self, store: GraphStore):
        self.store = store

    def write(self, key: str, value: Any, **meta) -> str:
        raise NotImplementedError

    def read(self, key: str) -> Any:
        raise NotImplementedError

    def search(self, query: str, limit: int = 10) -> List[Any]:
        raise NotImplementedError

    def recall(self, query: str, limit: int = 10) -> List[Any]:
        """Alias for search, used by the retrieval layer."""
        return self.search(query, limit)

    def forget(self, key: str) -> None:
        raise NotImplementedError

    def stats(self) -> Dict[str, Any]:
        return {"asset": self.name}
