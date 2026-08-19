# -*- coding: utf-8 -*-
"""Execute a parsed query against a graph store."""
from __future__ import annotations

from typing import Any, Dict, List, Optional

from memoria.graph.base import GraphStore
from memoria.query.parser import parse_query
from memoria.core.errors import QueryError


class QueryExecutor:
    def __init__(self, store: GraphStore):
        self.store = store

    def run(self, query: str) -> Dict[str, Any]:
        ast = parse_query(query)
        op = ast["op"]
        if op == "search":
            nodes = self.store.search_nodes(ast["keyword"], limit=50)
            return {"op": op, "nodes": [n.to_dict() for n in nodes], "count": len(nodes)}
        if op == "match":
            nodes = []
            for label in ast["labels"]:
                nodes.extend(self.store.search_nodes(label, label=label if label else None, limit=50))
            # dedupe
            seen = set()
            out = []
            for n in nodes:
                if n.id not in seen:
                    seen.add(n.id)
                    out.append(n.to_dict())
            return {"op": op, "nodes": out, "count": len(out), "relation": ast["relation"]}
        raise QueryError("unknown op: " + op)
