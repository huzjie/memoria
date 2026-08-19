# -*- coding: utf-8 -*-
"""Inverted index for keyword search over node labels and properties."""
from __future__ import annotations

import re
from collections import defaultdict
from typing import Any, Dict, Iterable, List, Optional, Set

from memoria.core.model import Node

_WORD = re.compile(r"[\w\u4e00-\u9fff]+")


def tokenize(text: str) -> List[str]:
    """Split into lowercase word tokens (ASCII + CJK runs)."""
    return [t.lower() for t in _WORD.findall(text or "")]


class InvertedIndex:
    def __init__(self):
        self._postings: Dict[str, Set[str]] = defaultdict(set)
        self._fields: Dict[str, str] = {}

    def index_node(self, node: Node) -> None:
        self.remove_node(node.id)
        blob = " ".join([node.id, node.label] + [str(v) for v in node.properties.values()])
        self._fields[node.id] = blob
        for tok in tokenize(blob):
            self._postings[tok].add(node.id)

    def remove_node(self, node_id: str) -> None:
        old = self._fields.pop(node_id, None)
        if old is None:
            return
        for tok in tokenize(old):
            s = self._postings.get(tok)
            if s is not None:
                s.discard(node_id)
                if not s:
                    self._postings.pop(tok, None)

    def search(self, query: str, limit: int = 20) -> List[str]:
        terms = tokenize(query)
        if not terms:
            return []
        scores: Dict[str, float] = defaultdict(float)
        for t in terms:
            for nid in self._postings.get(t, ()):
                scores[nid] += 1.0
        ranked = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
        return [nid for nid, _ in ranked[:limit]]

    def __len__(self) -> int:
        return len(self._postings)
