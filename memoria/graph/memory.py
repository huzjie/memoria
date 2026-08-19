# -*- coding: utf-8 -*-
"""In-memory graph store backed by :class:`memoria.core.model.Graph`."""
from __future__ import annotations

from typing import Any, Dict, List, Optional

from memoria.core.model import Node, Edge, Graph
from memoria.graph.base import GraphStore
from memoria.graph.index import InvertedIndex


class InMemoryGraph(GraphStore):
    backend = "memory"

    def __init__(self, graph: Optional[Graph] = None):
        self.graph = graph or Graph()
        self.index = InvertedIndex()

    def add_node(self, node: Node) -> None:
        self.graph.add_node(node)
        self.index.index_node(node)

    def get_node(self, node_id: str) -> Optional[Node]:
        return self.graph.nodes.get(node_id)

    def delete_node(self, node_id: str) -> None:
        if node_id in self.graph.nodes:
            self.index.remove_node(node_id)
        self.graph.remove_node(node_id)

    def add_edge(self, edge: Edge) -> None:
        self.graph.add_edge(edge)

    def get_edges(self, node_id: Optional[str] = None) -> List[Edge]:
        if node_id is None:
            return list(self.graph.edges)
        return self.graph.out_edges(node_id) + self.graph.in_edges(node_id)

    def delete_edge(self, source: str, target: str, type: str) -> None:
        keep = [
            e for e in self.graph.edges
            if not (e.source == source and e.target == target and e.type == type)
        ]
        self.graph.edges = keep
        self.graph._out = {}
        self.graph._in = {}
        for i, e in enumerate(self.graph.edges):
            self.graph._out.setdefault(e.source, []).append(i)
            self.graph._in.setdefault(e.target, []).append(i)

    def export_graph(self) -> Graph:
        return self.graph

    def clear(self) -> None:
        self.graph = Graph()
        self.index = InvertedIndex()

    def search_nodes(self, query: str, label: Optional[str] = None, limit: int = 20) -> List[Node]:
        ids = self.index.search(query, limit=limit * 2)
        out = []
        for nid in ids:
            node = self.graph.nodes.get(nid)
            if node is None:
                continue
            if label and node.label != label:
                continue
            out.append(node)
            if len(out) >= limit:
                break
        return out

    def neighbors(self, node_id: str) -> List[str]:
        return self.graph.neighbors(node_id)

    def bfs(self, start: str, max_depth: int = 3) -> Dict[str, int]:
        return self.graph.bfs(start, max_depth)

    def stats(self) -> Dict[str, Any]:
        return {
            "backend": self.backend,
            "nodes": self.graph.node_count,
            "edges": self.graph.edge_count,
            "labels": self.graph.labels(),
            "relation_types": self.graph.relation_types(),
        }
