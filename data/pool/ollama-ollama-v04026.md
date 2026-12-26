---
slug: ollama-ollama-v04026
name: Ollama
builder: ollama
category: 基础层
summary_zh: 开发者在本地或私有环境运行开源模型时，通过 Ollama 启动模型并暴露 OpenAI 兼容接口，把 Claude Code 等编码代理接到本地模型上；本次版本让工具调用更可靠、编辑回复后仍保留提示缓存，并修复
  macOS 安装后无法启动的问题，最终拿到可用的本地推理服务。
inspiration: 趋势：本地推理层正在把“模型可跑”推进到“代理可稳定调用”，工具调用可靠性和提示缓存成为竞争点。切入：面向有数据合规要求的软件团队，把本地模型与编码代理的接入、缓存和故障恢复打包成可交付的私有部署方案，按部署或支持收费。
summary_en: Developers running open-source models locally or in private environments use Ollama to launch
  models and expose an OpenAI-compatible API, connecting coding agents such as Claude Code to local models.
  This release makes tool calling more reliable, keeps the prompt cache after a reply is edited, and fixes
  the macOS install script failing to launch, yielding a usable local inference service.
inspiration_en: 'Trend: the local inference layer is moving from ''the model runs'' to ''agents can call
  it reliably'', with tool-calling reliability and prompt caching becoming competitive points. Entry:
  for software teams with data-compliance requirements, package local-model-to-coding-agent integration,
  caching and failure recovery into a deliverable private deployment sold by deployment or support.'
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
- Developers run open-source models locally or in private environments and connect them through an OpenAI-compatible
  API to coding agents such as Claude Code for code generation and tool-calling tasks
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
status: pending_filter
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


