# -*- coding: utf-8 -*-
"""Skill Memory: reusable how-to procedures and validated workflows."""
from __future__ import annotations

import json
from typing import Any, Dict, List

from memoria.memory.base import MemoryAsset


class SkillMemory(MemoryAsset):
    name = "procedural"

    def write(self, key: str, value: Any, **meta) -> str:
        from memoria.core.model import Node, Provenance
        node = Node(
            id="skill_" + key, label="Skill",
            properties={"name": key, "steps": json.dumps(value, ensure_ascii=False), **meta},
            provenance=Provenance(source="memory:procedural", source_type="memory"),
        )
        self.store.add_node(node)
        return node.id

    def read(self, key: str) -> Any:
        node = self.store.get_node("skill_" + key)
        if node is None:
            return None
        return json.loads(node.properties.get("steps", "[]"))

    def search(self, query: str, limit: int = 10) -> List[Any]:
        nodes = self.store.search_nodes(query, label="Skill", limit=limit)
        out = []
        for n in nodes:
            d = {"name": n.properties.get("name"), "steps": n.properties.get("steps")}
            out.append(d)
        return out

    def forget(self, key: str) -> None:
        self.store.delete_node("skill_" + key)

    def stats(self) -> Dict[str, Any]:
        s = self.store.stats()
        return {"asset": self.name, "skills": s.get("labels", {}).get("Skill", 0)}
