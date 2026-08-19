# -*- coding: utf-8 -*-
"""Code ingestor: build a Code-Graph from Python source via AST."""
from __future__ import annotations

import ast
from pathlib import Path
from typing import List

from memoria.core.model import Graph, Node, Edge, Provenance
from memoria.ingest.base import Ingestor


class CodeIngestor(Ingestor):
    kind = "code"

    def can_handle(self, payload) -> bool:
        if isinstance(payload, (str, Path)):
            return Path(payload).suffix == ".py"
        return False

    def ingest(self, payload, source_id: str = "", **kwargs) -> Graph:
        path = Path(payload)
        text = path.read_text(encoding="utf-8")
        g = Graph()
        prov = Provenance(source="code:" + str(path), source_type="code")

        file_node = Node(
            id="file_" + str(path), label="CodeSymbol",
            properties={"kind": "module", "path": str(path)}, provenance=prov,
        )
        g.add_node(file_node)

        try:
            tree = ast.parse(text)
        except SyntaxError:
            return g

        imports = []
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for a in node.names:
                    imports.append(a.name)
            elif isinstance(node, ast.ImportFrom):
                imports.append(node.module or "")

        for imp in imports:
            if not imp:
                continue
            dep = Node(id="dep_" + imp, label="CodeSymbol",
                       properties={"kind": "module", "name": imp}, provenance=prov)
            g.add_node(dep)
            g.add_edge(Edge(source=file_node.id, target=dep.id, type="DEPENDS_ON", provenance=prov))

        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                self._add_symbol(g, file_node, node.name, "function", node.lineno, prov)
            elif isinstance(node, ast.ClassDef):
                self._add_symbol(g, file_node, node.name, "class", node.lineno, prov)

        return g

    def _add_symbol(self, g, file_node, name, kind, lineno, prov):
        sym = Node(
            id="sym_%s_%s" % (file_node.id, name), label="CodeSymbol",
            properties={"kind": kind, "name": name, "line": lineno}, provenance=prov,
        )
        g.add_node(sym)
        g.add_edge(Edge(source=file_node.id, target=sym.id, type="PART_OF", provenance=prov))
