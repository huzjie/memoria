# -*- coding: utf-8 -*-
"""LLM provider adapters (OpenAI-compatible + Anthropic/Gemini/Ollama/mock)."""
from memoria.providers.base import LLMProvider, ProviderResult
from memoria.providers.mock import MockProvider

__all__ = ["LLMProvider", "ProviderResult", "MockProvider", "get_provider"]

_REGISTRY = {}


def register(name):
    def deco(cls):
        _REGISTRY[name] = cls
        return cls
    return deco


def get_provider(config=None, name=None):
    name = name or (config.get("providers.default", "mock") if config else "mock")
    if name == "mock":
        return MockProvider()
    if name in _REGISTRY:
        cls = _REGISTRY[name]
        return cls(config)
    # OpenAI-compatible generic
    from memoria.providers.openai import OpenAIProvider
    return OpenAIProvider(config, model=name)
