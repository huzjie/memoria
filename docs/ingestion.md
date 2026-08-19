# 数据摄取

memoria 提供多种连接器，把原始输入转成子图：

| 连接器 | kind | 输入 |
| --- | --- | --- |
| ChatIngestor | chat | 对话消息列表（role/content） |
| DocumentIngestor | document | Markdown / txt / rst 文件 |
| CodeIngestor | code | Python 源文件（AST 解析） |
| WebIngestor | web | HTTP(S) URL |

## 用法

```python
from memoria.ingest.registry import IngestorRegistry
registry = IngestorRegistry()
g = registry.ingest("examples/sample_conversation.md")
print(g.node_count, g.edge_count)
```

## 摄取后

摄取产生的子图通过 `store.import_graph(g)` 合并进主图，同时记录审计日志
（`ingest` 事件）。
