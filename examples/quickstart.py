# -*- coding: utf-8 -*-
"""Quickstart: ingest a conversation, recall, and trace a node."""
from memoria.core.config import load_config
from memoria.graph import get_store
from memoria.memory.hub import MemoryHub
from memoria.retrieve.context import ContextAssembler
from memoria.account.trace import TraceEngine

config = load_config()
store = get_store(config)
hub = MemoryHub(store)

# 1. write to the four memory assets
hub.write("semantic", "knowledge graph", "A graph data structure used to represent relationships between entities")
hub.write("procedural", "onboard", ["ingest data", "extract entities", "query graph"])
hub.write("episodic", "turn-1", "We use Neo4j for our knowledge graph")
hub.write("structural", "GraphStore", "Abstract base class for graph backends")

# 2. recall
print("recall('graph'):")
for asset, results in hub.recall_all("graph").items():
    print(" ", asset, "->", len(results), "hit(s)")

# 3. context assembly
assembler = ContextAssembler(store)
ctx = assembler.build("graph")
print("context nodes:", ctx["node_count"])

# 4. trace a node
engine = TraceEngine(store)
trace = engine.trace("wiki_knowledge_graph")
print("trace sources:", trace["sources"])
