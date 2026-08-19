# -*- coding: utf-8 -*-
"""SQLite-backed graph store (persistent, zero external deps)."""
from __future__ import annotations

import json
import sqlite3
from typing import Any, Dict, List, Optional

from memoria.core.model import Node, Edge, Graph
from memoria.graph.base import GraphStore
from memoria.graph.index import InvertedIndex

_SCHEMA = """
CREATE TABLE IF NOT EXISTS nodes (
    id TEXT PRIMARY KEY,
    label TEXT NOT NULL,
    properties TEXT NOT NULL,
    provenance TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS edges (
    source TEXT NOT NULL,
    target TEXT NOT NULL,
    type TEXT NOT NULL,
    properties TEXT NOT NULL,
    provenance TEXT NOT NULL,
    weight REAL NOT NULL DEFAULT 1.0
);
CREATE INDEX IF NOT EXISTS idx_edges_source ON edges(source);
CREATE INDEX IF NOT EXISTS idx_edges_target ON edges(target);
"""


class SQLiteGraph(GraphStore):
    backend = "sqlite"

    def __init__(self, path: str = "memoria.db"):
        self.path = path
        self.conn = sqlite3.connect(path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        self.conn.executescript(_SCHEMA)
        self.conn.commit()

    def add_node(self, node: Node) -> None:
        self.conn.execute(
            "INSERT OR REPLACE INTO nodes (id, label, properties, provenance) VALUES (?,?,?,?)",
            (node.id, node.label, json.dumps(node.properties), json.dumps(node.provenance.to_dict())),
        )
        self.conn.commit()

    def get_node(self, node_id: str) -> Optional[Node]:
        row = self.conn.execute("SELECT * FROM nodes WHERE id=?", (node_id,)).fetchone()
        if row is None:
            return None
        from memoria.core.model import Provenance
        return Node(
            id=row["id"], label=row["label"],
            properties=json.loads(row["properties"]),
            provenance=Provenance.from_dict(json.loads(row["provenance"])),
        )

    def delete_node(self, node_id: str) -> None:
        self.conn.execute("DELETE FROM nodes WHERE id=?", (node_id,))
        self.conn.execute("DELETE FROM edges WHERE source=? OR target=?", (node_id, node_id))
        self.conn.commit()

    def add_edge(self, edge: Edge) -> None:
        self.conn.execute(
            "INSERT INTO edges (source, target, type, properties, provenance, weight) VALUES (?,?,?,?,?,?)",
            (edge.source, edge.target, edge.type, json.dumps(edge.properties),
             json.dumps(edge.provenance.to_dict()), edge.weight),
        )
        self.conn.commit()

    def get_edges(self, node_id: Optional[str] = None) -> List[Edge]:
        from memoria.core.model import Provenance
        if node_id is None:
            rows = self.conn.execute("SELECT * FROM edges").fetchall()
        else:
            rows = self.conn.execute(
                "SELECT * FROM edges WHERE source=? OR target=?", (node_id, node_id)
            ).fetchall()
        return [
            Edge(
                source=r["source"], target=r["target"], type=r["type"],
                properties=json.loads(r["properties"]),
                provenance=Provenance.from_dict(json.loads(r["provenance"])),
                weight=r["weight"],
            )
            for r in rows
        ]

    def delete_edge(self, source: str, target: str, type: str) -> None:
        self.conn.execute(
            "DELETE FROM edges WHERE source=? AND target=? AND type=?",
            (source, target, type),
        )
        self.conn.commit()

    def export_graph(self) -> Graph:
        g = Graph()
        rows = self.conn.execute("SELECT * FROM nodes").fetchall()
        from memoria.core.model import Provenance
        for r in rows:
            g.add_node(Node(
                id=r["id"], label=r["label"], properties=json.loads(r["properties"]),
                provenance=Provenance.from_dict(json.loads(r["provenance"])),
            ))
        for e in self.get_edges():
            g.add_edge(e)
        return g

    def clear(self) -> None:
        self.conn.execute("DELETE FROM nodes")
        self.conn.execute("DELETE FROM edges")
        self.conn.commit()

    def search_nodes(self, query: str, label: Optional[str] = None, limit: int = 20) -> List[Node]:
        like = "%" + query + "%"
        if label:
            rows = self.conn.execute(
                "SELECT * FROM nodes WHERE label=? AND (id LIKE ? OR properties LIKE ?) LIMIT ?",
                (label, like, like, limit),
            ).fetchall()
        else:
            rows = self.conn.execute(
                "SELECT * FROM nodes WHERE id LIKE ? OR properties LIKE ? LIMIT ?",
                (like, like, limit),
            ).fetchall()
        from memoria.core.model import Provenance
        return [
            Node(id=r["id"], label=r["label"], properties=json.loads(r["properties"]),
                 provenance=Provenance.from_dict(json.loads(r["provenance"])))
            for r in rows
        ]

    def neighbors(self, node_id: str) -> List[str]:
        rows = self.conn.execute(
            "SELECT source, target FROM edges WHERE source=? OR target=?", (node_id, node_id)
        ).fetchall()
        out = set()
        for r in rows:
            if r["source"] != node_id:
                out.add(r["source"])
            if r["target"] != node_id:
                out.add(r["target"])
        return sorted(out)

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
        n = self.conn.execute("SELECT COUNT(*) c FROM nodes").fetchone()["c"]
        e = self.conn.execute("SELECT COUNT(*) c FROM edges").fetchone()["c"]
        return {"backend": self.backend, "nodes": n, "edges": e, "path": self.path}

    def close(self) -> None:
        self.conn.close()
