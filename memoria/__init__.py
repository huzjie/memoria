# -*- coding: utf-8 -*-
"""memoria -- Graph-Native Context & Accountable AI Memory Infrastructure.

A graph-first memory layer for AI agents: turn conversations, documents,
code and decisions into a queryable, traceable knowledge graph with four
reusable memory assets (Chat Memory, Skill, LLM-Wiki, Code-Graph).
"""

__version__ = "0.1.0"
__author__ = "huzjie"
__license__ = "Apache-2.0"

from memoria.core.model import Node, Edge, Graph, Provenance
from memoria.core.config import Config, load_config
from memoria.core.errors import (
    MemoriaError, GraphError, QueryError, ConfigError,
    IngestionError, ExtractionError, RetrievalError, ProviderError,
)

__all__ = [
    "Node", "Edge", "Graph", "Provenance",
    "Config", "load_config",
    "MemoriaError", "GraphError", "QueryError", "ConfigError",
    "IngestionError", "ExtractionError", "RetrievalError", "ProviderError",
    "__version__",
]
