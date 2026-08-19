# -*- coding: utf-8 -*-
"""Parse a small Cypher-like query subset into a structured AST.

Supported forms:
  MATCH (n:Label) RETURN n
  MATCH (n:Label {key: value}) RETURN n
  MATCH (n)-[r:TYPE]->(m) RETURN n, m
  SEARCH "keyword"
"""
from __future__ import annotations

import re
from typing import Dict, List

from memoria.core.errors import QueryError

_LABEL = re.compile(r"\([\w:]+(?:\s*\{[^}]*\})?\)")


def parse_query(query: str) -> Dict:
    q = query.strip()
    up = q.upper()

    if up.startswith("SEARCH"):
        m = re.search(r"[\"']([^\"']+)[\"']", q)
        if not m:
            raise QueryError("SEARCH requires a quoted keyword")
        return {"op": "search", "keyword": m.group(1)}

    if "MATCH" in up:
        nodes = _LABEL.findall(q)
        labels = [n.split(":")[-1].split("{")[0].strip() for n in nodes]
        rel_match = re.search(r"\[\s\S]*?\]-\[\s\S*?:([\w]+)", q)
        return {
            "op": "match",
            "labels": labels,
            "relation": rel_match.group(1) if rel_match else None,
            "raw": q,
        }

    raise QueryError("unsupported query: " + q)
