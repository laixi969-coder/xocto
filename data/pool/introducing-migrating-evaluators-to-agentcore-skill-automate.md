---
slug: introducing-migrating-evaluators-to-agentcore-skill-automate
name: Amazon Bedrock AgentCore Evaluations
builder: ''
category: ''
summary_zh: AWS 为 Amazon Bedrock AgentCore Evaluations 推出迁移技能，帮助团队把已有评估脚本转成平台支持的自定义评估器。这是平台能力更新，不是独立产品。
inspiration: ''
summary_en: AWS released a migration skill for Amazon Bedrock AgentCore Evaluations that helps teams convert
  existing evaluation scripts into platform-supported custom evaluators. This is a platform capability
  update, not a standalone product.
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
url: https://aws.amazon.com/blogs/machine-learning/introducing-migrating-evaluators-to-agentcore-skill-automated-migration-of-custom-evaluators-to-amazon-bedrock-agentcore/
canonical_url: https://aws.amazon.com/blogs/machine-learning/introducing-migrating-evaluators-to-agentcore-skill-automated-migration-of-custom-evaluators-to-amazon-bedrock-agentcore
summary: 'Amazon Bedrock AgentCore Evaluations , a capability of Amazon Bedrock AgentCore, supports four
  kinds of evaluators: built-in evaluators, managed third-party evaluators from open-source libraries
  such as DeepEval, custom LLM-as-a-Judge, and custom code-based evaluators. When built-in or managed
  third-party evaluators cover the agent behavior you care about, use them directly. But what makes an
  agent good or bad varies widely from one use case to the next. Agentic applications often embed domain
  knowledge and best practices that generic metrics can’t capture, so many teams build highly customized
  evaluators of their own. AgentCore Evaluations hosts these as custom LLM-as-a-Judge or custom code-based
  evaluators, and the AgentCore Python SDK and CLI provide the building blocks to create them. What remains
  is the last mile from your existing evaluation script to those building blocks, which comes down to
  a few details for each evaluator: Choosing the evaluator type – Decide whether each evaluator fits custom
  LLM-as-a-Judge or a code-based evaluator. A multi-step judge forced into a single prompt scores differently.
  Matching the input format – AgentCore evaluators read OpenTelemetry (OTel) session spans, such as those
  emitted by AWS Distro for OpenTelemetry (ADOT) instrumentation. The context, reference answer, and tool
  calls each have a defined'
first_seen: '2026-12-23T02:21:51Z'
last_seen: '2026-12-23T02:21:51Z'
status: market_context
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/introducing-migrating-evaluators-to-agentcore-skill-automated-migration-of-custom-evaluators-to-amazon-bedrock-agentcore/
  seen_at: '2026-12-23T02:21:51Z'
  metrics: {}
  kind: news
---

# Amazon Bedrock AgentCore Evaluations

Amazon Bedrock AgentCore Evaluations , a capability of Amazon Bedrock AgentCore, supports four kinds of evaluators: built-in evaluators, managed third-party evaluators from open-source libraries such as DeepEval, custom LLM-as-a-Judge, and custom code-based evaluators. When built-in or managed third-party evaluators cover the agent behavior you care about, use them directly. But what makes an agent good or bad varies widely from one use case to the next. Agentic applications often embed domain knowledge and best practices that generic metrics can’t capture, so many teams build highly customized evaluators of their own. AgentCore Evaluations hosts these as custom LLM-as-a-Judge or custom code-based evaluators, and the AgentCore Python SDK and CLI provide the building blocks to create them. What remains is the last mile from your existing evaluation script to those building blocks, which comes down to a few details for each evaluator: Choosing the evaluator type – Decide whether each evaluator fits custom LLM-as-a-Judge or a code-based evaluator. A multi-step judge forced into a single prompt scores differently. Matching the input format – AgentCore evaluators read OpenTelemetry (OTel) session spans, such as those emitted by AWS Distro for OpenTelemetry (ADOT) instrumentation. The context, reference answer, and tool calls each have a defined

## 笔记


