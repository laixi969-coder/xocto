---
slug: no-human-no-browser-no-problem-governed-model-access-with-am
name: Amazon Bedrock AgentCore
builder: ''
category: ''
summary_zh: 企业将编码代理从开发者笔记本迁移到 CI 流水线、工单触发或自治软件工厂后，代理需要独立机器身份而非交互凭证来调用模型。Bedrock AgentCore 的 gateway inference
  targets 让代理经企业 LLM 网关统一鉴权（对接 IdP），运维团队在同一入口完成成本封顶、权限收束与调用审计，使无人值守的安全补丁自动应用和数据记录处理流程在合规框架内可落地。（推断：该能力将缩短自治代理从
  PoC 到生产部署的合规周期。）
inspiration: ''
summary_en: 'As coding agents move off developer laptops into CI pipelines, ticket-triggered workflows,
  and autonomous software factories, they need independent machine identities rather than interactive
  credentials to call models. Bedrock AgentCore gateway inference targets let agents authenticate through
  the enterprise LLM gateway (tied to the IdP), giving ops teams one entry point for cost caps, access
  control, and call auditing—making unattended security-patch auto-apply and data-record processing deployable
  inside compliance guardrails. (Inference: this shortens the compliance cycle from agent PoC to production.)'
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
url: https://aws.amazon.com/blogs/machine-learning/no-human-no-browser-no-problem-governed-model-access-with-amazon-bedrock-agentcore/
canonical_url: https://aws.amazon.com/blogs/machine-learning/no-human-no-browser-no-problem-governed-model-access-with-amazon-bedrock-agentcore
summary: 'Coding agents have moved beyond the developer’s laptop. Today they also run unattended in remote
  environments: inside autonomous agentic software factories, in continuous integration (CI) pipelines,
  or in response to a ticket or a failing test. The related post Hosting coding agents on Amazon Bedrock
  AgentCore shows how to give these agents a safe place to run. This post covers the other half: how they
  get governed access to the models that power them through Amazon Bedrock AgentCore gateway inference
  targets . Large enterprises often route model traffic through a central large language model (LLM) gateway
  that authenticates every caller against the enterprise identity provider (IdP). This includes model
  calls from coding agents. Among other things, this gives the operations team one place to observe and
  control usage, for example cost control, access control, or auditing. When an agent runs unattended,
  for example in a CI pipeline that applies the fix from a newly published security advisory, or in a
  workflow that processes incoming data records, it needs its own machine identity, separate from the
  identity of any human who might invoke it. Nothing in the flow and in the connection with the LLM gateway
  can depend on an interactive,'
first_seen: '2026-12-30T02:42:49Z'
last_seen: '2026-12-30T02:42:49Z'
status: market_context
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/no-human-no-browser-no-problem-governed-model-access-with-amazon-bedrock-agentcore/
  seen_at: '2026-12-30T02:42:49Z'
  metrics: {}
  kind: news
---

# Amazon Bedrock AgentCore

Coding agents have moved beyond the developer’s laptop. Today they also run unattended in remote environments: inside autonomous agentic software factories, in continuous integration (CI) pipelines, or in response to a ticket or a failing test. The related post Hosting coding agents on Amazon Bedrock AgentCore shows how to give these agents a safe place to run. This post covers the other half: how they get governed access to the models that power them through Amazon Bedrock AgentCore gateway inference targets . Large enterprises often route model traffic through a central large language model (LLM) gateway that authenticates every caller against the enterprise identity provider (IdP). This includes model calls from coding agents. Among other things, this gives the operations team one place to observe and control usage, for example cost control, access control, or auditing. When an agent runs unattended, for example in a CI pipeline that applies the fix from a newly published security advisory, or in a workflow that processes incoming data records, it needs its own machine identity, separate from the identity of any human who might invoke it. Nothing in the flow and in the connection with the LLM gateway can depend on an interactive,

## 笔记


