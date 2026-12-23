---
slug: zuora-closes-the-agent-optimization-loop-turning-production
name: Zuora
builder: ''
category: ''
summary_zh: 这是 AWS 发布的一则企业案例，不是独立产品：Zuora 的值班工程师用 AI 代理排查数千租户的遥测异常，并把该代理从闭源模型迁到开源权重模型，用生产轨迹做提示优化与强化学习微调。
inspiration: ''
summary_en: 'This is an AWS case study rather than a standalone product: Zuora''s on-call engineers use
  an AI agent to triage telemetry anomalies across thousands of tenants, and moved that agent from a closed
  model to an open-weight model, tuning prompts and fine-tuning with reinforcement learning on production
  traces.'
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
url: https://aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai/
canonical_url: https://aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai
summary: Zuora’s on-call engineers rely on an AI agent to help triage telemetry anomalies across thousands
  of customer tenants, so the agent’s incident recall matters most. Zuora powered this agent with Claude
  Sonnet 4.5 in production. Zuora wanted to run the same agent on Qwen3.6-27B, an open-weight model, to
  fit its requirements for model customization. Getting there required improving the model for a multi-turn,
  tool-using agent without human-labeled data, against a live telemetry database that changed every minute.
  In this post, we show the three steps that Zuora took, starting with a replayable mock environment built
  from production traces. Next, we used Amazon Bedrock AgentCore , a platform to build, connect, and optimize
  agents at scale with any framework or model. With AgentCore optimization recommendations (a capability
  of Amazon Bedrock AgentCore), we improved the agent’s system prompt from traces in AgentCore observability,
  without any training. Finally, we fine-tuned the Qwen3.6-27B model with multi-turn reinforcement learning
  (RL) in Amazon SageMaker AI , a service to build, train, and deploy machine learning models. In Zuora’s
  testing, these steps raised P2 incident recall from 55.6% to 95.7% in offline evaluation and from 45.3%
  to 93.3% in online production evaluation. Zuora’s data stayed within its
first_seen: '2026-12-23T02:21:51Z'
last_seen: '2026-12-23T02:21:51Z'
status: market_context
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai/
  seen_at: '2026-12-23T02:21:51Z'
  metrics: {}
  kind: news
---

# Zuora

Zuora’s on-call engineers rely on an AI agent to help triage telemetry anomalies across thousands of customer tenants, so the agent’s incident recall matters most. Zuora powered this agent with Claude Sonnet 4.5 in production. Zuora wanted to run the same agent on Qwen3.6-27B, an open-weight model, to fit its requirements for model customization. Getting there required improving the model for a multi-turn, tool-using agent without human-labeled data, against a live telemetry database that changed every minute. In this post, we show the three steps that Zuora took, starting with a replayable mock environment built from production traces. Next, we used Amazon Bedrock AgentCore , a platform to build, connect, and optimize agents at scale with any framework or model. With AgentCore optimization recommendations (a capability of Amazon Bedrock AgentCore), we improved the agent’s system prompt from traces in AgentCore observability, without any training. Finally, we fine-tuned the Qwen3.6-27B model with multi-turn reinforcement learning (RL) in Amazon SageMaker AI , a service to build, train, and deploy machine learning models. In Zuora’s testing, these steps raised P2 incident recall from 55.6% to 95.7% in offline evaluation and from 45.3% to 93.3% in online production evaluation. Zuora’s data stayed within its

## 笔记


