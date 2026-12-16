---
slug: introducing-support-for-new-effects-with-amazon-bedrock-guar
name: Amazon Bedrock AgentCore Policy authoring
builder: ''
category: ''
summary_zh: AWS 于 2026年12月15日扩展 Amazon Bedrock AgentCore 的策略编写功能，让团队用自然语言描述控制规则并转成 Dogwood 策略，同时接入 Bedrock
  Guardrails 检查模型输入输出与工具返回内容，可选择中断响应流、扣留输出或脱敏敏感信息。这是云平台治理能力的更新而非独立应用；对 AI 应用而言，它把代理运行时的内容管控从自建代码转为平台策略，可能降低合规交付成本，但实际采用与效果尚无公开数据。
inspiration: ''
summary_en: On December 15, 2026, AWS expanded Policy Authoring in Amazon Bedrock AgentCore, letting teams
  express controls in natural language that translate into Dogwood policies, and added Bedrock Guardrails
  to inspect model inputs and outputs and tool responses, with options to interrupt a response stream,
  withhold an output, or redact sensitive information. This is a cloud platform governance update, not
  a standalone application; for AI apps it moves agent runtime content control from custom code to platform
  policy, potentially lowering compliance delivery cost, though adoption and effectiveness data are not
  public.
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
url: https://aws.amazon.com/blogs/machine-learning/introducing-support-for-new-effects-with-amazon-bedrock-guardrails-in-amazon-bedrock-agentcore-policy-authoring/
canonical_url: https://aws.amazon.com/blogs/machine-learning/introducing-support-for-new-effects-with-amazon-bedrock-guardrails-in-amazon-bedrock-agentcore-policy-authoring
summary: AI agents exchange information with tools, other models, and users as they complete tasks. However,
  tool responses and model-generated replies might include content that runs contrary to policies specified
  by the designer of the agentic system. We expanded Policy Authoring in Amazon Bedrock AgentCore to help
  teams express these controls in natural language and translate them into Dogwood policies for enforcement.
  Policy Authoring already supports tool-input restrictions, temporal constraints, and semantic content
  checks. With this new launch, you can now use Amazon Bedrock Guardrails to inspect inputs and outputs
  to supported model inference APIs. You can also check tool outputs before they are passed back to the
  agent. You can specify how detected content should be handled, interrupting a response stream, withholding
  an output, or redacting supported types of sensitive information. These policies are precisely represented
  in the Dogwood governance language and enforced at runtime by the Dogwood monitor. In this post, you
  will learn more about these new capabilities through examples of natural language policies and their
  generated Dogwood specifications. We will show how to identify the content a rule applies to and how
  to distinguish between blocking a request or response and modifying a response. We also show
first_seen: '2026-12-16T09:52:07Z'
last_seen: '2026-12-16T09:52:07Z'
status: market_context
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/introducing-support-for-new-effects-with-amazon-bedrock-guardrails-in-amazon-bedrock-agentcore-policy-authoring/
  seen_at: '2026-12-16T09:52:07Z'
  metrics: {}
  kind: news
---

# Amazon Bedrock AgentCore Policy authoring

AI agents exchange information with tools, other models, and users as they complete tasks. However, tool responses and model-generated replies might include content that runs contrary to policies specified by the designer of the agentic system. We expanded Policy Authoring in Amazon Bedrock AgentCore to help teams express these controls in natural language and translate them into Dogwood policies for enforcement. Policy Authoring already supports tool-input restrictions, temporal constraints, and semantic content checks. With this new launch, you can now use Amazon Bedrock Guardrails to inspect inputs and outputs to supported model inference APIs. You can also check tool outputs before they are passed back to the agent. You can specify how detected content should be handled, interrupting a response stream, withholding an output, or redacting supported types of sensitive information. These policies are precisely represented in the Dogwood governance language and enforced at runtime by the Dogwood monitor. In this post, you will learn more about these new capabilities through examples of natural language policies and their generated Dogwood specifications. We will show how to identify the content a rule applies to and how to distinguish between blocking a request or response and modifying a response. We also show

## 笔记


