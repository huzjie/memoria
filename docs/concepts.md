# 核心概念

## 图数据模型

memoria 用**有向带属性多重图**表示一切知识：

- **Node（节点）**：一个实体、概念、事件或产物。字段：`id`、`label`（类别）、
  `properties`（键值属性）、`provenance`（来源）。
- **Edge（边）**：一条有向关系。字段：`source`、`target`、`type`（关系类型）、
  `weight`、`provenance`。
- **Provenance（来源）**：记录该节点/边来自哪里（`source`）、来源类型
  （`source_type`）、置信度（`confidence`）、时间戳（`timestamp`）。

## 四种记忆资产

| 资产 | 类型 | 作用 |
| --- | --- | --- |
| Chat Memory | episodic | 对话/事件记录 |
| Skill | procedural | 可复用的操作流程 |
| LLM-Wiki | semantic | 蒸馏后的长期事实 |
| Code-Graph | structural | 代码符号与依赖 |

## 可问责性

每条边都带 provenance，因此任意结论都能通过 `trace` 回溯到来源节点，回答
「AI 为什么这么说」。详见 [accountability.md](accountability.md)。
