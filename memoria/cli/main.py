# -*- coding: utf-8 -*-
"""memoria CLI: ingest, query, recall, serve, doctor."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from memoria.core.config import load_config
from memoria.graph import get_store
from memoria.memory.hub import MemoryHub
from memoria.retrieve.context import ContextAssembler
from memoria.query.executor import QueryExecutor
from memoria.ingest.registry import IngestorRegistry


def _build_parser():
    p = argparse.ArgumentParser(prog="memoria", description="Graph-Native AI memory")
    p.add_argument("--config", default="config.yaml")
    sub = p.add_subparsers(dest="cmd")

    sub.add_parser("doctor", help="validate installation and backends")
    sub.add_parser("stats", help="show graph statistics")

    i = sub.add_parser("ingest", help="ingest a file or conversation")
    i.add_argument("path", help="file path to ingest")

    q = sub.add_parser("query", help="run a graph query")
    q.add_argument("text", help="query string (MATCH/SEARCH)")

    r = sub.add_parser("recall", help="recall memory for a query")
    r.add_argument("text", help="query")

    c = sub.add_parser("context", help="assemble agent context")
    c.add_argument("text", help="query")

    s = sub.add_parser("serve", help="start the API server")
    s.add_argument("--host", default=None)
    s.add_argument("--port", type=int, default=None)
    return p


def main(argv=None):
    args = _build_parser().parse_args(argv)
    cfg = load_config(args.config)
    store = get_store(cfg)
    hub = MemoryHub(store, assets=cfg.get("memory.assets", None))

    if args.cmd == "doctor":
        print("memoria doctor: OK")
        print("  backend:", store.backend)
        print("  assets:", list(hub.assets.keys()))
        return 0

    if args.cmd == "stats":
        print(json.dumps(store.stats(), ensure_ascii=False, indent=2))
        return 0

    if args.cmd == "ingest":
        registry = IngestorRegistry()
        sub = registry.ingest(args.path)
        store.import_graph(sub)
        print("ingested %d nodes, %d edges from %s" % (sub.node_count, sub.edge_count, args.path))
        return 0

    if args.cmd == "query":
        result = QueryExecutor(store).run(args.text)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    if args.cmd in ("recall", "context"):
        assembler = ContextAssembler(store)
        result = assembler.build(args.text)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0

    if args.cmd == "serve":
        import uvicorn
        from memoria.api.app import create_app
        host = args.host or cfg.get("server.host", "0.0.0.0")
        port = args.port or int(cfg.get("server.port", 8000))
        uvicorn.run(create_app(cfg), host=host, port=port)
        return 0

    _build_parser().print_help()
    return 1


if __name__ == "__main__":
    sys.exit(main())
