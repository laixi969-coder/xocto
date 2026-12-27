---
slug: veloxml-deploy
name: veloxml-deploy
builder: paguasmar
category: 基础层
summary_zh: veloxml-deploy 是一个开源部署项目，面向需要在 AWS 上运行开源大模型的工程师：它接收模型与部署配置，在 AWS 上拉起推理环境，并在无人使用时缩容到零，最终交付一套可自托管的部署方案。具体支持的模型范围、缩容延迟与计费效果仍待核验。
inspiration: 趋势是自托管推理开始把“闲置即停”当作默认成本控制手段，而不是长期常驻 GPU。切入可从有间歇性推理需求的小团队或内部工具入手，卖按实际运行时长计费的托管部署，而不是卖部署脚本本身。
summary_en: 'veloxml-deploy is an open-source deployment project for engineers who need to run open-source
  LLMs on AWS: it takes a model and deployment configuration, brings up an inference environment on AWS,
  and scales to zero when idle, delivering a self-hostable deployment setup. Supported models, scale-down
  latency and billing impact remain unverified.'
inspiration_en: The trend is that self-hosted inference treats scale-to-zero as a default cost control
  rather than keeping GPUs always on. A wedge is intermittent inference for small teams or internal tools,
  selling managed deployment billed by actual runtime rather than selling the deployment scripts.
priority_review: false
project_type: open_source
industries: []
industries_en: []
jobs:
- 负责模型部署的工程师在需要按需运行开源大模型时，处理 AWS 上的部署配置与闲置实例，目标是让推理环境在无人使用时停止计费
- 小团队技术负责人在评估自托管大模型成本时，处理模型权重、实例规格与扩缩容策略，目标是判断自建是否比调用托管 API 更可控
jobs_en:
- Deployment engineers running open-source LLMs on demand handle AWS deployment configuration and idle
  instances so inference environments stop billing when unused
- Small-team technical leads evaluating self-hosted LLM costs handle model weights, instance sizing and
  scaling policy to judge whether self-hosting is more controllable than hosted APIs
regions: []
regions_en: []
open_source: true
url: https://github.com/paguasmar/veloxml-deploy
canonical_url: https://github.com/paguasmar/veloxml-deploy
summary: Self-host open-source LLMs on AWS with scale-to-zero
first_seen: '2026-09-09T04:07:26Z'
last_seen: '2026-09-10T05:13:24Z'
status: watching
sources:
- hackernews
sightings:
- source: hackernews
  url: https://github.com/paguasmar/veloxml-deploy
  seen_at: '2026-09-10T05:13:24Z'
  metrics:
    points: 7
    comments: 5
  kind: product
---

# veloxml-deploy

Self-host open-source LLMs on AWS with scale-to-zero

## 笔记


