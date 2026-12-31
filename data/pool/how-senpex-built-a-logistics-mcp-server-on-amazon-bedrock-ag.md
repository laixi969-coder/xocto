---
slug: how-senpex-built-a-logistics-mcp-server-on-amazon-bedrock-ag
name: Senpex
builder: ''
category: AI + 商业
summary_zh: Senpex 是美加末端配送平台，管理数百名司机与每日数千单。调度员此前需等开发人员写 SQL 才能查哪些订单有 SLA 风险，司机绩效靠手工跟踪。New Math Data 在
  Amazon Bedrock AgentCore 上搭了自然语言查询代理，调度员用日常语言提问，60 秒内拿到答案。是否封装为可对外销售的产品仍待核验。
inspiration: 末端配送调度环节正从"等开发写 SQL"转向自然语言实时查询，SLA 风险判断压到分钟级。切入：不做整套架构，聚焦中型配送商（日单 500–5000）的订单风险预警，按单量卖结果，避开大型平台自研。
summary_en: Senpex (US/Canada last-mile delivery) previously relied on developers to write SQL for SLA
  risk checks; driver tracking was manual. A natural-language agent on Amazon Bedrock AgentCore now answers
  dispatchers' operational questions in under 60 seconds. External product status unconfirmed.
inspiration_en: 'Last-mile dispatch is moving from waiting on developers for SQL to real-time natural-language
  SLA risk checks. Entry: target mid-size operators (500-5,000 daily orders), sell per-order risk alerts
  by result, avoid large platforms building in-house.'
priority_review: false
project_type: ai_transformation
industries:
- 末端配送
- 物流
industries_en:
- Last-mile delivery
- Logistics
jobs:
- 调度员
- 运营经理
jobs_en:
- Dispatchers
- Operations managers
regions:
- 美国
- 加拿大
regions_en:
- United States
- Canada
open_source: false
url: https://aws.amazon.com/blogs/machine-learning/how-senpex-built-a-logistics-mcp-server-on-amazon-bedrock-agentcore/
canonical_url: https://aws.amazon.com/blogs/machine-learning/how-senpex-built-a-logistics-mcp-server-on-amazon-bedrock-agentcore
summary: 'Senpex, a last-mile delivery platform operating across the United States and Canada, built a
  self-serve logistics agent on Amazon Bedrock AgentCore. Its dispatchers now get answers from live operational
  data in plain language, often in under 60 seconds. Senpex manages hundreds of active drivers and thousands
  of daily orders. At that scale, knowing which orders are at risk of breaching their service-level agreement
  (SLA) can decide whether a delivery arrives on time. Before this project, getting that answer meant
  waiting for a developer to write a database query. Senpex’s dispatch and operations teams had no way
  to query operational data without SQL knowledge or developer support, and driver performance tracking
  was manual. In this post, we describe what New Math Data, an AWS Premier Tier Services Partner, built
  for Senpex: a Model Context Protocol (MCP) server on Amazon Bedrock AgentCore. AgentCore is the platform
  to build, connect, and optimize agents at scale, with any framework or model. We share the high-level
  architecture, how Senpex uses each AgentCore capability, and the outcomes Senpex has seen in production.
  Background Senpex’s business depends on meeting delivery SLAs. Delayed or missed deliveries result in
  penalties and customer churn, so SLA compliance ties directly to'
first_seen: '2026-12-31T02:43:23Z'
last_seen: '2026-12-31T02:43:23Z'
status: watching
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/how-senpex-built-a-logistics-mcp-server-on-amazon-bedrock-agentcore/
  seen_at: '2026-12-31T02:43:23Z'
  metrics: {}
  kind: news
---

# Senpex

Senpex, a last-mile delivery platform operating across the United States and Canada, built a self-serve logistics agent on Amazon Bedrock AgentCore. Its dispatchers now get answers from live operational data in plain language, often in under 60 seconds. Senpex manages hundreds of active drivers and thousands of daily orders. At that scale, knowing which orders are at risk of breaching their service-level agreement (SLA) can decide whether a delivery arrives on time. Before this project, getting that answer meant waiting for a developer to write a database query. Senpex’s dispatch and operations teams had no way to query operational data without SQL knowledge or developer support, and driver performance tracking was manual. In this post, we describe what New Math Data, an AWS Premier Tier Services Partner, built for Senpex: a Model Context Protocol (MCP) server on Amazon Bedrock AgentCore. AgentCore is the platform to build, connect, and optimize agents at scale, with any framework or model. We share the high-level architecture, how Senpex uses each AgentCore capability, and the outcomes Senpex has seen in production. Background Senpex’s business depends on meeting delivery SLAs. Delayed or missed deliveries result in penalties and customer churn, so SLA compliance ties directly to

## 笔记


