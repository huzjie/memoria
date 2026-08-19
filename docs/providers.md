# LLM Provider

memoria 支持多种 LLM Provider，用于 LLM 抽取等可选功能。

| Provider | 环境变量 | 说明 |
| --- | --- | --- |
| mock | 无 | 离线、确定性，默认 |
| openai | OPENAI_API_KEY | 任意 OpenAI 兼容端点 |
| anthropic | ANTHROPIC_API_KEY | Claude Messages API |
| gemini | GEMINI_API_KEY | Google Gemini |
| ollama | 无 | 本地 http://localhost:11434 |

## 配置

```yaml
providers:
  default: openai
  model: gpt-4o-mini
  openai_base_url: https://api.openai.com/v1
```

密钥一律从环境变量读取，不要写入 `config.yaml`。
