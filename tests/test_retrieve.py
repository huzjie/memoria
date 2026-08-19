# -*- coding: utf-8 -*-
from memoria.core.model import Node
from memoria.retrieve.graph import GraphRetriever
from memoria.retrieve.hybrid import HybridRetriever, reciprocal_rank_fusion
from memoria.retrieve.context import ContextAssembler


def test_rrf():
    fused = reciprocal_rank_fusion([["a", "b"], ["b", "a"]])
    assert fused[0][0] in ("a", "b")


def test_graph_retriever(store):
    store.add_node(Node(id="a", label="X"))
    store.add_node(Node(id="b", label="X"))
    r = GraphRetriever(store)
    assert r.expand(["a"], depth=1)["a"] == 0


def test_hybrid_search(store):
    store.add_node(Node(id="n1", label="Concept", properties={"name": "neo4j graph"}))
    store.add_node(Node(id="n2", label="Concept", properties={"name": "banana"}))
    r = HybridRetriever(store)
    hits = r.search("graph", top_k=5)
    assert any(h["node"].id == "n1" for h in hits)


def test_context_assembler(store):
    store.add_node(Node(id="n1", label="Concept", properties={"name": "neo4j graph"}))
    ctx = ContextAssembler(store).build("graph", top_k=3)
    assert ctx["query"] == "graph"
    assert ctx["node_count"] >= 1
