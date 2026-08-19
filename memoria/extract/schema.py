# -*- coding: utf-8 -*-
"""Shared extraction result schema and canonical relation types."""

RELATION_TYPES = [
    "MENTIONS",        # entity mentions another entity
    "DEPENDS_ON",      # artifact/code depends on another
    "AUTHORED_BY",     # artifact authored by a person
    "PART_OF",         # membership / containment
    "RELATED_TO",      # generic association
    "CAUSES",          # causal relation
    "IMPLEMENTS",      # code implements a concept
    "REFERENCES",      # document references a source
    "DECIDED",         # a decision was made
    "SUPERSEDES",      # newer replaces older
]

ENTITY_LABELS = [
    "Person", "Organization", "Concept", "Technology",
    "Document", "CodeSymbol", "Decision", "Event", "Location", "Product",
]


class ExtractionResult:
    """Triples extracted from a chunk of text, with provenance."""

    def __init__(self):
        self.entities = []   # list of (name, label)
        self.relations = []  # list of (subject, relation, object)
