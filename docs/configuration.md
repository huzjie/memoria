# 配置项

```yaml
graph:
  backend: memory          # memory | sqlite | neo4j
  sqlite_path: memoria.db
extraction:
  engine: rules            # rules | llm
memory:
  assets: [episodic, procedural, semantic, structural]
retrieval:
  top_k: 10
  max_depth: 3
providers:
  default: mock
server:
  host: 0.0.0.0
  port: 8000
```

配置加载顺序：`config.yaml` → `config.example.yaml` → 内置默认值。支持 YAML
子集（嵌套 map、列表、标量、引号、注释）和 JSON。
