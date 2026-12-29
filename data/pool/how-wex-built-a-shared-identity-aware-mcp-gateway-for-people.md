---
slug: how-wex-built-a-shared-identity-aware-mcp-gateway-for-people
name: How WEX built a shared, identity-aware MCP Gateway for people and agents with Amazon Bedrock AgentCore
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
url: https://aws.amazon.com/blogs/machine-learning/how-wex-built-a-shared-identity-aware-mcp-gateway-for-people-and-agents-with-amazon-bedrock-agentcore/
canonical_url: https://aws.amazon.com/blogs/machine-learning/how-wex-built-a-shared-identity-aware-mcp-gateway-for-people-and-agents-with-amazon-bedrock-agentcore
summary: 'This post is co-written with Dan DeLauro from WEX. When an AI agent opens a Jira ticket, searches
  a shared drive, or runs a Splunk query, a security team needs to know whose identity made that call
  and how it was proven. For a regulated financial technology company, a shared service account is not
  an acceptable answer. WEX is a global leader in intelligent payment solutions serving the mobility,
  corporate payments, and benefits industries. Today, nearly 6,500 team members, along with a growing
  number of AI agents, reach enterprise systems through one shared Model Context Protocol (MCP) service
  built on Amazon Bedrock AgentCore. AgentCore is a service to build, connect, and optimize agents at
  scale, with any framework or model. Requests are designed to carry an identity issued by Okta, the WEX
  enterprise identity provider, and calls that act on a person’s behalf run with that person’s own permissions.
  In this post, we share how WEX and AWS Professional Services built the WEX MCP Gateway on AgentCore
  gateway, a capability of Amazon Bedrock AgentCore, and AgentCore identity. We cover the architecture,
  a single governed tool call, how WEX onboards new services, and results and lessons from production.
  The challenge: From'
first_seen: '2026-12-29T04:14:29Z'
last_seen: '2026-12-29T04:14:29Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/how-wex-built-a-shared-identity-aware-mcp-gateway-for-people-and-agents-with-amazon-bedrock-agentcore/
  seen_at: '2026-12-29T04:14:29Z'
  metrics: {}
  kind: news
---

# How WEX built a shared, identity-aware MCP Gateway for people and agents with Amazon Bedrock AgentCore

This post is co-written with Dan DeLauro from WEX. When an AI agent opens a Jira ticket, searches a shared drive, or runs a Splunk query, a security team needs to know whose identity made that call and how it was proven. For a regulated financial technology company, a shared service account is not an acceptable answer. WEX is a global leader in intelligent payment solutions serving the mobility, corporate payments, and benefits industries. Today, nearly 6,500 team members, along with a growing number of AI agents, reach enterprise systems through one shared Model Context Protocol (MCP) service built on Amazon Bedrock AgentCore. AgentCore is a service to build, connect, and optimize agents at scale, with any framework or model. Requests are designed to carry an identity issued by Okta, the WEX enterprise identity provider, and calls that act on a person’s behalf run with that person’s own permissions. In this post, we share how WEX and AWS Professional Services built the WEX MCP Gateway on AgentCore gateway, a capability of Amazon Bedrock AgentCore, and AgentCore identity. We cover the architecture, a single governed tool call, how WEX onboards new services, and results and lessons from production. The challenge: From

## 笔记


