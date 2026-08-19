# -*- coding: utf-8 -*-
"""Graph data model: Node, Edge, Graph, Provenance.

memoria represents all knowledge as a directed, attributed, multi-graph.
Every node and edge carries a :class:`Provenance` record so that any
retrieved conclusion can be traced back to its source (accountability).
"""
from __future__ import annotations

import json
import time
from dataclasses import dataclass, field, asdict
from typing import Any, Dict, Iterable, List, Optional


def _ts() -> str:
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())


@dataclass
class Provenance:
    """Origin of a node, edge or fact: where it came from and how sure we are."""

    source: str = ""            # human-readable origin, e.g. "chat:session-42"
    source_type: str = ""       # chat | document | code | web | inference | manual
    source_id: str = ""         # stable id of the source artifact
    confidence: float = 1.0     # 0.0 .. 1.0
    timestamp: str = field(default_factory=_ts)

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)

    @staticmethod
    def from_dict(d: Dict[str, Any]) -> "Provenance":
        return Provenance(
            source=d.get("source", ""),
            source_type=d.get("source_type", ""),
            source_id=d.get("source_id", ""),
            confidence=float(d.get("confidence", 1.0)),
            timestamp=d.get("timestamp", ""),
        )


@dataclass
class Node:
    """A vertex in the knowledge graph: an entity, concept, fact or artifact."""

    id: str
    label: str                              # node category, e.g. "Person", "Concept"
    properties: Dict[str, Any] = field(default_factory=dict)
    provenance: Provenance = field(default_factory=Provenance)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "label": self.label,
            "properties": self.properties,
            "provenance": self.provenance.to_dict(),
        }

    @staticmethod
    def from_dict(d: Dict[str, Any]) -> "Node":
        return Node(
            id=d["id"],
            label=d.get("label", "Entity"),
            properties=d.get("properties", {}),
            provenance=Provenance.from_dict(d.get("provenance", {})),
        )

    def get(self, key: str, default: Any = None) -> Any:
        return self.properties.get(key, default)


@dataclass
class Edge:
    """A directed relationship between two nodes."""

    source: str
    target: str
    type: str                               # relationship type, e.g. "MENTIONS"
    properties: Dict[str, Any] = field(default_factory=dict)
    provenance: Provenance = field(default_factory=Provenance)
    weight: float = 1.0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "source": self.source,
            "target": self.target,
            "type": self.type,
            "properties": self.properties,
            "provenance": self.provenance.to_dict(),
            "weight": self.weight,
        }

    @staticmethod
    def from_dict(d: Dict[str, Any]) -> "Edge":
        return Edge(
            source=d["source"],
            target=d["target"],
            type=d.get("type", "RELATED_TO"),
            properties=d.get("properties", {}),
            provenance=Provenance.from_dict(d.get("provenance", {})),
            weight=float(d.get("weight", 1.0)),
        )


@dataclass
class Graph:
    """In-memory attributed multi-graph with adjacency indexing."""

    nodes: Dict[str, Node] = field(default_factory=dict)
    edges: List[Edge] = field(default_factory=list)
    _out: Dict[str, List[int]] = field(default_factory=dict, repr=False)
    _in: Dict[str, List[int]] = field(default_factory=dict, repr=False)

    def __post_init__(self):
        self._out = {}
        self._in = {}
        for i, e in enumerate(self.edges):
            self._out.setdefault(e.source, []).append(i)
            self._in.setdefault(e.target, []).append(i)

    # -- mutation ----------------------------------------------------------
    def add_node(self, node: Node) -> None:
        self.nodes[node.id] = node

    def upsert_node(self, node: Node) -> None:
        """Insert or merge: merge keeps existing properties, adds new ones."""
        if node.id in self.nodes:
            old = self.nodes[node.id]
            merged = dict(old.properties)
            merged.update(node.properties)
            old.properties = merged
            if node.label and old.label == "Entity":
                old.label = node.label
        else:
            self.nodes[node.id] = node

    def add_edge(self, edge: Edge) -> None:
        i = len(self.edges)
        self.edges.append(edge)
        self._out.setdefault(edge.source, []).append(i)
        self._in.setdefault(edge.target, []).append(i)

    def remove_node(self, node_id: str) -> None:
        self.nodes.pop(node_id, None)
        keep = []
        for e in self.edges:
            if e.source == node_id or e.target == node_id:
                continue
            keep.append(e)
        self.edges = keep
        self.__post_init__()

    # -- traversal ---------------------------------------------------------
    def out_edges(self, node_id: str) -> List[Edge]:
        return [self.edges[i] for i in self._out.get(node_id, [])]

    def in_edges(self, node_id: str) -> List[Edge]:
        return [self.edges[i] for i in self._in.get(node_id, [])]

    def neighbors(self, node_id: str) -> List[str]:
        seen = set()
        for e in self.out_edges(node_id):
            seen.add(e.target)
        for e in self.in_edges(node_id):
            seen.add(e.source)
        return sorted(seen)

    def degree(self, node_id: str) -> int:
        return len(self._out.get(node_id, [])) + len(self._in.get(node_id, []))

    def bfs(self, start: str, max_depth: int = 3) -> Dict[str, int]:
        """Breadth-first distances from start, capped at max_depth."""
        dist = {start: 0}
        frontier = [start]
        for _ in range(max_depth):
            nxt = []
            for n in frontier:
                for nb in self.neighbors(n):
                    if nb not in dist:
                        dist[nb] = dist[n] + 1
                        nxt.append(nb)
            frontier = nxt
            if not frontier:
                break
        return dist

    def subgraph(self, node_ids: Iterable[str], radius: int = 1) -> "Graph":
        """Induced subgraph around a set of nodes (with neighbourhood)."""
        keep = set(node_ids)
        for _ in range(radius):
            extra = set()
            for n in keep:
                extra.update(self.neighbors(n))
            new = extra - keep
            if not new:
                break
            keep |= new
        sub = Graph()
        for nid in keep:
            if nid in self.nodes:
                sub.add_node(self.nodes[nid])
        for e in self.edges:
            if e.source in keep and e.target in keep:
                sub.add_edge(e)
        return sub

    # -- stats -------------------------------------------------------------
    @property
    def node_count(self) -> int:
        return len(self.nodes)

    @property
    def edge_count(self) -> int:
        return len(self.edges)

    def labels(self) -> Dict[str, int]:
        out: Dict[str, int] = {}
        for n in self.nodes.values():
            out[n.label] = out.get(n.label, 0) + 1
        return out

    def relation_types(self) -> Dict[str, int]:
        out: Dict[str, int] = {}
        for e in self.edges:
            out[e.type] = out.get(e.type, 0) + 1
        return out

    def to_dict(self) -> Dict[str, Any]:
        return {
            "nodes": [n.to_dict() for n in self.nodes.values()],
            "edges": [e.to_dict() for e in self.edges],
        }

    def to_json(self) -> str:
        return json.dumps(self.to_dict(), ensure_ascii=False, indent=2)

    @staticmethod
    def from_dict(d: Dict[str, Any]) -> "Graph":
        g = Graph()
        for nd in d.get("nodes", []):
            g.add_node(Node.from_dict(nd))
        for ed in d.get("edges", []):
            g.add_edge(Edge.from_dict(ed))
        return g

    @staticmethod
    def from_json(s: str) -> "Graph":
        return Graph.from_dict(json.loads(s))
