# 图查询语言

memoria 支持 Cypher 的一个小子集：

## SEARCH

```
SEARCH "keyword"
```

按关键词搜索节点（倒排索引 + LIKE）。

## MATCH

```
MATCH (n:Concept) RETURN n
MATCH (n)-[r:MENTIONS]->(m) RETURN n, m
```

解析器把 label 和关系类型抽出来，交给 `QueryExecutor` 执行。

## 执行

```python
from memoria.query.executor import QueryExecutor
result = QueryExecutor(store).run('MATCH (n:Concept) RETURN n')
```

不支持的语法会抛出 `QueryError`。
