# -*- coding: utf-8 -*-
from memoria.extract.rules import RuleExtractor
from memoria.extract.normalizer import normalize_entity, canonical_id


def test_extract_entities():
    text = "We use Neo4j and FastAPI with Python. Contact alice@example.com."
    nodes, _ = RuleExtractor().extract(text)
    ids = {n.id for n, _ in nodes}
    assert any("neo4j" in i for i in ids)
    assert any("fastapi" in i for i in ids)


def test_extract_relations():
    text = "Neo4j and FastAPI power the platform."
    _, relations = RuleExtractor().extract(text)
    assert len(relations) >= 1


def test_normalizer():
    assert normalize_entity("LLM") == "large language model"
    assert canonical_id("Neo4j", "Technology").startswith("technology_")


def test_llm_extractor_fallback():
    from memoria.extract.llm import LLMExtractor
    ext = LLMExtractor()
    nodes, _ = ext.extract("Neo4j and Python", "text", "t1")
    assert len(nodes) >= 1
