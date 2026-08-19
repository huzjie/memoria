# -*- coding: utf-8 -*-
"""Explain a relation: why are two nodes connected?"""
from __future__ import annotations

from typing import Dict, List

from memoria.graph.base import GraphStore


def explain_relation(store: GraphStore, source: str, target: str) -> Dict:
    """Find paths (edges) connecting two nodes, with provenance."""
    paths = []
    for e in store.get_edges():
        if e.source == source and e.target == target:
            paths.append({
                "type": e.type,
                "source": e.provenance.source,
                "confidence": e.provenance.confidence,
            })
    return {
        "source": source,
        "target": target,
        "path_count": len(paths),
        "paths": paths,
    }
