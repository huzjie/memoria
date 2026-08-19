# 检索与上下文装配

## 三种检索

1. **关键词**：倒排索引（`InvertedIndex`），tokenize 后查 posting list。
2. **向量**：本地哈希 bag-of-words 嵌入（`LocalEmbedder`），余弦相似度。
3. **图遍历**：从种子节点 BFS 展开邻域。

## 混合检索

`HybridRetriever` 用 **Reciprocal Rank Fusion（RRF）** 融合关键词与向量排名：

```python
from memoria.retrieve.hybrid import HybridRetriever
r = HybridRetriever(store)
results = r.search("graph", top_k=10)
```

## 上下文装配

`ContextAssembler.build(query)` 返回：

- `top_matches`：最相关的节点列表
- `context`：拼好的文本上下文（可直接喂给 LLM）
- `node_count`：上下文节点数
