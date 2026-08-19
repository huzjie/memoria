# -*- coding: utf-8 -*-
"""Ingestor registry: route a payload to the right ingestor."""
from __future__ import annotations

from typing import List, Optional

from memoria.core.model import Graph
from memoria.ingest.base import Ingestor
from memoria.ingest.chat import ChatIngestor
from memoria.ingest.document import DocumentIngestor
from memoria.ingest.code import CodeIngestor
from memoria.ingest.web import WebIngestor


class IngestorRegistry:
    def __init__(self, ingestors: Optional[List[Ingestor]] = None):
        self.ingestors = ingestors or [
            ChatIngestor(), DocumentIngestor(), CodeIngestor(), WebIngestor(),
        ]

    def find(self, payload) -> Optional[Ingestor]:
        for ing in self.ingestors:
            if ing.can_handle(payload):
                return ing
        return None

    def ingest(self, payload, **kwargs) -> Graph:
        ing = self.find(payload)
        if ing is None:
            raise ValueError("no ingestor for payload type: " + type(payload).__name__)
        return ing.ingest(payload, **kwargs)

    def kinds(self) -> List[str]:
        return [i.kind for i in self.ingestors]
