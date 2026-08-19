# -*- coding: utf-8 -*-
from memoria.providers.mock import MockProvider
from memoria.vector.local import LocalEmbedder, cosine_similarity


def test_mock_provider():
    p = MockProvider()
    assert p.complete("hello") == "mock response"
    assert "entities" in p.complete("Extract named entities from text")


def test_local_embedder():
    e = LocalEmbedder()
    a = e.embed("neo4j graph database")
    b = e.embed("neo4j graph")
    c = e.embed("banana fruit")
    assert cosine_similarity(a, b) > cosine_similarity(a, c)
