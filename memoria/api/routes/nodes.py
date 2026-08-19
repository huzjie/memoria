# -*- coding: utf-8 -*-
"""Node CRUD endpoints."""
from typing import Optional

from fastapi import APIRouter, Request
from fastapi.responses import JSONResponse

from memoria.core.model import Node, Provenance
from memoria.api.schemas import NodeCreate

router = APIRouter(prefix="/nodes", tags=["nodes"])


@router.post("")
def create_node(body: NodeCreate, request: Request):
    node = Node(
        id=body.id, label=body.label, properties=body.properties,
        provenance=Provenance(source=body.source, source_type=body.source_type,
                              confidence=body.confidence),
    )
    request.app.state.store.add_node(node)
    request.app.state.audit.record("node.create", {"id": body.id, "label": body.label})
    return node.to_dict()


@router.get("/{node_id}")
def get_node(node_id: str, request: Request):
    node = request.app.state.store.get_node(node_id)
    if node is None:
        return JSONResponse(status_code=404, content={"error": "node not found"})
    return node.to_dict()


@router.delete("/{node_id}")
def delete_node(node_id: str, request: Request):
    request.app.state.store.delete_node(node_id)
    request.app.state.audit.record("node.delete", {"id": node_id})
    return {"deleted": node_id}


@router.get("")
def list_nodes(request: Request, q: Optional[str] = None, label: Optional[str] = None, limit: int = 50):
    if q:
        nodes = request.app.state.store.search_nodes(q, label=label, limit=limit)
    else:
        nodes = list(request.app.state.store.export_graph().nodes.values())[:limit]
    return {"count": len(nodes), "nodes": [n.to_dict() for n in nodes]}
