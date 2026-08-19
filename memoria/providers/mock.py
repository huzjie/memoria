# -*- coding: utf-8 -*-
"""Deterministic mock provider for offline development and tests."""
from __future__ import annotations

from typing import List

from memoria.providers.base import LLMProvider, ProviderResult


class MockProvider(LLMProvider):
    name = "mock"

    def complete(self, prompt: str, **kwargs) -> str:
        return self._answer(prompt)

    def chat(self, messages: List[dict], **kwargs) -> str:
        last = messages[-1]["content"] if messages else ""
        return self._answer(str(last))

    @staticmethod
    def _answer(prompt: str) -> str:
        if "Extract named entities" in prompt:
            return (
                '{"entities": ['
                '{"name": "Retrieval Augmented Generation", "label": "Concept"},'
                '{"name": "Neo4j", "label": "Technology"},'
                '{"name": "FastAPI", "label": "Technology"}'
                '], "relations": ['
                '{"subject": "Retrieval Augmented Generation", "relation": "MENTIONS", "object": "Neo4j"}'
                ']}'
            )
        if "summarize" in prompt.lower() or "总结" in prompt:
            return "这是一段由 mock provider 生成的摘要，用于离线测试。"
        return "mock response"
