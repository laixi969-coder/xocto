---
slug: agent-driven-mlops-at-gs-caltex-with-amazon-sagemaker-ai-par
name: GS Caltex
builder: ''
category: ''
summary_zh: 这是 GS Caltex 与 GS Neotek 在炼化工厂内部落地的模型运维改造案例，不是对外销售的独立产品：炼厂工艺工程师和数据科学家持续新增预测产品质量与收率的模型，重复的代码与部署工作被收进统一模板和单一
  Jenkins 流水线，项目间差异化的判断交给基于 Claude Code 的代理，生产部署等不可逆动作仍由人工签字。
inspiration: ''
summary_en: 'This is an internal model-operations overhaul at GS Caltex and GS Neotek, not a standalone
  product sold to others: refinery process engineers and data scientists keep adding models that predict
  product quality and yield, repeated coding and deployment work is consolidated into a standard template
  and a single Jenkins pipeline, project-specific judgment calls go to a Claude Code-based agent, and
  irreversible actions such as production deployments still require human sign-off.'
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
url: https://aws.amazon.com/blogs/machine-learning/agent-driven-mlops-at-gs-caltex-with-amazon-sagemaker-ai-part-2/
canonical_url: https://aws.amazon.com/blogs/machine-learning/agent-driven-mlops-at-gs-caltex-with-amazon-sagemaker-ai-part-2
summary: 'GS Caltex, a Korean energy and petrochemical company, runs machine learning (ML) models on Amazon
  SageMaker AI that predict product quality and yield across its refining and petrochemical processes.
  Process engineers build some of them in Amazon SageMaker Canvas, and data scientists write others in
  code. Their predictions feed real operating decisions at the plant, and new models keep arriving. That
  growth came with a catch: every new model brought its own share of operational work. GS Neotek, an AI
  and cloud solutions company, worked with GS Caltex to break that pattern. Repeated code work and deployment
  now run through a standard template and a single Jenkins pipeline. Judgment calls that differ from project
  to project go to a GitLab issue board and an agent built on Claude Code that calls Anthropic Claude
  models on Amazon Bedrock. Decisions that are hard to undo, such as production deployments, still need
  a human sign-off. When the agent looks up internal AWS resources, it goes through Model Context Protocol
  (MCP) servers hosted in Amazon Bedrock AgentCore runtime, a capability of Amazon Bedrock AgentCore,
  and those servers offer only read tools. As a result, GS Caltex and GS Neotek measured from git history
  that'
first_seen: '2026-12-18T01:31:07Z'
last_seen: '2026-12-18T01:31:07Z'
status: market_context
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/agent-driven-mlops-at-gs-caltex-with-amazon-sagemaker-ai-part-2/
  seen_at: '2026-12-18T01:31:07Z'
  metrics: {}
  kind: news
---

# GS Caltex

GS Caltex, a Korean energy and petrochemical company, runs machine learning (ML) models on Amazon SageMaker AI that predict product quality and yield across its refining and petrochemical processes. Process engineers build some of them in Amazon SageMaker Canvas, and data scientists write others in code. Their predictions feed real operating decisions at the plant, and new models keep arriving. That growth came with a catch: every new model brought its own share of operational work. GS Neotek, an AI and cloud solutions company, worked with GS Caltex to break that pattern. Repeated code work and deployment now run through a standard template and a single Jenkins pipeline. Judgment calls that differ from project to project go to a GitLab issue board and an agent built on Claude Code that calls Anthropic Claude models on Amazon Bedrock. Decisions that are hard to undo, such as production deployments, still need a human sign-off. When the agent looks up internal AWS resources, it goes through Model Context Protocol (MCP) servers hosted in Amazon Bedrock AgentCore runtime, a capability of Amazon Bedrock AgentCore, and those servers offer only read tools. As a result, GS Caltex and GS Neotek measured from git history that

## 笔记


