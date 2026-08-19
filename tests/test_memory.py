# -*- coding: utf-8 -*-
def test_memory_hub_write_read(hub):
    hub.write("semantic", "graph", "A structure of nodes and edges")
    assert hub.read("semantic", "graph") == "A structure of nodes and edges"


def test_memory_hub_recall(hub):
    hub.write("semantic", "knowledge graph", "A graph of entities")
    hub.write("episodic", "t1", "We use knowledge graphs")
    out = hub.recall_all("graph")
    assert any(len(v) >= 1 for v in out.values())


def test_memory_stats(hub):
    hub.write("procedural", "onboard", ["a", "b"])
    stats = hub.stats()
    assert "procedural" in stats


def test_skill_roundtrip(hub):
    steps = ["ingest", "extract", "query"]
    hub.write("procedural", "pipeline", steps)
    assert hub.read("procedural", "pipeline") == steps
