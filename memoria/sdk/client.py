# -*- coding: utf-8 -*-
"""Python SDK: typed client for the memoria HTTP API."""
from __future__ import annotations

import json
import urllib.request
from typing import Any, Dict, List, Optional


class MemoriaClient:
    def __init__(self, base_url: str = "http://localhost:8000", token: Optional[str] = None):
        self.base_url = base_url.rstrip("/")
        self.token = token

    def _request(self, method: str, path: str, payload: Optional[Dict] = None) -> Any:
        data = json.dumps(payload).encode("utf-8") if payload is not None else None
        req = urllib.request.Request(self.base_url + path, data=data, method=method)
        req.add_header("Content-Type", "application/json")
        if self.token:
            req.add_header("Authorization", "Bearer " + self.token)
        with urllib.request.urlopen(req, timeout=60) as resp:
            body = resp.read().decode("utf-8")
        return json.loads(body) if body else {}

    # health
    def health(self) -> Dict:
        return self._request("GET", "/healthz")

    def stats(self) -> Dict:
        return self._request("GET", "/readyz")

    # nodes
    def add_node(self, id: str, label: str = "Entity", properties: Optional[Dict] = None, **kw) -> Dict:
        body = {"id": id, "label": label, "properties": properties or {}}
        body.update(kw)
        return self._request("POST", "/nodes", body)

    def get_node(self, node_id: str) -> Dict:
        return self._request("GET", "/nodes/" + node_id)

    # memory
    def write_memory(self, asset: str, key: str, value: Any, **meta) -> Dict:
        return self._request("POST", "/memory/write", {"asset": asset, "key": key, "value": value, "meta": meta})

    def read_memory(self, asset: str, key: str) -> Dict:
        return self._request("GET", "/memory/read?asset=%s&key=%s" % (asset, key))

    def recall(self, query: str, limit: int = 5) -> Dict:
        return self._request("POST", "/memory/recall", {"query": query, "limit": limit})

    # query + context
    def search(self, query: str, limit: int = 20, label: Optional[str] = None) -> Dict:
        body = {"query": query, "limit": limit}
        if label:
            body["label"] = label
        return self._request("POST", "/query/search", body)

    def context(self, query: str, top_k: int = 10) -> Dict:
        return self._request("POST", "/query/context", {"query": query, "top_k": top_k})

    # ingest
    def ingest(self, payload: Any, kind: str = "chat", source_id: str = "") -> Dict:
        return self._request("POST", "/ingest", {"kind": kind, "payload": payload, "source_id": source_id})

    # accountability
    def trace(self, node_id: str) -> Dict:
        return self._request("GET", "/account/trace/" + node_id)
