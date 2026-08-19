# -*- coding: utf-8 -*-
"""Abstract GraphStore interface."""
from __future__ import annotations

from typing import Any, Dict, Iterable, List, Optional

from memoria.core.model import Node, Edge, Graph


class GraphStore:
    """Persistence-agnostic graph operations used by the whole system."""

    backend = "base"

    # -- node ops ----------------------------------------------------------
    def add_node(self, node: Node) -> None:
        raise NotImplementedError

    def get_node(self, node_id: str) -> Optional[Node]:
        raise NotImplementedError

    def delete_node(self, node_id: str) -> None:
        raise NotImplementedError

    # -- edge ops ----------------------------------------------------------
    def add_edge(self, edge: Edge) -> None:
        raise NotImplementedError

    def get_edges(self, node_id: Optional[str] = None) -> List[Edge]:
        raise NotImplementedError

    def delete_edge(self, source: str, target: str, type: str) -> None:
        raise NotImplementedError

    # -- bulk --------------------------------------------------------------
    def import_graph(self, graph: Graph) -> None:
        for n in graph.nodes.values():
            self.add_node(n)
        for e in graph.edges:
            self.add_edge(e)

    def export_graph(self) -> Graph:
        raise NotImplementedError

    def clear(self) -> None:
        raise NotImplementedError

    # -- query -------------------------------------------------------------
    def search_nodes(self, query: str, label: Optional[str] = None, limit: int = 20) -> List[Node]:
        raise NotImplementedError

    def neighbors(self, node_id: str) -> List[str]:
        raise NotImplementedError

    def bfs(self, start: str, max_depth: int = 3) -> Dict[str, int]:
        raise NotImplementedError

    # -- stats -------------------------------------------------------------
    def stats(self) -> Dict[str, Any]:
        raise NotImplementedError

    def close(self) -> None:
        pass
