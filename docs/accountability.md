# 可问责性

memoria 的可问责层由四部分组成：

## Provenance 追踪

`ProvenanceTracker` 统计各来源/类型的节点数、置信度直方图。

## 结论溯源

`TraceEngine.trace(node_id)` 从目标节点出发 BFS 回溯，返回来源链：

```python
from memoria.account.trace import TraceEngine
t = TraceEngine(store).trace("wiki_knowledge_graph")
# -> {"sources": [...], "chain": [{...provenance...}]}
```

## 审计日志

`AuditLog` 是追加式 JSONL，记录每次写入/摄取/删除，只增不改。

## 关系解释

`explain_relation(store, a, b)` 找出连接两个节点的所有边及各自 provenance。
