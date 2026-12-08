---
slug: optimize-biomedical-database-agents-on-agentcore-with-reinfo
name: Optimize biomedical database agents on AgentCore with reinforcement learning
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
url: https://aws.amazon.com/blogs/machine-learning/optimize-biomedical-database-agents-on-agentcore-with-reinforcement-learning/
canonical_url: https://aws.amazon.com/blogs/machine-learning/optimize-biomedical-database-agents-on-agentcore-with-reinforcement-learning
summary: A biomedical research question can require a sequence of database queries to identify a phenotype,
  locate a study, and inspect candidate genes or variants. Many of these tasks share database schemas,
  query patterns, and evidence requirements. These recurring database tasks offer an opportunity to train
  a smaller model for a well-defined workflow. After it’s trained, the specialized model can handle requests
  that would otherwise require frontier-model inference, allowing the frontier model to focus on broader
  research planning, analysis, and scientific synthesis. We explored this pattern with two biomedical
  database agents on tasks from Biomni . Amazon Bedrock AgentCore is a platform to build, connect, and
  optimize agents at scale, with any framework or model. Using the AgentCore RL Toolkit (ART) and AgentCore
  runtime, a capability of Amazon Bedrock AgentCore , we trained two database agents built with Strands
  and powered by Qwen3.6-27B. One agent queries Open Targets and the other queries GWAS Catalog. We exposed
  the trained agents as Model Context Protocol (MCP) tools so teams can plug them into their existing
  agents. The main agent submits a complete database task in natural language and receives an answer with
  supporting evidence. Each database agent handles query construction, follow-up retrieval, and
first_seen: '2026-12-08T07:43:35Z'
last_seen: '2026-12-08T07:43:35Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/optimize-biomedical-database-agents-on-agentcore-with-reinforcement-learning/
  seen_at: '2026-12-08T07:43:35Z'
  metrics: {}
  kind: news
---

# Optimize biomedical database agents on AgentCore with reinforcement learning

A biomedical research question can require a sequence of database queries to identify a phenotype, locate a study, and inspect candidate genes or variants. Many of these tasks share database schemas, query patterns, and evidence requirements. These recurring database tasks offer an opportunity to train a smaller model for a well-defined workflow. After it’s trained, the specialized model can handle requests that would otherwise require frontier-model inference, allowing the frontier model to focus on broader research planning, analysis, and scientific synthesis. We explored this pattern with two biomedical database agents on tasks from Biomni . Amazon Bedrock AgentCore is a platform to build, connect, and optimize agents at scale, with any framework or model. Using the AgentCore RL Toolkit (ART) and AgentCore runtime, a capability of Amazon Bedrock AgentCore , we trained two database agents built with Strands and powered by Qwen3.6-27B. One agent queries Open Targets and the other queries GWAS Catalog. We exposed the trained agents as Model Context Protocol (MCP) tools so teams can plug them into their existing agents. The main agent submits a complete database task in natural language and receives an answer with supporting evidence. Each database agent handles query construction, follow-up retrieval, and

## 笔记


