# FAQ

**Q: 核心真的零依赖吗？**
A: 是。`core/graph/extract/ingest/memory/retrieve/account/query/vector/providers`
只依赖标准库。FastAPI 控制面才需要 `fastapi/uvicorn/pydantic`。

**Q: 没有模型能用吗？**
A: 能。默认 `providers.default: mock` + `extraction.engine: rules` 完全离线可跑。

**Q: 和 RAG 有什么区别？**
A: RAG 强调「检索更多文本」，memoria 强调「喂结构化的关系图」，并带可问责溯源。

**Q: 能连 Neo4j 吗？**
A: 能。设 `graph.backend: neo4j` 并 `pip install neo4j`。
