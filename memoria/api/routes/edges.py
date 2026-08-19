# -*- coding: utf-8 -*-
"""Edge endpoints."""
from fastapi import APIRouter, Request

from memoria.core.model import Edge, Provenance
from memoria.api.schemas import EdgeCreate

router = APIRouter(prefix="/edges", tags=["edges"])


@router.post("")
def create_edge(body: EdgeCreate, request: Request):
    edge = Edge(
        source=body.source, target=body.target, type=body.type,
        properties=body.properties, weight=body.weight,
        provenance=Provenance(source="api", source_type="manual"),
    )
    request.app.state.store.add_edge(edge)
    request.app.state.audit.record("edge.create", {"source": body.source, "target": body.target, "type": body.type})
    return edge.to_dict()


@router.get("")
def list_edges(request: Request, node: str = None, limit: int = 200):
    edges = request.app.state.store.get_edges(node)[:limit]
    return {"count": len(edges), "edges": [e.to_dict() for e in edges]}
