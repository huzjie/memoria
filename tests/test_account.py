# -*- coding: utf-8 -*-
from memoria.core.model import Node, Provenance
from memoria.account.trace import TraceEngine
from memoria.account.provenance import ProvenanceTracker
from memoria.account.audit import AuditLog
from memoria.account.explain import explain_relation


def test_trace(store):
    store.add_node(Node(id="n1", label="Concept",
                        provenance=Provenance(source="doc:a", source_type="document")))
    t = TraceEngine(store).trace("n1")
    assert t["found"] is True
    assert "doc:a" in t["sources"]


def test_provenance_tracker(store):
    store.add_node(Node(id="n1", label="X", provenance=Provenance(source="s1", source_type="chat")))
    pt = ProvenanceTracker()
    assert pt.sources(store.export_graph())["s1"] >= 1


def test_audit_log(tmp_path):
    log = AuditLog(str(tmp_path / "audit.jsonl"))
    log.record("test", {"a": 1})
    assert len(log.read()) == 1


def test_explain(store):
    from memoria.core.model import Edge
    store.add_node(Node(id="a", label="X"))
    store.add_node(Node(id="b", label="X"))
    store.add_edge(Edge(source="a", target="b", type="MENTIONS"))
    r = explain_relation(store, "a", "b")
    assert r["path_count"] >= 1
