# Changelog

## [0.1.0] - 2026-08-19

### Added
- Graph data model (Node / Edge / Provenance) with BFS, neighbours, subgraph
- Pluggable graph stores: in-memory, SQLite, optional Neo4j
- Four memory assets: Chat Memory, Skill, LLM-Wiki, Code-Graph
- Hybrid retrieval (graph + vector + keyword, RRF fusion)
- Accountability layer: provenance tracking, tracing, audit log
- Rule-based + LLM-based entity/relation extraction
- Ingestors: chat, document, Python code (AST), web
- FastAPI control plane (20+ routes), CLI, Python + TypeScript SDK
- React dark-mode console
- Docker / docker-compose / Kubernetes / Helm / CI + CodeQL
- 20+ documentation pages
