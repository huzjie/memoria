# 四种记忆资产

`MemoryHub` 在共享图存储上编排四种资产：

```python
hub = MemoryHub(store)
hub.write("semantic", "knowledge graph", "A graph of entities and relations")
hub.write("procedural", "onboard", ["step1", "step2"])
hub.read("semantic", "knowledge graph")
hub.recall_all("graph")
```

| 方法 | 说明 |
| --- | --- |
| `write(asset, key, value)` | 写入一条记忆 |
| `read(asset, key)` | 读取一条记忆 |
| `search(asset, query)` | 关键词搜索 |
| `recall_all(query)` | 跨资产召回 |
| `stats()` | 各资产统计 |

每种资产用不同 `label` 前缀区分（`ep_` / `skill_` / `wiki_` / `code_`），
便于按类别检索。
