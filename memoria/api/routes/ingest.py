# -*- coding: utf-8 -*-
"""Ingestion endpoints."""
from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse

from memoria.ingest.registry import IngestorRegistry
from memoria.api.schemas import IngestRequest

router = APIRouter(prefix="/ingest", tags=["ingest"])


@router.post("")
def ingest(body: IngestRequest, request: Request):
    registry = IngestorRegistry()
    try:
        subgraph = registry.ingest(body.payload, source_id=body.source_id)
    except ValueError as exc:
        return JSONResponse(status_code=400, content={"error": str(exc)})
    store = request.app.state.store
    store.import_graph(subgraph)
    request.app.state.audit.record("ingest", {"kind": body.kind, "nodes": subgraph.node_count})
    return {"ingested_nodes": subgraph.node_count, "ingested_edges": subgraph.edge_count}


@router.get("/kinds")
def kinds():
    return {"kinds": IngestorRegistry().kinds()}
