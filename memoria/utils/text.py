# -*- coding: utf-8 -*-
"""Text helpers."""
from __future__ import annotations

import re
from typing import List


def clean_text(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def truncate(text: str, max_len: int = 200) -> str:
    text = clean_text(text)
    return text if len(text) <= max_len else text[: max_len - 1] + "..."


def chunk_text(text: str, size: int = 1000, overlap: int = 100) -> List[str]:
    text = text or ""
    if len(text) <= size:
        return [text] if text else []
    chunks = []
    i = 0
    while i < len(text):
        chunks.append(text[i : i + size])
        i += size - overlap
    return chunks
