---
slug: ollama-ollama-v04026
name: Ollama
builder: ollama
category: 基础层
summary_zh: 开发者在本地或私有环境运行开源模型时，用 Ollama 拉取模型并通过 OpenAI 兼容接口接入 Claude Code 等编码代理；本次版本让工具调用更可靠、编辑回复后保留提示缓存、长回复流式输出更快，最终拿到可用的代码生成与工具调用结果。
inspiration: 趋势：本地模型运行层正从“能跑起来”转向“能稳定接入编码代理”，工具调用与缓存细节决定它能否留在开发工作流里。切入：面向有数据合规要求的软件团队，卖私有部署的模型运行与代理接入方案，而不是再做一个通用聊天入口。
summary_en: Developers running open models locally or in private environments use Ollama to pull models
  and connect them through OpenAI-compatible APIs to coding agents such as Claude Code; this release makes
  tool calling more reliable, keeps the prompt cache after a reply is edited, and streams long responses
  faster, so users get usable code generation and tool-call results.
inspiration_en: 'Trend: the local model runtime layer is moving from ''it runs'' to ''it plugs reliably
  into coding agents'', where tool-calling and caching details decide whether it stays in the developer
  workflow. Entry: sell private-deployment model runtime and agent connectivity to software teams with
  data-compliance needs, rather than building another general chat entry point.'
priority_review: false
project_type: open_source
industries:
- 软件开发
- 信息技术服务
industries_en:
- Software Development
- IT Services
jobs:
- 开发者在本地或私有环境运行开源模型，并通过 OpenAI 兼容接口接入 Claude Code 等编码代理，完成代码生成与工具调用任务
jobs_en:
- Developers running open models locally or in private environments and connecting them through OpenAI-compatible
  APIs to coding agents such as Claude Code for code generation and tool-calling tasks
regions: []
regions_en: []
open_source: true
url: https://github.com/ollama/ollama/releases/tag/v0.40.26
canonical_url: https://github.com/ollama/ollama/releases/tag/v0.40.26
summary: "## What's Changed\r\n\r\n* More reliable tool calling with Muse Glimmer 1.0 and 1.5 (#20728,\
  \ #20855)\r\n* Faster responses in Claude Code on the MLX runner: the prompt cache is now kept when\
  \ a client edits a reply before sending it back (#20855)\r\n* Faster streaming of long responses through\
  \ the OpenAI-compatible Responses API (#20733)\r\n* `/v1/chat/completions` no longer returns an error\
  \ when an earlier tool call has empty arguments (#20595)\r\n* Fixed the macOS install script failing\
  \ to launch Ollama on some systems (#16640)\r\n* Clearer docs on cloud model authentication (#20763)\r\
  \n\r\n## New Contributors\r\n* @BeauDevCode made their first contribution in https://github.com/ollama/ollama/pull/16640\r\
  \n\r\n**Full Changelog**: https://github.com/ollama/ollama/compare/v0.40.25...v0.40.26"
first_seen: '2026-12-25T02:35:37Z'
last_seen: '2026-12-26T02:21:08Z'
status: queued
sources:
- github
sightings:
- source: github
  url: https://github.com/ollama/ollama/releases/tag/v0.40.26
  seen_at: '2026-12-26T02:21:08Z'
  metrics:
    reactions: 11
  kind: news
---

# Ollama

## What's Changed

* More reliable tool calling with Muse Glimmer 1.0 and 1.5 (#20728, #20855)
* Faster responses in Claude Code on the MLX runner: the prompt cache is now kept when a client edits a reply before sending it back (#20855)
* Faster streaming of long responses through the OpenAI-compatible Responses API (#20733)
* `/v1/chat/completions` no longer returns an error when an earlier tool call has empty arguments (#20595)
* Fixed the macOS install script failing to launch Ollama on some systems (#16640)
* Clearer docs on cloud model authentication (#20763)

## New Contributors
* @BeauDevCode made their first contribution in https://github.com/ollama/ollama/pull/16640

**Full Changelog**: https://github.com/ollama/ollama/compare/v0.40.25...v0.40.26

## 笔记


