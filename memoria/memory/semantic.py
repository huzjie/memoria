# -*- coding: utf-8 -*-
"""LLM-Wiki: distilled, long-lived semantic facts (the "semantic layer")."""
from __future__ import annotations

from typing import Any, Dict, List

from memoria.memory.base import MemoryAsset


class WikiMemory(MemoryAsset):
    name = "semantic"

    def write(self, key: str, value: Any, **meta) -> str:
        from memoria.core.model import Node, Provenance
        node = Node(
            id="wiki_" + key, label="Concept",
            properties={"name": key, "fact": value, **meta},
            provenance=Provenance(source="memory:semantic", source_type="memory"),
        )
        self.store.add_node(node)
        return node.id

    def read(self, key: str) -> Any:
        node = self.store.get_node("wiki_" + key)
        return node.properties.get("fact") if node else None

    def search(self, query: str, limit: int = 10) -> List[Any]:
        nodes = self.store.search_nodes(query, label="Concept", limit=limit)
        return [n.properties for n in nodes]

    def forget(self, key: str) -> None:
        self.store.delete_node("wiki_" + key)

    def stats(self) -> Dict[str, Any]:
        s = self.store.stats()
        return {"asset": self.name, "concepts": s.get("labels", {}).get("Concept", 0)}
