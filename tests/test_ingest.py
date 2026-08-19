# -*- coding: utf-8 -*-
from pathlib import Path

from memoria.ingest.chat import ChatIngestor
from memoria.ingest.document import DocumentIngestor
from memoria.ingest.code import CodeIngestor
from memoria.ingest.registry import IngestorRegistry


def test_chat_ingest():
    g = ChatIngestor().ingest([{"role": "user", "content": "We use Neo4j"}], session_id="s1")
    assert g.node_count >= 2


def test_document_ingest(tmp_path):
    p = tmp_path / "d.md"
    p.write_text("# Title\nWe use Neo4j and FastAPI.\n", encoding="utf-8")
    g = DocumentIngestor().ingest(str(p))
    assert g.node_count >= 1


def test_code_ingest(tmp_path):
    p = tmp_path / "m.py"
    p.write_text("import os\n\ndef foo():\n    return 1\n", encoding="utf-8")
    g = CodeIngestor().ingest(str(p))
    assert any(n.properties.get("name") == "foo" for n in g.nodes.values())


def test_registry_routing():
    reg = IngestorRegistry()
    assert reg.find([{"role": "user", "content": "x"}]).kind == "chat"
    assert "chat" in reg.kinds()
