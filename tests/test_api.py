# -*- coding: utf-8 -*-
from fastapi.testclient import TestClient

from memoria.api.app import create_app


def test_health():
    client = TestClient(create_app())
    assert client.get("/healthz").json()["status"] == "ok"


def test_node_flow():
    client = TestClient(create_app())
    r = client.post("/nodes", json={"id": "n1", "label": "Concept", "properties": {"name": "graph"}})
    assert r.status_code == 200
    assert client.get("/nodes/n1").json()["id"] == "n1"


def test_memory_flow():
    client = TestClient(create_app())
    client.post("/memory/write", json={"asset": "semantic", "key": "g", "value": "graph", "meta": {}})
    r = client.get("/memory/read", params={"asset": "semantic", "key": "g"})
    assert r.json()["value"] == "graph"


def test_ingest_chat():
    client = TestClient(create_app())
    r = client.post("/ingest", json={"kind": "chat", "payload": [{"role": "user", "content": "Neo4j"}]})
    assert r.status_code == 200
    assert r.json()["ingested_nodes"] >= 1


def test_query_and_context():
    client = TestClient(create_app())
    client.post("/nodes", json={"id": "n1", "label": "Concept", "properties": {"name": "neo4j graph"}})
    r = client.post("/query/search", json={"query": "graph", "limit": 10})
    assert r.json()["count"] >= 1
    c = client.post("/query/context", json={"query": "graph", "top_k": 5})
    assert c.json()["node_count"] >= 1


def test_account():
    client = TestClient(create_app())
    client.post("/nodes", json={"id": "n1", "label": "Concept"})
    r = client.get("/account/trace/n1")
    assert r.json()["found"] is True
