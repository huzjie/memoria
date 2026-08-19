# -*- coding: utf-8 -*-
"""Chat Memory: episodic record of conversations, turns and events."""
from __future__ import annotations

from typing import Any, Dict, List

from memoria.memory.base import MemoryAsset


class ChatMemory(MemoryAsset):
    name = "episodic"

    def write(self, key: str, value: Any, **meta) -> str:
        from memoria.core.model import Node, Provenance
        node = Node(
            id="ep_" + key, label="Event",
            properties={"kind": "message", "content": value, **meta},
            provenance=Provenance(source="memory:episodic", source_type="memory"),
        )
        self.store.add_node(node)
        return node.id

    def read(self, key: str) -> Any:
        node = self.store.get_node("ep_" + key)
        return node.properties.get("content") if node else None

    def search(self, query: str, limit: int = 10) -> List[Any]:
        nodes = self.store.search_nodes(query, label="Event", limit=limit)
        return [n.properties for n in nodes]

    def forget(self, key: str) -> None:
        self.store.delete_node("ep_" + key)

    def stats(self) -> Dict[str, Any]:
        s = self.store.stats()
        return {"asset": self.name, "events": s.get("labels", {}).get("Event", 0)}
