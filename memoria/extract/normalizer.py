# -*- coding: utf-8 -*-
"""Entity normalization: case folding, alias merging, canonical ids."""
from __future__ import annotations

import re
from typing import Dict, List

from memoria.core.ids import normalize_entity_id

_STOP = {
    "the", "a", "an", "of", "and", "or", "in", "on", "at", "to", "for",
    "with", "by", "is", "are", "was", "were", "this", "that", "it",
}

_KNOWN_ALIASES = {
    "llm": "large language model",
    "rag": "retrieval augmented generation",
    "ai": "artificial intelligence",
    "ml": "machine learning",
    "dl": "deep learning",
}


def normalize_entity(name: str) -> str:
    """Return a canonical, stable key for an entity name."""
    key = name.strip().lower()
    key = re.sub(r"[\s]+", " ", key)
    if key in _KNOWN_ALIASES:
        key = _KNOWN_ALIASES[key]
    return key


def canonical_id(name: str, label: str = "") -> str:
    """Build a stable node id from name + optional label."""
    key = normalize_entity(name)
    return normalize_entity_id((label + "_" + key) if label else key)


def strip_stopwords(text: str) -> List[str]:
    return [w for w in text.lower().split() if w not in _STOP]
