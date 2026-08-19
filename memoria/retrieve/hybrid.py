# -*- coding: utf-8 -*-
"""Hybrid retrieval: fuse graph + vector + keyword scores (reciprocal rank)."""
from __future__ import annotations

from typing import Any, Dict, List, Optional

from memoria.graph.base import GraphStore
from memoria.retrieve.graph import GraphRetriever
from memoria.retrieve.vector import VectorRetriever


def reciprocal_rank_fusion(ranked_lists: List[List[str]], k: float = 60.0) -> List:
    """Combine multiple ranked node-id lists via RRF."""
    scores: Dict[str, float] = {}
    for lst in ranked_lists:
        for rank, nid in enumerate(lst):
            scores[nid] = scores.get(nid, 0.0) + 1.0 / (k + rank + 1)
    ranked = sorted(scores.items(), key=lambda kv: -kv[1])
    return ranked


class HybridRetriever:
    def __init__(self, store: GraphStore, max_depth: int = 3):
        self.store = store
        self.graph = GraphRetriever(store, max_depth)
        self.vector = VectorRetriever(store)

    def search(self, query: str, top_k: int = 10, label: Optional[str] = None) -> List:
        keyword_ids = [n.id for n in self.store.search_nodes(query, label=label, limit=top_k)]
        vector_ids = [n.id for s, n in self.vector.search(query, top_k=top_k, label=label)]
        fused = reciprocal_rank_fusion([keyword_ids, vector_ids])
        out = []
        for nid, score in fused:
            node = self.store.get_node(nid)
            if node is None:
                continue
            out.append({"node": node, "score": round(score, 4)})
            if len(out) >= top_k:
                break
        return out
