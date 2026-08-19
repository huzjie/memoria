# -*- coding: utf-8 -*-
"""MemoryHub: orchestrate the four memory assets over a shared graph store."""
from __future__ import annotations

from typing import Any, Dict, List, Optional

from memoria.graph.base import GraphStore
from memoria.memory.episodic import ChatMemory
from memoria.memory.procedural import SkillMemory
from memoria.memory.semantic import WikiMemory
from memoria.memory.structural import CodeGraphMemory


class MemoryHub:
    """Single entry point for all memory operations."""

    ASSET_CLASSES = {
        "episodic": ChatMemory,
        "procedural": SkillMemory,
        "semantic": WikiMemory,
        "structural": CodeGraphMemory,
    }

    def __init__(self, store: GraphStore, assets: Optional[List[str]] = None):
        self.store = store
        names = assets or list(self.ASSET_CLASSES)
        self.assets: Dict[str, Any] = {
            name: self.ASSET_CLASSES[name](store) for name in names if name in self.ASSET_CLASSES
        }

    def asset(self, name: str):
        if name not in self.assets:
            raise KeyError("unknown memory asset: " + name)
        return self.assets[name]

    def write(self, asset: str, key: str, value: Any, **meta) -> str:
        return self.asset(asset).write(key, value, **meta)

    def read(self, asset: str, key: str) -> Any:
        return self.asset(asset).read(key)

    def search(self, asset: str, query: str, limit: int = 10) -> List[Any]:
        return self.asset(asset).search(query, limit)

    def recall_all(self, query: str, limit: int = 5) -> Dict[str, List[Any]]:
        """Search across all assets, returning grouped results."""
        out = {}
        for name, a in self.assets.items():
            out[name] = a.search(query, limit)
        return out

    def stats(self) -> Dict[str, Any]:
        return {name: a.stats() for name, a in self.assets.items()}
