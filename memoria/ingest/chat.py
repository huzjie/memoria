# -*- coding: utf-8 -*-
"""Conversation ingestor: turn chat transcripts into episodic memory nodes."""
from __future__ import annotations

from typing import List

from memoria.core.ids import new_id
from memoria.core.model import Graph, Node, Edge, Provenance
from memoria.extract.normalizer import canonical_id
from memoria.ingest.base import Ingestor


class ChatIngestor(Ingestor):
    kind = "chat"

    def can_handle(self, payload) -> bool:
        return isinstance(payload, (list, tuple)) and all(
            isinstance(m, dict) and "role" in m for m in payload
        )

    def ingest(self, payload, session_id: str = "", **kwargs) -> Graph:
        g = Graph()
        prov = Provenance(source="chat:" + (session_id or new_id("sess")), source_type="chat")
        sid = session_id or new_id("sess")

        session_node = Node(
            id="session_" + sid, label="Event",
            properties={"kind": "conversation", "session_id": sid},
            provenance=prov,
        )
        g.add_node(session_node)

        prev_turn = None
        speakers = set()
        for i, msg in enumerate(payload):
            role = str(msg.get("role", "user"))
            content = str(msg.get("content", ""))
            speakers.add(role)
            turn = Node(
                id="turn_%s_%d" % (sid, i), label="Event",
                properties={"kind": "message", "role": role, "content": content, "index": i},
                provenance=prov,
            )
            g.add_node(turn)
            g.add_edge(Edge(source=session_node.id, target=turn.id, type="PART_OF", provenance=prov))
            if prev_turn is not None:
                g.add_edge(Edge(source=prev_turn, target=turn.id, type="RELATED_TO", provenance=prov))
            prev_turn = turn.id

            # extract mentioned entities inline
            from memoria.extract.rules import RuleExtractor
            nodes, relations = RuleExtractor().extract(content, "chat", session_id)
            for n, _ in nodes:
                if n.id not in g.nodes:
                    g.add_node(n)
                g.add_edge(Edge(source=turn.id, target=n.id, type="MENTIONS", provenance=prov))

        for sp in speakers:
            spn = Node(
                id="speaker_" + canonical_id(sp, "Person"), label="Person",
                properties={"name": sp}, provenance=prov,
            )
            g.add_node(spn)
            g.add_edge(Edge(source=session_node.id, target=spn.id, type="PART_OF", provenance=prov))

        return g

    def can_handle(self, payload) -> bool:
        return isinstance(payload, (list, tuple))
