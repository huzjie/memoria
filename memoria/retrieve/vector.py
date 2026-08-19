# -*- coding: utf-8 -*-
"""Vector similarity retrieval over node text."""
from __future__ import annotations

from typing import List, Optional

from memoria.core.model import Node
from memoria.graph.base import GraphStore
from memoria.vector.local import LocalEmbedder, cosine_similarity


def _node_text(node: Node) -> str:
    parts = [node.id, node.label]
    parts += [str(v) for v in node.properties.values()]
    return " ".join(parts)


class VectorRetriever:
    def __init__(self, store: GraphStore, embedder=None):
        self.store = store
        self.embedder = embedder or LocalEmbedder()

    def search(self, query: str, top_k: int = 10, label: Optional[str] = None) -> List:
        qv = self.embedder.embed(query)
        scored = []
        for node in self.store.export_graph().nodes.values():
            if label and node.label != label:
                continue
            sim = cosine_similarity(qv, self.embedder.embed(_node_text(node)))
            scored.append((sim, node))
        scored.sort(key=lambda x: -x[0])
        return scored[:top_k]
