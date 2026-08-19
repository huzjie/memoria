# -*- coding: utf-8 -*-
"""Deterministic, dependency-free entity/relation extraction.

Uses regex + dictionaries to pull out named entities (people, orgs,
technologies, code symbols) and simple relations without any LLM call.
"""
from __future__ import annotations

import re
from typing import Dict, List, Optional

from memoria.core.model import Node, Edge, Provenance
from memoria.extract.schema import RELATION_TYPES
from memoria.extract.normalizer import normalize_entity, canonical_id

_EMAIL = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
_URL = re.compile(r"https?://[^\s)]+")
_HASHTAG = re.compile(r"#[\w-]+")
_AT = re.compile(r"@[\w.-]+")
_CODE_SYMBOL = re.compile(r"\b([A-Za-z_][A-Za-z0-9_]*)\s*\(")
_TECH = re.compile(
    r"\b(Python|JavaScript|TypeScript|Rust|Go|Java|Kotlin|Swift|C\+\+|C#|SQL|"
    r"React|Vue|Angular|Node\.js|FastAPI|Django|Flask|Kubernetes|Docker|Terraform|"
    r"PostgreSQL|MySQL|MongoDB|Redis|Neo4j|Kafka|LangChain|LlamaIndex|PyTorch|"
    r"TensorFlow|Transformer|GPT|LLM|RAG|GraphQL|gRPC|WebAssembly)\b"
)
_ORG_SUFFIX = re.compile(r"\b([A-Z][A-Za-z0-9&.\-]*(?:\s+[A-Z][A-Za-z0-9&.\-]*){0,3})\s+(Inc|LLC|Ltd|Corp|Corporation|公司|集团|实验室|Labs|AI)\b")
_PERSON = re.compile(r"\b([A-Z][a-z]+)\s+([A-Z][a-z]+)\b")


class RuleExtractor:
    """Extract entities and relations using deterministic rules."""

    def __init__(self, config=None):
        self.config = config

    def extract(self, text: str, source_type: str = "text", source_id: str = "") -> List:
        """Return a list of (Node, [Edge]) tuples discovered in text."""
        prov = Provenance(source=source_id, source_type=source_type)
        entities: Dict[str, Node] = {}
        relations: List[Edge] = []

        def _add_entity(name: str, label: str, props: Optional[Dict] = None):
            key = normalize_entity(name)
            if not key or len(key) < 2:
                return None
            nid = canonical_id(name, label)
            if nid not in entities:
                entities[nid] = Node(
                    id=nid, label=label,
                    properties={"name": name.strip(), **(props or {})},
                    provenance=prov,
                )
            return entities[nid]

        for m in _EMAIL.finditer(text):
            _add_entity(m.group(0), "Person", {"email": m.group(0)})
        for m in _URL.finditer(text):
            _add_entity(m.group(0), "Document", {"url": m.group(0)})
        for m in _HASHTAG.finditer(text):
            _add_entity(m.group(0)[1:], "Concept")
        for m in _AT.finditer(text):
            _add_entity(m.group(0)[1:], "Person")
        for m in _TECH.finditer(text):
            _add_entity(m.group(0), "Technology")
        for m in _CODE_SYMBOL.finditer(text):
            _add_entity(m.group(1), "CodeSymbol")

        # Relations: consecutive "A MENTIONS B" via co-occurrence within a sentence.
        sentences = re.split(r"(?<=[.!?。！？])\s+", text)
        for sent in sentences:
            sent_entities = []
            for m in _TECH.finditer(sent):
                sent_entities.append(canonical_id(m.group(0), "Technology"))
            for m in _PERSON.finditer(sent):
                sent_entities.append(canonical_id(m.group(0), "Person"))
            for m in _ORG_SUFFIX.finditer(sent):
                sent_entities.append(canonical_id(m.group(1), "Organization"))
            sent_entities = list(dict.fromkeys(sent_entities))
            for i in range(len(sent_entities)):
                for j in range(i + 1, len(sent_entities)):
                    relations.append(Edge(
                        source=sent_entities[i], target=sent_entities[j],
                        type="MENTIONS", provenance=prov,
                    ))

        return [(n, []) for n in entities.values()], relations

    def extract_entities(self, text: str, source_type: str = "text", source_id: str = "") -> List[Node]:
        nodes, _ = self.extract(text, source_type, source_id)
        return [n for n, _ in nodes]
