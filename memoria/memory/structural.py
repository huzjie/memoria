# -*- coding: utf-8 -*-
"""Code-Graph: structural memory of code symbols and dependencies."""
from __future__ import annotations

from typing import Any, Dict, List

from memoria.memory.base import MemoryAsset


class CodeGraphMemory(MemoryAsset):
    name = "structural"

    def write(self, key: str, value: Any, **meta) -> str:
        from memoria.core.model import Node, Provenance
        node = Node(
            id="code_" + key, label="CodeSymbol",
            properties={"name": key, "detail": value, **meta},
            provenance=Provenance(source="memory:structural", source_type="memory"),
        )
        self.store.add_node(node)
        return node.id

    def read(self, key: str) -> Any:
        node = self.store.get_node("code_" + key)
        return node.properties.get("detail") if node else None

    def search(self, query: str, limit: int = 10) -> List[Any]:
        nodes = self.store.search_nodes(query, label="CodeSymbol", limit=limit)
        return [n.properties for n in nodes]

    def forget(self, key: str) -> None:
        self.store.delete_node("code_" + key)

    def stats(self) -> Dict[str, Any]:
        s = self.store.stats()
        return {"asset": self.name, "symbols": s.get("labels", {}).get("CodeSymbol", 0)}
