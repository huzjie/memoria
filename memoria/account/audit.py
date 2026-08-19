# -*- coding: utf-8 -*-
"""Append-only audit log of every mutation (accountability trail)."""
from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Any, Dict, List


class AuditLog:
    def __init__(self, path: str = "memoria.audit.jsonl"):
        self.path = Path(path)

    def record(self, event: str, detail: Dict[str, Any] = None) -> Dict[str, Any]:
        entry = {
            "ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "event": event,
            "detail": detail or {},
        }
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")
        return entry

    def read(self, limit: int = 100) -> List[Dict[str, Any]]:
        if not self.path.exists():
            return []
        lines = self.path.read_text(encoding="utf-8").splitlines()
        out = [json.loads(ln) for ln in lines[-limit:] if ln.strip()]
        return out

    def clear(self) -> None:
        if self.path.exists():
            self.path.unlink()
