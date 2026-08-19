# -*- coding: utf-8 -*-
"""Provenance tracking: every node/edge records where it came from."""
from __future__ import annotations

from typing import Dict, List

from memoria.core.model import Graph, Provenance


class ProvenanceTracker:
    def sources(self, graph: Graph) -> Dict[str, int]:
        """Count nodes by provenance source."""
        counts: Dict[str, int] = {}
        for n in graph.nodes.values():
            key = n.provenance.source or "(unknown)"
            counts[key] = counts.get(key, 0) + 1
        return counts

    def by_type(self, graph: Graph) -> Dict[str, int]:
        counts: Dict[str, int] = {}
        for n in graph.nodes.values():
            key = n.provenance.source_type or "(unknown)"
            counts[key] = counts.get(key, 0) + 1
        return counts

    def confidence_histogram(self, graph: Graph) -> Dict[str, int]:
        buckets = {"high": 0, "medium": 0, "low": 0}
        for n in graph.nodes.values():
            c = n.provenance.confidence
            if c >= 0.8:
                buckets["high"] += 1
            elif c >= 0.5:
                buckets["medium"] += 1
            else:
                buckets["low"] += 1
        return buckets
