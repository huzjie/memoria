# -*- coding: utf-8 -*-
"""LLM-based extraction: fall back to a model for high-recall extraction."""
from __future__ import annotations

import json
import re
from typing import List

from memoria.core.model import Node, Edge, Provenance
from memoria.extract.normalizer import canonical_id

_PROMPT = """Extract named entities and relations from the text below.
Return strict JSON: {"entities": [{"name": "...", "label": "Person|Organization|Concept|Technology|Document|CodeSymbol|Decision|Event|Location|Product"}], "relations": [{"subject": "...", "relation": "MENTIONS|DEPENDS_ON|PART_OF|RELATED_TO|CAUSES", "object": "..."}]}
TEXT:
{text}
"""


class LLMExtractor:
    """LLM-backed extractor. Falls back to RuleExtractor on any error."""

    def __init__(self, config=None):
        self.config = config
        from memoria.extract.rules import RuleExtractor
        self.fallback = RuleExtractor(config)

    def _provider(self):
        from memoria.providers import get_provider
        return get_provider(self.config)

    def extract(self, text: str, source_type: str = "text", source_id: str = "") -> List:
        try:
            raw = self._provider().complete(_PROMPT.format(text=text[:6000]))
            data = self._parse_json(raw)
            prov = Provenance(source=source_id, source_type=source_type)
            nodes, relations = [], []
            seen = set()
            for e in data.get("entities", []):
                name = e.get("name", "").strip()
                if not name:
                    continue
                nid = canonical_id(name, e.get("label", "Entity"))
                if nid in seen:
                    continue
                seen.add(nid)
                nodes.append((Node(id=nid, label=e.get("label", "Entity"),
                                   properties={"name": name}, provenance=prov), []))
            for r in data.get("relations", []):
                sub = canonical_id(r.get("subject", ""), "Entity")
                obj = canonical_id(r.get("object", ""), "Entity")
                relations.append(Edge(source=sub, target=obj, type=r.get("relation", "RELATED_TO"),
                                      provenance=prov))
            return nodes, relations
        except Exception:
            return self.fallback.extract(text, source_type, source_id)

    @staticmethod
    def _parse_json(raw: str) -> dict:
        m = re.search(r"\{[\s\S]*\}", raw)
        if m:
            try:
                return json.loads(m.group(0))
            except json.JSONDecodeError:
                pass
        return {}
