# -*- coding: utf-8 -*-
"""Pluggable graph storage backends."""
from memoria.graph.base import GraphStore
from memoria.graph.memory import InMemoryGraph
from memoria.graph.sqlite import SQLiteGraph
from memoria.graph.index import InvertedIndex

__all__ = ["GraphStore", "InMemoryGraph", "SQLiteGraph", "InvertedIndex"]


def get_store(config):
    """Build a GraphStore from config (graph.backend)."""
    backend = config.get("graph.backend", "memory")
    if backend == "memory":
        return InMemoryGraph()
    if backend == "sqlite":
        path = config.get("graph.sqlite_path", "memoria.db")
        return SQLiteGraph(path)
    if backend == "neo4j":
        try:
            from memoria.graph.neo4j import Neo4jGraph
            return Neo4jGraph(
                uri=config.get("graph.neo4j_uri", "bolt://localhost:7687"),
                user=config.get("graph.neo4j_user", "neo4j"),
                password=config.get("graph.neo4j_password", "neo4j"),
            )
        except ImportError as exc:
            raise RuntimeError("neo4j backend requires 'neo4j' package") from exc
    raise ValueError("unknown graph backend: " + str(backend))
