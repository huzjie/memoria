# -*- coding: utf-8 -*-
from memoria.core.model import Node
from memoria.query.executor import QueryExecutor
from memoria.query.parser import parse_query


def test_parse_search():
    ast = parse_query('SEARCH "graph"')
    assert ast["op"] == "search" and ast["keyword"] == "graph"


def test_parse_match():
    ast = parse_query("MATCH (n:Concept) RETURN n")
    assert ast["op"] == "match"
    assert "Concept" in ast["labels"]


def test_executor_search(store):
    store.add_node(Node(id="n1", label="Concept", properties={"name": "knowledge graph"}))
    res = QueryExecutor(store).run('SEARCH "graph"')
    assert res["count"] >= 1
