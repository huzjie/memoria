# -*- coding: utf-8 -*-
"""Ingest a chat transcript and print graph stats."""
from memoria.core.config import load_config
from memoria.graph import get_store
from memoria.ingest.chat import ChatIngestor

store = get_store(load_config())
transcript = [
    {"role": "user", "content": "We use Neo4j and FastAPI for our knowledge graph."},
    {"role": "assistant", "content": "Great, let's model tickets as nodes."},
]
g = ChatIngestor().ingest(transcript, session_id="demo")
store.import_graph(g)
print("nodes:", store.stats()["nodes"], "edges:", store.stats()["edges"])
