# -*- coding: utf-8 -*-
"""Memory asset read/write/search endpoints."""
from fastapi import APIRouter, Request

from memoria.api.schemas import MemoryWrite, RecallRequest

router = APIRouter(prefix="/memory", tags=["memory"])


@router.post("/write")
def write(body: MemoryWrite, request: Request):
    node_id = request.app.state.hub.write(body.asset, body.key, body.value, **body.meta)
    request.app.state.audit.record("memory.write", {"asset": body.asset, "key": body.key})
    return {"id": node_id}


@router.get("/read")
def read(request: Request, asset: str, key: str):
    value = request.app.state.hub.read(asset, key)
    return {"asset": asset, "key": key, "value": value}


@router.post("/recall")
def recall(body: RecallRequest, request: Request):
    results = request.app.state.hub.recall_all(body.query, limit=body.limit)
    return {"query": body.query, "results": results}


@router.get("/stats")
def stats(request: Request):
    return request.app.state.hub.stats()
