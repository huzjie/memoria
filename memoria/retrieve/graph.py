# -*- coding: utf-8 -*-
"""Graph-structure retrieval: BFS expansion + subgraph extraction."""
from __future__ import annotations

from typing import Any, Dict, List, Optional

from memoria.graph.base import GraphStore
from memoria.core.model import Node


class GraphRetriever:
    def __init__(self, store: GraphStore, max_depth: int = 3):
        self.store = store
        self.max_depth = max_depth

    def expand(self, seed_ids: List[str], depth: Optional[int] = None) -> Dict[str, int]:
        """Return node-id -> distance map from BFS over seed nodes."""
        depth = depth or self.max_depth
        dist: Dict[str, int] = {}
        for seed in seed_ids:
            if seed not in dist:
                dist[seed] = 0
            for nid, d in self.store.bfs(seed, depth).items():
                if nid not in dist or d < dist[nid]:
                    dist[nid] = d
        return dist

    def subgraph(self, seed_ids: List[str], depth: Optional[int] = None):
        """Return the induced subgraph around seeds."""
        dist = self.expand(seed_ids, depth)
        g = self.store.export_graph().subgraph(dist.keys(), radius=0)
        return g

    def neighbors(self, node_id: str) -> List[str]:
        return self.store.neighbors(node_id)
