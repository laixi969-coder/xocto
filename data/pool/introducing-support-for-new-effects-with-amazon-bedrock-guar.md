---
slug: introducing-support-for-new-effects-with-amazon-bedrock-guar
name: Introducing support for new effects with Amazon Bedrock Guardrails in Amazon Bedrock AgentCore Policy
  authoring
builder: ''
category: ''
summary_zh: ''
inspiration: ''
summary_en: ''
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
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/introducing-support-for-new-effects-with-amazon-bedrock-guardrails-in-amazon-bedrock-agentcore-policy-authoring/
  seen_at: '2026-12-16T09:52:07Z'
  metrics: {}
  kind: news
---

# Introducing support for new effects with Amazon Bedrock Guardrails in Amazon Bedrock AgentCore Policy authoring

AI agents exchange information with tools, other models, and users as they complete tasks. However, tool responses and model-generated replies might include content that runs contrary to policies specified by the designer of the agentic system. We expanded Policy Authoring in Amazon Bedrock AgentCore to help teams express these controls in natural language and translate them into Dogwood policies for enforcement. Policy Authoring already supports tool-input restrictions, temporal constraints, and semantic content checks. With this new launch, you can now use Amazon Bedrock Guardrails to inspect inputs and outputs to supported model inference APIs. You can also check tool outputs before they are passed back to the agent. You can specify how detected content should be handled, interrupting a response stream, withholding an output, or redacting supported types of sensitive information. These policies are precisely represented in the Dogwood governance language and enforced at runtime by the Dogwood monitor. In this post, you will learn more about these new capabilities through examples of natural language policies and their generated Dogwood specifications. We will show how to identify the content a rule applies to and how to distinguish between blocking a request or response and modifying a response. We also show

## 笔记


