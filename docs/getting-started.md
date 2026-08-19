# 入门指南

## 安装

```bash
git clone https://github.com/huzjie/memoria.git
cd memoria
pip install -e .
```

核心代码（`memoria/core`、`graph`、`extract`、`ingest`、`memory`、`retrieve`、
`account`、`query`、`vector`、`providers`）**零第三方依赖**，仅用 Python 标准库。
FastAPI 控制面需要 `fastapi` / `uvicorn` / `pydantic`（见 `requirements.txt`）。

## 三步上手

### 1. 校验安装

```bash
memoria doctor
# memoria doctor: OK
#   backend: memory
#   assets: ['episodic', 'procedural', 'semantic', 'structural']
```

### 2. 摄取数据

```bash
memoria ingest examples/sample_conversation.md
```

### 3. 召回记忆

```bash
memoria recall "knowledge graph"
memoria query 'MATCH (n:Concept) RETURN n'
```

## 启动 API 与控制台

```bash
memoria serve --host 0.0.0.0 --port 8000
# 控制台（可选）
cd web && npm install && npm run dev
```

打开 http://localhost:8000/docs 查看交互式 API 文档。
