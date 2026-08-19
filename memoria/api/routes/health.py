# -*- coding: utf-8 -*-
"""Health and stats endpoints."""
from fastapi import APIRouter, Request

router = APIRouter(tags=["health"])


@router.get("/healthz")
def healthz(request: Request):
    return {"status": "ok", "service": "memoria"}


@router.get("/readyz")
def readyz(request: Request):
    stats = request.app.state.store.stats()
    return {"status": "ready", "stats": stats}


@router.get("/version")
def version():
    import memoria
    return {"version": memoria.__version__}
