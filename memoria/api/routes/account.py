# -*- coding: utf-8 -*-
"""Accountability: trace, provenance, explain, audit endpoints."""
from fastapi import APIRouter, Request

from memoria.account.trace import TraceEngine
from memoria.account.explain import explain_relation

router = APIRouter(prefix="/account", tags=["account"])


@router.get("/trace/{node_id}")
def trace(node_id: str, request: Request):
    engine = TraceEngine(request.app.state.store)
    return engine.trace(node_id)


@router.get("/provenance/{node_id}")
def provenance(node_id: str, request: Request):
    engine = TraceEngine(request.app.state.store)
    return engine.provenance_of(node_id)


@router.get("/explain")
def explain(request: Request, source: str, target: str):
    return explain_relation(request.app.state.store, source, target)


@router.get("/audit")
def audit(request: Request, limit: int = 100):
    return {"events": request.app.state.audit.read(limit)}
