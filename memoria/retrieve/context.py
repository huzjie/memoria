# -*- coding: utf-8 -*-
"""Context assembly: build an agent-ready context block from retrieval."""
from __future__ import annotations

from typing import Any, Dict, List, Optional

from memoria.graph.base import GraphStore
from memoria.retrieve.hybrid import HybridRetriever


class ContextAssembler:
    def __init__(self, store: GraphStore, max_depth: int = 3, top_k: int = 10):
        self.store = store
        self.retriever = HybridRetriever(store, max_depth)
        self.top_k = top_k

    def build(self, query: str, top_k: Optional[int] = None) -> Dict[str, Any]:
        top_k = top_k or self.top_k
        results = self.retriever.search(query, top_k=top_k)
        nodes = [r["node"] for r in results]

        # expand neighbourhood for richer context
        seed_ids = [n.id for n in nodes]
        dist = self.retriever.graph.expand(seed_ids, depth=1)

        context_nodes = []
        for nid in dist:
            node = self.store.get_node(nid)
            if node:
                context_nodes.append(node)

        lines = []
        for n in context_nodes:
            name = n.properties.get("name") or n.properties.get("content") or n.id
            lines.append("[%s] %s" % (n.label, name))
        context_text = "\n".join(lines)

        return {
            "query": query,
            "top_matches": [{"id": n.id, "label": n.label, "properties": n.properties} for n in nodes],
            "context": context_text,
            "node_count": len(context_nodes),
        }
