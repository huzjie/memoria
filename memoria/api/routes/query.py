# -*- coding: utf-8 -*-
"""Graph query + context assembly endpoints."""
from fastapi import APIRouter, Request

from memoria.query.executor import QueryExecutor
from memoria.api.schemas import QueryRequest, ContextRequest

router = APIRouter(prefix="/query", tags=["query"])


@router.post("")
def run_query(body: QueryRequest, request: Request):
    executor = QueryExecutor(request.app.state.store)
    return executor.run(body.query)


@router.post("/search")
def search(body: QueryRequest, request: Request):
    nodes = request.app.state.store.search_nodes(body.query, label=body.label, limit=body.limit)
    return {"query": body.query, "count": len(nodes), "nodes": [n.to_dict() for n in nodes]}


@router.post("/context")
def context(body: ContextRequest, request: Request):
    return request.app.state.assembler.build(body.query, top_k=body.top_k)
