# -*- coding: utf-8 -*-
"""High-level graph search entry point."""
from __future__ import annotations

from typing import Any, Dict, List, Optional

from memoria.graph.base import GraphStore


def search_graph(store: GraphStore, query: str, limit: int = 20, label: Optional[str] = None) -> Dict[str, Any]:
    nodes = store.search_nodes(query, label=label, limit=limit)
    return {
        "query": query,
        "count": len(nodes),
        "nodes": [n.to_dict() for n in nodes],
    }
