---
slug: introducing-amazon-bedrock-managed-agents-for-openai-preview
name: Amazon Bedrock Managed Agents for OpenAI
builder: ''
category: ''
summary_zh: AWS 把 OpenAI Codex 代理循环作为托管服务上架 Bedrock，开发者可跳过自建运行时、会话持久化和沙箱的运维工作，直接用 AWS 身份权限运行 OpenAI 模型驱动的长周期代理。对已依赖
  AWS 基础设施但想接入 OpenAI 模型的团队，代理部署的工程门槛降低；对 OpenAI 自身平台策略，意味着其 Codex 框架的运行时不再绑定单一云厂商。
inspiration: ''
summary_en: AWS now hosts OpenAI's Codex agent loop as a managed service on Bedrock, letting developers
  skip building and maintaining agent runtimes, session persistence, and sandboxes while reusing AWS identity
  and permissions. For teams already on AWS but wanting OpenAI models, the engineering barrier for long-running
  agents drops; for OpenAI, its Codex harness runtime is no longer locked to a single cloud vendor.
inspiration_en: ''
priority_review: false
project_type: new_application
industries: []
industries_en: []
jobs: []
jobs_en: []
regions: []
regions_en: []
open_source: false
url: https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-managed-agents-for-openai-preview/
canonical_url: https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-managed-agents-for-openai-preview
summary: 'With Amazon Bedrock Managed Agents for OpenAI (BMA), you can build and run stateful, long-running
  agents with OpenAI models. Inference and session state stay on Amazon Bedrock, tool execution stays
  on compute you control, and your existing identity and permissions apply. Building an agent usually
  means writing and running the agent loop, establishing a safe place for it to run code, and maintaining
  storage for its sessions. BMA provides that loop as a managed offering, running OpenAI’s Codex harness
  on Amazon Bedrock. In this post, we explain what an agent is and show how BMA works through one representative
  example: an invoice that initially arrives 15% over its approved purchase order. An agent checks it,
  then checks it again in the same session when the supplier later corrects it. Then, we walk you through
  starting your first agent and session . What an agent is, and why run it managed A model answers a single
  question. An agent works through a task: it asks the model for the next step, takes that step with a
  tool, reads the result, and repeats until the task is done. Around that loop are the parts that make
  an agent yours: Instructions that describe'
first_seen: '2026-12-29T04:14:29Z'
last_seen: '2026-12-29T04:14:29Z'
status: market_context
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/introducing-amazon-bedrock-managed-agents-for-openai-preview/
  seen_at: '2026-12-29T04:14:29Z'
  metrics: {}
  kind: news
---

# Amazon Bedrock Managed Agents for OpenAI

With Amazon Bedrock Managed Agents for OpenAI (BMA), you can build and run stateful, long-running agents with OpenAI models. Inference and session state stay on Amazon Bedrock, tool execution stays on compute you control, and your existing identity and permissions apply. Building an agent usually means writing and running the agent loop, establishing a safe place for it to run code, and maintaining storage for its sessions. BMA provides that loop as a managed offering, running OpenAI’s Codex harness on Amazon Bedrock. In this post, we explain what an agent is and show how BMA works through one representative example: an invoice that initially arrives 15% over its approved purchase order. An agent checks it, then checks it again in the same session when the supplier later corrects it. Then, we walk you through starting your first agent and session . What an agent is, and why run it managed A model answers a single question. An agent works through a task: it asks the model for the next step, takes that step with a tool, reads the result, and repeats until the task is done. Around that loop are the parts that make an agent yours: Instructions that describe

## 笔记


