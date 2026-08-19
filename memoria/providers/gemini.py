# -*- coding: utf-8 -*-
"""Google Gemini provider."""
from __future__ import annotations

import json
import os
import urllib.request
from typing import List

from memoria.providers.base import LLMProvider


class GeminiProvider(LLMProvider):
    name = "gemini"

    def __init__(self, config=None):
        super().__init__(config)
        self.model = config.get("providers.model", "gemini-2.0-flash") if config else "gemini-2.0-flash"
        self.api_key = os.environ.get("GEMINI_API_KEY", "")

    def _call(self, prompt: str) -> str:
        if not self.api_key:
            raise RuntimeError("GEMINI_API_KEY not set")
        url = "https://generativelanguage.googleapis.com/v1beta/models/%s:generateContent?key=%s" % (self.model, self.api_key)
        payload = {"contents": [{"parts": [{"text": prompt}]}]}
        req = urllib.request.Request(url, data=json.dumps(payload).encode("utf-8"), method="POST",
                                     headers={"Content-Type": "application/json"})
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return data["candidates"][0]["content"]["parts"][0]["text"]

    def complete(self, prompt: str, **kwargs) -> str:
        return self._call(prompt)

    def chat(self, messages: List[dict], **kwargs) -> str:
        text = "\n".join("%s: %s" % (m.get("role", "?"), m.get("content", "")) for m in messages)
        return self._call(text)
