# -*- coding: utf-8 -*-
"""Trace a conclusion back to its source nodes (accountability)."""
from __future__ import annotations

from typing import Dict, List, Optional

from memoria.graph.base import GraphStore


class TraceEngine:
    def __init__(self, store: GraphStore):
        self.store = store

    def trace(self, node_id: str, max_depth: int = 5) -> Dict:
        """Return the provenance chain for a node by walking source edges."""
        node = self.store.get_node(node_id)
        if node is None:
            return {"node": node_id, "found": False}

        chain = []
        visited = set()
        frontier = [node_id]
        for _ in range(max_depth):
            nxt = []
            for nid in frontier:
                if nid in visited:
                    continue
                visited.add(nid)
                n = self.store.get_node(nid)
                if n is None:
                    continue
                chain.append({
                    "id": n.id,
                    "label": n.label,
                    "source": n.provenance.source,
                    "source_type": n.provenance.source_type,
                    "confidence": n.provenance.confidence,
                })
                nxt.extend(self.store.neighbors(nid))
            frontier = nxt
            if not frontier:
                break

        sources = sorted({c["source"] for c in chain if c["source"]})
        return {
            "node": node_id,
            "found": True,
            "chain_length": len(chain),
            "sources": sources,
            "chain": chain,
        }

    def provenance_of(self, node_id: str) -> Optional[Dict]:
        node = self.store.get_node(node_id)
        if node is None:
            return None
        return node.provenance.to_dict()
