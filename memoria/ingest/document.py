# -*- coding: utf-8 -*-
"""Document ingestor: chunk markdown/text and extract entities + hierarchy."""
from __future__ import annotations

import re
from pathlib import Path

from memoria.core.ids import new_id
from memoria.core.model import Graph, Node, Edge, Provenance
from memoria.ingest.base import Ingestor

_HEADING = re.compile(r"^(#{1,6})\s+(.+)$")


class DocumentIngestor(Ingestor):
    kind = "document"

    def can_handle(self, payload) -> bool:
        if isinstance(payload, (str, Path)):
            p = Path(payload)
            return p.suffix in (".md", ".txt", ".rst")
        return False

    def ingest(self, payload, source_id: str = "", **kwargs) -> Graph:
        path = Path(payload)
        text = path.read_text(encoding="utf-8") if isinstance(payload, (str, Path)) and Path(str(payload)).exists() else str(payload)
        if isinstance(payload, (str, Path)) and Path(str(payload)).exists():
            text = Path(payload).read_text(encoding="utf-8")
        else:
            text = str(payload)

        g = Graph()
        prov = Provenance(source="doc:" + (source_id or path.name), source_type="document")
        doc_node = Node(
            id="doc_" + (source_id or new_id("doc")), label="Document",
            properties={"name": path.name if "name" in dir(path) else source_id, "length": len(text)},
            provenance=prov,
        )
        g.add_node(doc_node)

        from memoria.extract.rules import RuleExtractor
        extractor = RuleExtractor()

        current_section = doc_node.id
        for line in text.splitlines():
            m = _HEADING.match(line)
            if m:
                level = len(m.group(1))
                title = m.group(2).strip()
                sec = Node(
                    id="sec_" + new_id("s"), label="Document",
                    properties={"kind": "section", "title": title, "level": level},
                    provenance=prov,
                )
                g.add_node(sec)
                g.add_edge(Edge(source=doc_node.id, target=sec.id, type="PART_OF", provenance=prov))
                current_section = sec.id
            elif line.strip():
                nodes, _ = extractor.extract(line, "document", str(path))
                for n, _ in nodes:
                    if n.id not in g.nodes:
                        g.add_node(n)
                    g.add_edge(Edge(source=current_section, target=n.id, type="MENTIONS", provenance=prov))

        return g
