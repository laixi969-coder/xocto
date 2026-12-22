---
slug: ollama-ollama-v04025
name: Ollama
builder: ollama
category: 基础层
summary_zh: 开发者在本地或私有服务器上部署开源模型时，用 Ollama 拉取并运行模型、通过 API 供内部应用调用；本次版本让 mlxrunner 在单次验证后预起草下一块、支持 NemoChonk
  量化主干导入，并修复无头 Linux 登录时误开浏览器的问题。
inspiration: 趋势：本地与私有化模型运行层正把推理加速、新模型导入和服务器部署细节做成默认能力，模型能力被抹平后，价值转向部署与运维体验。切入：面向有数据合规要求的行业（医疗、法律、金融）做私有模型部署与运维服务，按部署或托管收费，而非再做一个通用运行器。
summary_en: Developers deploying open models locally or on private servers use Ollama to pull and run
  models and expose an API for internal applications; this release lets mlxrunner draft the next block
  behind a single verification, adds quantized trunk import for NemoChonk, and fixes browser launch during
  headless Linux sign-in.
inspiration_en: 'Trend: the local and private model runtime layer is turning inference acceleration, new-model
  import and server deployment details into defaults; as model capability commoditizes, value shifts to
  deployment and operations experience. Entry: offer private model deployment and operations for compliance-heavy
  sectors such as healthcare, legal and finance, priced per deployment or managed service rather than
  building another generic runtime.'
priority_review: false
project_type: open_source
industries:
- 软件与信息技术服务
industries_en:
- Software and IT Services
jobs:
- 开发者在本地或私有环境部署开源模型，为内部应用提供推理接口
- 运维人员在无头 Linux 服务器上配置模型服务并完成登录授权
jobs_en:
- Developers deploying open models locally or in private environments to serve inference APIs for internal
  applications
- Operations staff configuring model services and completing sign-in on headless Linux servers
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
status: pending_filter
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


