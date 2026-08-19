# -*- coding: utf-8 -*-
import pytest

from memoria.core.model import Node, Edge, Graph, Provenance
from memoria.core.ids import new_id, new_ulid
from memoria.core.config import load_config, Config
from memoria.core.errors import QueryError


def test_node_edge_roundtrip():
    n = Node(id="n1", label="Concept", properties={"name": "graph"})
    assert n.get("name") == "graph"
    d = n.to_dict()
    assert Node.from_dict(d).id == "n1"

    e = Edge(source="n1", target="n2", type="MENTIONS")
    assert Edge.from_dict(e.to_dict()).type == "MENTIONS"


def test_graph_bfs_and_neighbors():
    g = Graph()
    g.add_node(Node(id="a", label="X"))
    g.add_node(Node(id="b", label="X"))
    g.add_node(Node(id="c", label="X"))
    g.add_edge(Edge(source="a", target="b", type="LINK"))
    g.add_edge(Edge(source="b", target="c", type="LINK"))
    assert g.neighbors("b") == ["a", "c"]
    dist = g.bfs("a")
    assert dist["c"] == 2
    assert g.node_count == 3 and g.edge_count == 2


def test_subgraph():
    g = Graph()
    for i in range(5):
        g.add_node(Node(id=str(i), label="X"))
    g.add_edge(Edge(source="0", target="1", type="LINK"))
    g.add_edge(Edge(source="1", target="2", type="LINK"))
    sub = g.subgraph(["1"], radius=1)
    assert sub.node_count == 3


def test_ids():
    assert new_id("n").startswith("n_")
    ulid = new_ulid()
    assert len(ulid) == 26


def test_config_defaults():
    cfg = load_config()
    assert cfg.get("graph.backend") in ("memory", "sqlite", "neo4j")
    assert isinstance(cfg.get("memory.assets"), list)


def test_mini_yaml_parser():
    cfg = Config()
    parsed = load_config("config.example.yaml") if __import__("os").path.exists("config.example.yaml") else cfg
    assert parsed.get("graph.backend") is not None


def test_query_error():
    with pytest.raises(QueryError):
        from memoria.query.parser import parse_query
        parse_query("NOT A QUERY")
