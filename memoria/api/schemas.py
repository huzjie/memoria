# -*- coding: utf-8 -*-
"""Pydantic request/response schemas for the API."""
from __future__ import annotations

from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field


class NodeCreate(BaseModel):
    id: str
    label: str = "Entity"
    properties: Dict[str, Any] = Field(default_factory=dict)
    source: str = ""
    source_type: str = "manual"
    confidence: float = 1.0


class EdgeCreate(BaseModel):
    source: str
    target: str
    type: str = "RELATED_TO"
    properties: Dict[str, Any] = Field(default_factory=dict)
    weight: float = 1.0


class MemoryWrite(BaseModel):
    asset: str
    key: str
    value: Any
    meta: Dict[str, Any] = Field(default_factory=dict)


class IngestRequest(BaseModel):
    kind: str = "chat"
    payload: Any
    source_id: str = ""


class QueryRequest(BaseModel):
    query: str
    limit: int = 20
    label: Optional[str] = None


class ContextRequest(BaseModel):
    query: str
    top_k: int = 10


class RecallRequest(BaseModel):
    query: str
    limit: int = 5
