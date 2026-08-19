# -*- coding: utf-8 -*-
"""Connectors that turn raw inputs (chat, docs, code, web) into graph nodes."""
from memoria.ingest.base import Ingestor
from memoria.ingest.chat import ChatIngestor
from memoria.ingest.document import DocumentIngestor
from memoria.ingest.code import CodeIngestor
from memoria.ingest.registry import IngestorRegistry

__all__ = ["Ingestor", "ChatIngestor", "DocumentIngestor", "CodeIngestor", "IngestorRegistry"]
