# -*- coding: utf-8 -*-
"""Ingestor interface."""
from __future__ import annotations

from typing import List

from memoria.core.model import Graph


class Ingestor:
    kind = "base"

    def ingest(self, payload, **kwargs) -> Graph:
        """Turn a raw payload into a sub-graph of nodes and edges."""
        raise NotImplementedError

    def can_handle(self, payload) -> bool:
        raise NotImplementedError
