# -*- coding: utf-8 -*-
"""LLM provider base."""
from __future__ import annotations

import time
from dataclasses import dataclass
from typing import Any, Dict, Optional


@dataclass
class ProviderResult:
    text: str
    model: str = ""
    usage: Dict[str, int] = None
    latency_ms: float = 0.0

    def __post_init__(self):
        if self.usage is None:
            self.usage = {}


class LLMProvider:
    name = "base"

    def __init__(self, config=None, **kwargs):
        self.config = config

    def complete(self, prompt: str, **kwargs) -> str:
        raise NotImplementedError

    def chat(self, messages, **kwargs) -> str:
        raise NotImplementedError

    def _timed(self, fn, *args, **kwargs):
        t0 = time.time()
        text = fn(*args, **kwargs)
        return text, (time.time() - t0) * 1000.0
