---
slug: enforce-content-safety-with-guardrails-with-policy-in-amazon
name: Enforce content safety with guardrails with Policy in Amazon Bedrock AgentCore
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
url: https://aws.amazon.com/blogs/machine-learning/enforce-content-safety-with-guardrails-with-policy-in-amazon-bedrock-agentcore/
canonical_url: https://aws.amazon.com/blogs/machine-learning/enforce-content-safety-with-guardrails-with-policy-in-amazon-bedrock-agentcore
summary: When you deploy agents, content safety is a shared concern across every component, from the model
  to the tools and the gateway that connects them. With Policy in Amazon Bedrock AgentCore you can enforce
  guardrails at the gateway boundary, evaluating requests and tool outputs before they reach your agent,
  without adding agent code. In this post, you learn how to enforce content safety on an agent and a tool
  behind an AgentCore Gateway, a capability of Amazon Bedrock AgentCore. We use AWS Cloud Development
  Kit (AWS CDK) to deploy a stack in your AWS account. The stack includes an agent runtime and its code,
  the gateway with both targets and their schemas, the policy engine, all seven policies, and the log
  deliveries for inspecting guardrail and policy decisions. Solution overview Policy in AgentCore is an
  authorization capability that controls which actions an AI agent is authorized to take. Enhancing policies
  with guardrails extends that control to the content of those actions, effectively making content safety
  an authorization decision. When using Amazon Bedrock Guardrails natively in Policy in AgentCore, the
  policy engine evaluates the input of every call to an Amazon Bedrock AgentCore Gateway target. That
  target can be a tool,
first_seen: '2026-12-08T07:43:35Z'
last_seen: '2026-12-08T07:43:35Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/enforce-content-safety-with-guardrails-with-policy-in-amazon-bedrock-agentcore/
  seen_at: '2026-12-08T07:43:35Z'
  metrics: {}
  kind: news
---

# Enforce content safety with guardrails with Policy in Amazon Bedrock AgentCore

When you deploy agents, content safety is a shared concern across every component, from the model to the tools and the gateway that connects them. With Policy in Amazon Bedrock AgentCore you can enforce guardrails at the gateway boundary, evaluating requests and tool outputs before they reach your agent, without adding agent code. In this post, you learn how to enforce content safety on an agent and a tool behind an AgentCore Gateway, a capability of Amazon Bedrock AgentCore. We use AWS Cloud Development Kit (AWS CDK) to deploy a stack in your AWS account. The stack includes an agent runtime and its code, the gateway with both targets and their schemas, the policy engine, all seven policies, and the log deliveries for inspecting guardrail and policy decisions. Solution overview Policy in AgentCore is an authorization capability that controls which actions an AI agent is authorized to take. Enhancing policies with guardrails extends that control to the content of those actions, effectively making content safety an authorization decision. When using Amazon Bedrock Guardrails natively in Policy in AgentCore, the policy engine evaluates the input of every call to an Amazon Bedrock AgentCore Gateway target. That target can be a tool,

## 笔记


