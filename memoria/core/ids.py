# -*- coding: utf-8 -*-
"""Stable, collision-resistant id generation (stdlib only)."""
from __future__ import annotations

import os
import time
import uuid

# Crockford base32 alphabet (no I/L/O/U) for human-friendly ULIDs.
_ALPHABET = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"


def new_id(prefix: str = "") -> str:
    """Return a URL-safe UUID id, optionally prefixed (e.g. ``node_...``)."""
    raw = uuid.uuid4().hex
    if prefix:
        return prefix + "_" + raw
    return raw


def _encode(n: int, length: int) -> str:
    chars = []
    for _ in range(length):
        chars.append(_ALPHABET[n & 0x1F])
        n >>= 5
    return "".join(reversed(chars))


def new_ulid() -> str:
    """Return a 26-char ULID (lexicographically sortable, time-ordered)."""
    ms = int(time.time() * 1000)
    rand = int.from_bytes(os.urandom(10), "big")
    time_part = _encode(ms, 10)
    rand_part = _encode(rand, 16)
    return time_part + rand_part


def normalize_entity_id(text: str) -> str:
    """Lowercase, strip, replace non-alnum with underscore for stable ids."""
    out = []
    for ch in text.lower():
        if ch.isalnum():
            out.append(ch)
        else:
            out.append("_")
    s = "_".join(out).strip("_")
    while "__" in s:
        s = s.replace("__", "_")
    return s or "entity"
