# 架构

## 分层

```
ingest (连接器)  →  extract (抽取)  →  graph store (存储)
                                          ↑
memory hub (四资产)  ←  retrieve (检索)  ←  query (查询)
                                          ↓
account (provenance / trace / audit)  ←  api / cli / sdk
```

## 数据流

1. **摄取**：`IngestorRegistry` 把对话/文档/代码/网页转成子图。
2. **抽取**：`RuleExtractor`（或 `LLMExtractor`）产出实体与关系。
3. **存储**：子图并入 `GraphStore`（memory/sqlite/neo4j）。
4. **记忆**：`MemoryHub` 在图上提供四种资产视图。
5. **检索**：`HybridRetriever` 融合图/向量/关键词。
6. **问责**：`TraceEngine` + `AuditLog` 保证可追溯。

## 设计原则

- 内核零依赖，API 层再引入 FastAPI；
- 一切节点/边带 provenance，天然可问责；
- 插件化 provider / 存储后端，替换不碰核心。
