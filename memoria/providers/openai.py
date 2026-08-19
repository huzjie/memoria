# -*- coding: utf-8 -*-
"""OpenAI-compatible provider (works with any /chat/completions endpoint)."""
from __future__ import annotations

import json
import os
import urllib.request
from typing import List, Optional

from memoria.providers.base import LLMProvider, ProviderResult


class OpenAIProvider(LLMProvider):
    name = "openai"

    def __init__(self, config=None, model: Optional[str] = None):
        super().__init__(config)
        self.model = model or (config.get("providers.model", "gpt-4o-mini") if config else "gpt-4o-mini")
        self.base_url = (config.get("providers.openai_base_url", "https://api.openai.com/v1") if config else "https://api.openai.com/v1")
        self.api_key = os.environ.get("OPENAI_API_KEY", "")

    def _call(self, messages: List[dict], **kwargs) -> str:
        if not self.api_key:
            raise RuntimeError("OPENAI_API_KEY not set")
        payload = {"model": self.model, "messages": messages, **kwargs}
        req = urllib.request.Request(
            self.base_url.rstrip("/") + "/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            method="POST",
            headers={
                "Authorization": "Bearer " + self.api_key,
                "Content-Type": "application/json",
            },
        )
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return data["choices"][0]["message"]["content"]

    def complete(self, prompt: str, **kwargs) -> str:
        return self._call([{"role": "user", "content": prompt}], **kwargs)

    def chat(self, messages: List[dict], **kwargs) -> str:
        return self._call(messages, **kwargs)
