# -*- coding: utf-8 -*-
"""Optional Neo4j adapter (requires the 'neo4j' driver package)."""
from __future__ import annotations

from typing import Any, Dict, List, Optional

from memoria.core.model import Node, Edge, Graph, Provenance
from memoria.graph.base import GraphStore


class Neo4jGraph(GraphStore):
    backend = "neo4j"

    def __init__(self, uri: str, user: str, password: str):
        from neo4j import GraphDatabase  # lazy import
        self._driver = GraphDatabase.driver(uri, auth=(user, password))

    def add_node(self, node: Node) -> None:
        with self._driver.session() as s:
            s.run(
                "MERGE (n:Node {id: $id}) SET n.label = $label, n += $props",
                id=node.id, label=node.label, props=node.properties,
            )

    def get_node(self, node_id: str) -> Optional[Node]:
        with self._driver.session() as s:
            rec = s.run("MATCH (n:Node {id: $id}) RETURN n", id=node_id).single()
            if rec is None:
                return None
            n = rec["n"]
            props = {k: v for k, v in dict(n).items() if k not in ("id", "label")}
            return Node(id=n["id"], label=n.get("label", "Entity"), properties=props)

    def delete_node(self, node_id: str) -> None:
        with self._driver.session() as s:
            s.run("MATCH (n:Node {id: $id}) DETACH DELETE n", id=node_id)

    def add_edge(self, edge: Edge) -> None:
        with self._driver.session() as s:
            s.run(
                "MATCH (a:Node {id: $s}), (b:Node {id: $t}) "
                "MERGE (a)-[r:" + edge.type + "]->(b) SET r += $props",
                s=edge.source, t=edge.target, props=edge.properties,
            )

    def get_edges(self, node_id: Optional[str] = None) -> List[Edge]:
        out: List[Edge] = []
        with self._driver.session() as s:
            if node_id is None:
                recs = s.run("MATCH (a)-[r]->(b) RETURN a, r, b").data()
            else:
                recs = s.run(
                    "MATCH (a:Node {id: $id})-[r]-(b) RETURN a, r, b", id=node_id
                ).data()
            for rec in recs:
                out.append(Edge(
                    source=rec["a"]["id"], target=rec["b"]["id"],
                    type=rec["r"].type,
                    properties=dict(rec["r"]),
                ))
        return out

    def delete_edge(self, source: str, target: str, type: str) -> None:
        with self._driver.session() as s:
            s.run(
                "MATCH (a:Node {id: $s})-[r:" + type + "]->(b:Node {id: $t}) DELETE r",
                s=source, t=target,
            )

    def export_graph(self) -> Graph:
        g = Graph()
        for n in self._all_nodes():
            g.add_node(n)
        for e in self.get_edges():
            g.add_edge(e)
        return g

    def _all_nodes(self) -> List[Node]:
        with self._driver.session() as s:
            recs = s.run("MATCH (n:Node) RETURN n").data()
        out = []
        for rec in recs:
            n = rec["n"]
            props = {k: v for k, v in dict(n).items() if k not in ("id", "label")}
            out.append(Node(id=n["id"], label=n.get("label", "Entity"), properties=props))
        return out

    def clear(self) -> None:
        with self._driver.session() as s:
            s.run("MATCH (n) DETACH DELETE n")

    def search_nodes(self, query: str, label: Optional[str] = None, limit: int = 20) -> List[Node]:
        with self._driver.session() as s:
            where = "WHERE toLower(n.label) CONTAINS toLower($q) OR toLower(n.id) CONTAINS toLower($q)"
            recs = s.run(
                "MATCH (n:Node) " + where + " RETURN n LIMIT $lim", q=query, lim=limit
            ).data()
        out = []
        for rec in recs:
            n = rec["n"]
            props = {k: v for k, v in dict(n).items() if k not in ("id", "label")}
            out.append(Node(id=n["id"], label=n.get("label", "Entity"), properties=props))
        return out

    def neighbors(self, node_id: str) -> List[str]:
        with self._driver.session() as s:
            recs = s.run(
                "MATCH (n:Node {id: $id})--(m:Node) RETURN DISTINCT m.id AS id", id=node_id
            ).data()
        return sorted(r["id"] for r in recs)

    def bfs(self, start: str, max_depth: int = 3) -> Dict[str, int]:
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

    def stats(self) -> Dict[str, Any]:
        return {"backend": self.backend}

    def close(self) -> None:
        self._driver.close()
