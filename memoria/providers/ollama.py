# -*- coding: utf-8 -*-
"""Local Ollama provider (http://localhost:11434)."""
from __future__ import annotations

import json
import urllib.request
from typing import List

from memoria.providers.base import LLMProvider


class OllamaProvider(LLMProvider):
    name = "ollama"

    def __init__(self, config=None):
        super().__init__(config)
        self.model = config.get("providers.model", "llama3.1") if config else "llama3.1"
        self.base_url = (config.get("providers.ollama_url", "http://localhost:11434") if config else "http://localhost:11434")

    def _call(self, prompt: str, **kwargs) -> str:
        payload = {"model": self.model, "prompt": prompt, "stream": False, **kwargs}
        req = urllib.request.Request(
            self.base_url.rstrip("/") + "/api/generate",
            data=json.dumps(payload).encode("utf-8"),
            method="POST",
            headers={"Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=300) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        return data.get("response", "")

    def complete(self, prompt: str, **kwargs) -> str:
        return self._call(prompt, **kwargs)

    def chat(self, messages: List[dict], **kwargs) -> str:
        text = "\n".join("%s: %s" % (m.get("role", "?"), m.get("content", "")) for m in messages)
        return self._call(text, **kwargs)
