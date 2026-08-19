# -*- coding: utf-8 -*-
"""Anthropic Claude provider (Messages API)."""
from __future__ import annotations

import json
import os
import urllib.request
from typing import List

from memoria.providers.base import LLMProvider


class AnthropicProvider(LLMProvider):
    name = "anthropic"

    def __init__(self, config=None):
        super().__init__(config)
        self.model = config.get("providers.model", "claude-3-5-sonnet-latest") if config else "claude-3-5-sonnet-latest"
        self.api_key = os.environ.get("ANTHROPIC_API_KEY", "")

    def _call(self, messages: List[dict], **kwargs) -> str:
        if not self.api_key:
            raise RuntimeError("ANTHROPIC_API_KEY not set")
        payload = {"model": self.model, "max_tokens": 1024, "messages": messages, **kwargs}
        req = urllib.request.Request(
            "https://api.anthropic.com/v1/messages",
            data=json.dumps(payload).encode("utf-8"),
            method="POST",
            headers={
                "x-api-key": self.api_key,
                "anthropic-version": "2023-06-01",
                "Content-Type": "application/json",
            },
        )
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return data["content"][0]["text"]

    def complete(self, prompt: str, **kwargs) -> str:
        return self._call([{"role": "user", "content": prompt}], **kwargs)

    def chat(self, messages: List[dict], **kwargs) -> str:
        return self._call(messages, **kwargs)
