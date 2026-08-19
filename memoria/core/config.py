# -*- coding: utf-8 -*-
"""Configuration loading with a small, dependency-free YAML subset parser.

Supports the common subset used by memoria config files:
comments (#), nested maps (indentation), lists (- and [a, b]),
scalars (str/int/float/bool/null), and quoted strings.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, Optional

from memoria.core.errors import ConfigError

_TRUE = {"true", "yes", "on", "1"}
_NULL = {"null", "none", "~", ""}


class _MiniYAML:
    def __init__(self, text: str):
        self.lines = [ln.rstrip() for ln in text.splitlines()]

    def parse(self) -> Dict[str, Any]:
        val, _ = self._parse_map(0, 0)
        return val if isinstance(val, dict) else {}

    def _indent(self, line: str) -> int:
        return len(line) - len(line.lstrip(" "))

    def _parse_map(self, i: int, indent: int):
        result: Dict[str, Any] = {}
        n = len(self.lines)
        while i < n:
            line = self.lines[i]
            s = line.strip()
            if not s or s.startswith("#"):
                i += 1
                continue
            ind = self._indent(line)
            if ind < indent:
                break
            if s.startswith("- "):
                break
            if ":" in s and not s.startswith(("http://", "https://")):
                key, _, val = s.partition(":")
                key = key.strip().strip("\"'")
                val = self._strip_comment(val)
                if val == "":
                    child, i = self._parse_value(i + 1, ind + 1)
                    result[key] = child if child is not None else {}
                else:
                    result[key] = self._scalar(val)
                    i += 1
                continue
            i += 1
        return result, i

    def _parse_value(self, i: int, indent: int):
        n = len(self.lines)
        while i < n:
            line = self.lines[i]
            s = line.strip()
            if not s or s.startswith("#"):
                i += 1
                continue
            ind = self._indent(line)
            if ind < indent:
                return None, i
            if s.startswith("- "):
                return self._parse_list(i, ind)
            if ":" in s and not s.startswith(("http://", "https://")):
                return self._parse_map(i, ind)
            return self._scalar(s), i + 1
        return None, i

    def _parse_list(self, i: int, indent: int):
        items = []
        n = len(self.lines)
        while i < n:
            line = self.lines[i]
            s = line.strip()
            if not s or s.startswith("#"):
                i += 1
                continue
            ind = self._indent(line)
            if ind < indent:
                break
            if s.startswith("- "):
                item = s[2:].strip()
                if ":" in item and not item.startswith(("http://", "https://")):
                    k, _, v = item.partition(":")
                    v = v.strip()
                    if v == "":
                        child, i = self._parse_value(i + 1, ind + 1)
                        items.append({k.strip(): child if child is not None else {}})
                    else:
                        items.append({k.strip(): self._scalar(v)})
                        i += 1
                else:
                    items.append(self._scalar(item))
                    i += 1
                continue
            break
        return items, i

    def _strip_comment(self, s: str) -> str:
        out = []
        in_quote = None
        for i, ch in enumerate(s):
            if in_quote:
                out.append(ch)
                if ch == in_quote:
                    in_quote = None
            elif ch in "\"'":
                in_quote = ch
                out.append(ch)
            elif ch == "#" and (i == 0 or s[i - 1].isspace()):
                break
            else:
                out.append(ch)
        return "".join(out).strip()

    def _scalar(self, val: str):
        val = self._strip_comment(val)
        if val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            if not inner:
                return []
            return [self._scalar(x) for x in inner.split(",")]
        if val.startswith(("{", "[")):
            try:
                return json.loads(val)
            except Exception:
                pass
        if (val.startswith("\"") and val.endswith("\"")) or (val.startswith("'") and val.endswith("'")):
            return val[1:-1]
        low = val.lower()
        if low in _TRUE:
            return True
        if low in ("false", "no", "off", "0"):
            return False
        if low in _NULL:
            return None
        if val.startswith("#"):
            return val
        try:
            if "." in val or "e" in low:
                return float(val)
            return int(val)
        except ValueError:
            return val


def _parse_yaml(text: str) -> Dict[str, Any]:
    return _MiniYAML(text).parse()


class Config:
    """Typed access to configuration with defaults and nested lookup."""

    def __init__(self, data: Optional[Dict[str, Any]] = None):
        self._data = data or {}

    @property
    def data(self) -> Dict[str, Any]:
        return self._data

    def get(self, key: str, default: Any = None) -> Any:
        """Dot-path lookup, e.g. ``get("graph.backend")``."""
        cur: Any = self._data
        for part in key.split("."):
            if isinstance(cur, dict) and part in cur:
                cur = cur[part]
            else:
                return default
        return cur

    def setdefault(self, key: str, value: Any) -> None:
        parts = key.split(".")
        cur = self._data
        for part in parts[:-1]:
            cur = cur.setdefault(part, {})
        cur.setdefault(parts[-1], value)

    def to_dict(self) -> Dict[str, Any]:
        return self._data

    def __repr__(self) -> str:  # pragma: no cover
        return "Config(%r)" % (self._data,)


_DEFAULTS = {
    "graph": {"backend": "memory", "sqlite_path": "memoria.db"},
    "extraction": {"engine": "rules", "llm_threshold": 0.6},
    "memory": {"assets": ["episodic", "procedural", "semantic", "structural"]},
    "retrieval": {"top_k": 10, "max_depth": 3},
    "providers": {"default": "mock"},
    "server": {"host": "0.0.0.0", "port": 8000},
    "logging": {"level": "INFO"},
}


def load_config(path: Optional[str] = None) -> Config:
    """Load config from a YAML/JSON file, falling back to example, then defaults."""
    candidates = []
    if path:
        candidates.append(Path(path))
    candidates.append(Path("config.yaml"))
    candidates.append(Path("config.example.yaml"))

    data: Dict[str, Any] = {}
    loaded = False
    for c in candidates:
        if c.exists():
            text = c.read_text(encoding="utf-8")
            if c.suffix == ".json":
                data = json.loads(text)
            else:
                data = _parse_yaml(text)
            loaded = True
            break

    if not loaded:
        data = {}
    cfg = Config(dict(_DEFAULTS))
    _deep_merge(cfg._data, data)
    return cfg


def _deep_merge(base: dict, override: dict) -> None:
    for k, v in override.items():
        if isinstance(v, dict) and isinstance(base.get(k), dict):
            _deep_merge(base[k], v)
        else:
            base[k] = v
