---
slug: ollama-ollama-v04025
name: Ollama
builder: ollama
category: 基础层
summary_zh: 开发者在本地或私有环境部署开源模型时，用 Ollama 拉取模型并在终端或桌面窗口对话，也可通过 :cloud 后缀调用云端模型；运维人员在无头 Linux 服务器上配置模型服务并完成登录授权。本次版本让
  mlxrunner 支持 Mistral 5 量化主干导入与草稿解码，并跳过无头环境打开浏览器的步骤。
inspiration: 趋势：开源模型本地运行与私有部署的入口正在被标准化，模型导入、量化与无头服务器授权逐步变成基础设施能力。切入：面向有数据合规要求的中小团队，从“私有环境模型服务部署与运维”这一环节进入，按部署与运维服务收费，而不是再做一个聊天界面。
summary_en: Developers deploying open models locally or in private environments use Ollama to pull models
  and chat from a terminal or desktop window, or call cloud models via the :cloud suffix; operations staff
  configure model services and complete sign-in on headless Linux servers. This release adds Mistral 5
  quantized trunk import and draft decoding to mlxrunner and skips opening a browser in headless environments.
inspiration_en: 'Trend: the entry point for running open models locally and in private deployments is
  being standardized, with model import, quantization and headless server authorization becoming infrastructure
  capabilities. Entry: target small and mid-sized teams with data-compliance needs, starting from private-environment
  model service deployment and operations, charging for deployment and operations services rather than
  building another chat interface.'
priority_review: false
project_type: open_source
industries:
- 软件与信息技术服务
industries_en:
- Software and IT services
jobs:
- 开发者在本地或私有环境部署开源模型，为内部应用提供推理接口
- 运维人员在无头 Linux 服务器上配置模型服务并完成登录授权
jobs_en:
- Developers deploy open models locally or in private environments to serve inference APIs for internal
  applications
- Operations staff configure model services and complete sign-in authorization on headless Linux servers
regions: []
regions_en: []
open_source: true
url: https://github.com/ollama/ollama/releases/tag/v0.40.25
canonical_url: https://github.com/ollama/ollama/releases/tag/v0.40.25
summary: "## What's Changed\r\n* mlxrunner: draft the next block behind a lone verification by @jaingaurav\
  \ in https://github.com/ollama/ollama/pull/20590\r\n* mlxrunner: add NemoChonk (Mistral 5) with quantized\
  \ trunk import by @jaingaurav in https://github.com/ollama/ollama/pull/20649\r\n* cmd: skip opening\
  \ a browser for signin on headless Linux by @BruceMacD in https://github.com/ollama/ollama/pull/20662\r\
  \n* mlxrunner: tokenize message text that spells a control token as text by @jaingaurav in https://github.com/ollama/ollama/pull/20661\r\
  \n* llama.cpp: version bump b13494 by @pdevine in https://github.com/ollama/ollama/pull/20676\r\n* Add\
  \ muse-glimmer-1.5 by @pdevine in https://github.com/ollama/ollama/pull/20680\r\n\r\n\r\n**Full Changelog**:\
  \ https://github.com/ollama/ollama/compare/v0.40.24...v0.40.25-rc0"
first_seen: '2026-12-20T00:58:27Z'
last_seen: '2026-12-22T03:20:37Z'
status: queued
sources:
- github
sightings:
- source: github
  url: https://github.com/ollama/ollama/releases/tag/v0.40.25
  seen_at: '2026-12-22T03:20:37Z'
  metrics:
    reactions: 21
  kind: news
---

# Ollama

## What's Changed
* mlxrunner: draft the next block behind a lone verification by @jaingaurav in https://github.com/ollama/ollama/pull/20590
* mlxrunner: add NemoChonk (Mistral 5) with quantized trunk import by @jaingaurav in https://github.com/ollama/ollama/pull/20649
* cmd: skip opening a browser for signin on headless Linux by @BruceMacD in https://github.com/ollama/ollama/pull/20662
* mlxrunner: tokenize message text that spells a control token as text by @jaingaurav in https://github.com/ollama/ollama/pull/20661
* llama.cpp: version bump b13494 by @pdevine in https://github.com/ollama/ollama/pull/20676
* Add muse-glimmer-1.5 by @pdevine in https://github.com/ollama/ollama/pull/20680


**Full Changelog**: https://github.com/ollama/ollama/compare/v0.40.24...v0.40.25-rc0

## 笔记


