# -*- coding: utf-8 -*-
"""Web ingestor: fetch a URL and extract entities (optional, requires network)."""
from __future__ import annotations

import re
import urllib.request

from memoria.core.ids import new_id
from memoria.core.model import Graph, Node, Provenance
from memoria.ingest.base import Ingestor

_SCRIPT = re.compile(r"<script[\s\S]*?</script>", re.IGNORECASE)
_STYLE = re.compile(r"<style[\s\S]*?</style>", re.IGNORECASE)
_TAG = re.compile(r"<[^>]+>")


class WebIngestor(Ingestor):
    kind = "web"

    def can_handle(self, payload) -> bool:
        return isinstance(payload, str) and payload.startswith(("http://", "https://"))

    def ingest(self, payload, source_id: str = "", **kwargs) -> Graph:
        url = payload
        req = urllib.request.Request(url, headers={"User-Agent": "memoria-bot/0.1"})
        with urllib.request.urlopen(req, timeout=30) as resp:
            html = resp.read().decode("utf-8", "replace")
        text = _TAG.sub(" ", _SCRIPT.sub(" ", _STYLE.sub(" ", html)))
        text = re.sub(r"\s+", " ", text).strip()

        g = Graph()
        prov = Provenance(source="web:" + url, source_type="web")
        page = Node(id="doc_" + new_id("web"), label="Document",
                    properties={"kind": "webpage", "url": url, "title": self._title(html)},
                    provenance=prov)
        g.add_node(page)

        from memoria.extract.rules import RuleExtractor
        nodes, _ = RuleExtractor().extract(text, "web", url)
        for n, _ in nodes:
            if n.id not in g.nodes:
                g.add_node(n)
        return g

    @staticmethod
    def _title(html: str) -> str:
        m = re.search(r"<title[^>]*>(.*?)</title>", html, re.IGNORECASE | re.DOTALL)
        return m.group(1).strip() if m else ""
