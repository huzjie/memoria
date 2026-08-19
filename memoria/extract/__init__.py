# -*- coding: utf-8 -*-
"""Entity/relation extraction from raw text into graph structures."""
from memoria.extract.rules import RuleExtractor
from memoria.extract.normalizer import normalize_entity

__all__ = ["RuleExtractor", "normalize_entity"]


def get_extractor(config):
    engine = config.get("extraction.engine", "rules")
    if engine == "rules":
        return RuleExtractor(config)
    if engine == "llm":
        from memoria.extract.llm import LLMExtractor
        return LLMExtractor(config)
    raise ValueError("unknown extraction engine: " + str(engine))
