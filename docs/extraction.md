# 实体/关系抽取

## 规则抽取（默认，离线）

`RuleExtractor` 用正则 + 字典确定性抽取：

- 邮箱、URL、`@用户`、`#话题`
- 技术栈（Python、Neo4j、Kubernetes 等）
- 代码符号（`function(` 模式）
- 组织后缀（Inc/Ltd/公司/实验室）
- 人名（大写字母开头）

关系抽取：同句内实体共现 → `MENTIONS` 边。

## LLM 抽取

在 `config.yaml` 设 `extraction.engine: llm`，会用配置的 provider 调用模型
按 JSON schema 抽取，失败时自动回退到规则抽取。

```yaml
extraction:
  engine: llm
```

## 归一化

`normalize_entity` 负责大小写折叠、别名合并（`LLM` → `large language model`）、
生成稳定 `canonical_id`。
