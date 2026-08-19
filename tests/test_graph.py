# -*- coding: utf-8 -*-
from memoria.core.model import Node, Edge
from memoria.graph.memory import InMemoryGraph
from memoria.graph.index import InvertedIndex


def test_memory_store(store):
    store.add_node(Node(id="n1", label="Concept", properties={"name": "neo4j graph"}))
    assert store.get_node("n1").label == "Concept"
    store.add_edge(Edge(source="n1", target="n2", type="MENTIONS"))
    assert len(store.get_edges("n1")) == 1
    stats = store.stats()
    assert stats["nodes"] >= 1


def test_search_nodes(store):
    store.add_node(Node(id="n1", label="Concept", properties={"name": "knowledge graph"}))
    store.add_node(Node(id="n2", label="Concept", properties={"name": "unrelated"}))
    hits = store.search_nodes("graph")
    assert any(n.id == "n1" for n in hits)


def test_inverted_index():
    idx = InvertedIndex()
    idx.index_node(Node(id="a", label="Concept", properties={"name": "neo4j graph"}))
    idx.index_node(Node(id="b", label="Concept", properties={"name": "banana"}))
    assert "a" in idx.search("neo4j")
    idx.remove_node("a")
    assert "a" not in idx.search("neo4j")


def test_sqlite_store(tmp_path):
    from memoria.graph.sqlite import SQLiteGraph
    s = SQLiteGraph(str(tmp_path / "t.db"))
    s.add_node(Node(id="n1", label="X", properties={"k": "v"}))
    assert s.get_node("n1").properties["k"] == "v"
    s.add_edge(Edge(source="n1", target="n2", type="R"))
    assert len(s.get_edges("n1")) == 1
    s.close()
