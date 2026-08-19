# REST API 参考

启动后访问 http://localhost:8000/docs 查看交互式 Swagger。

| 方法 | 路径 | 说明 |
| --- | --- | --- |
| GET | /healthz | 健康检查 |
| GET | /readyz | 就绪 + 图统计 |
| GET | /version | 版本 |
| POST | /nodes | 创建节点 |
| GET | /nodes/{id} | 查询节点 |
| DELETE | /nodes/{id} | 删除节点 |
| GET | /nodes?q=&label=&limit= | 列表/搜索节点 |
| POST | /edges | 创建边 |
| GET | /edges?node=&limit= | 列出边 |
| POST | /memory/write | 写记忆 |
| GET | /memory/read?asset=&key= | 读记忆 |
| POST | /memory/recall | 跨资产召回 |
| GET | /memory/stats | 记忆统计 |
| POST | /ingest | 摄取数据 |
| GET | /ingest/kinds | 可用摄取类型 |
| POST | /query | 执行图查询 |
| POST | /query/search | 关键词搜索 |
| POST | /query/context | 上下文装配 |
| GET | /account/trace/{id} | 溯源 |
| GET | /account/provenance/{id} | 来源 |
| GET | /account/explain?source=&target= | 关系解释 |
| GET | /account/audit | 审计日志 |
