# -*- coding: utf-8 -*-
"""FastAPI application factory wiring graph store, memory and retrieval."""
from __future__ import annotations

from typing import Optional

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from memoria.core.config import load_config
from memoria.graph import get_store
from memoria.memory.hub import MemoryHub
from memoria.retrieve.context import ContextAssembler
from memoria.account.audit import AuditLog
from memoria.core.errors import MemoriaError


def create_app(config=None) -> FastAPI:
    cfg = config or load_config()
    store = get_store(cfg)
    hub = MemoryHub(store, assets=cfg.get("memory.assets", None))
    assembler = ContextAssembler(store)
    audit = AuditLog()

    app = FastAPI(title="memoria", version="0.1.0",
                  description="Graph-Native Context & Accountable AI Memory Infrastructure")
    app.add_middleware(
        CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"],
    )
    app.state.store = store
    app.state.hub = hub
    app.state.assembler = assembler
    app.state.audit = audit

    @app.exception_handler(MemoriaError)
    async def _memoria_err(request: Request, exc: MemoriaError):
        return JSONResponse(status_code=400, content={"error": exc.message, "code": exc.code})

    from memoria.api.routes import health, nodes, edges, memory, ingest, query, account
    app.include_router(health.router)
    app.include_router(nodes.router)
    app.include_router(edges.router)
    app.include_router(memory.router)
    app.include_router(ingest.router)
    app.include_router(query.router)
    app.include_router(account.router)

    return app
