---
slug: bring-third-party-guardrails-to-your-ai-agents-in-amazon-bed
name: Amazon Bedrock AgentCore
builder: ''
category: ''
summary_zh: AWS 在 Amazon Bedrock AgentCore 的 policy 功能中正式开放第三方护栏，安全团队可把已在用的 Check Point、Netskope、Rubrik、SentinelOne、Zscaler
  检查接入 agent 的提示词、模型回复和工具调用，由平台在动作执行前统一给出允许或拒绝决定。
inspiration: ''
summary_en: AWS has made third-party guardrails generally available in Amazon Bedrock AgentCore policy,
  letting security teams apply their existing Check Point, Netskope, Rubrik, SentinelOne and Zscaler checks
  to agent prompts, model responses and tool interactions, with the platform returning a consistent allow
  or deny decision before actions proceed.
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
url: https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore/
canonical_url: https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore
summary: 'If your security team already uses a provider to catch prompt injection, sensitive data, and
  harmful content, you might want to apply those checks to your AI agents. The hard part is getting that
  provider in front of every agent. Each provider has its own API, credentials, result format, and retry
  behavior. When each agent calls a provider on its own, you repeat the integration work for every agent,
  and you have no single place to apply policy or to see why an action was allowed or denied. In June
  2026, we announced support for Amazon Bedrock Guardrails in AgentCore policy, a capability of Amazon
  Bedrock AgentCore and pre-announced support for third-party guardrail providers . At AWS re:Invent 2026,
  we announced the general availability of third-party guardrails in policy in Amazon Bedrock AgentCore
  . With third-party guardrails, you can apply security checks from providers that you already use to
  prompts, model responses, and tool interactions. AgentCore policy then makes a consistent allow or deny
  decision before selected agent actions proceed. At launch, you can use five providers: Check Point AI
  Guardrails, Netskope AI Guardrails, Rubrik Agent Cloud, SentinelOne Prompt Security, and Zscaler AI
  Guard. We also pre-announced planned support for'
first_seen: '2026-12-24T02:40:00Z'
last_seen: '2026-12-24T02:40:00Z'
status: market_context
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/bring-third-party-guardrails-to-your-ai-agents-in-amazon-bedrock-agentcore/
  seen_at: '2026-12-24T02:40:00Z'
  metrics: {}
  kind: news
---

# Amazon Bedrock AgentCore

If your security team already uses a provider to catch prompt injection, sensitive data, and harmful content, you might want to apply those checks to your AI agents. The hard part is getting that provider in front of every agent. Each provider has its own API, credentials, result format, and retry behavior. When each agent calls a provider on its own, you repeat the integration work for every agent, and you have no single place to apply policy or to see why an action was allowed or denied. In June 2026, we announced support for Amazon Bedrock Guardrails in AgentCore policy, a capability of Amazon Bedrock AgentCore and pre-announced support for third-party guardrail providers . At AWS re:Invent 2026, we announced the general availability of third-party guardrails in policy in Amazon Bedrock AgentCore . With third-party guardrails, you can apply security checks from providers that you already use to prompts, model responses, and tool interactions. AgentCore policy then makes a consistent allow or deny decision before selected agent actions proceed. At launch, you can use five providers: Check Point AI Guardrails, Netskope AI Guardrails, Rubrik Agent Cloud, SentinelOne Prompt Security, and Zscaler AI Guard. We also pre-announced planned support for

## 笔记


