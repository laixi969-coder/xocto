---
slug: author-dogwood-policies-in-your-coding-agent-for-amazon-bedr
name: Author Dogwood policies in your coding agent for Amazon Bedrock AgentCore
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
url: https://aws.amazon.com/blogs/machine-learning/author-dogwood-policies-in-your-coding-agent-for-amazon-bedrock-agentcore/
canonical_url: https://aws.amazon.com/blogs/machine-learning/author-dogwood-policies-in-your-coding-agent-for-amazon-bedrock-agentcore
summary: 'Developers often write policy rules while they build an agent on Amazon Bedrock AgentCore ,
  an agentic platform for building, deploying, and operating highly effective agents securely at scale.
  To enforce those rules, you first turn them into policies for AgentCore policy , a capability of Amazon
  Bedrock AgentCore that evaluates them against the tool calls that an agent makes through the AgentCore
  gateway . These policies are expressed in Dogwood , an open-source governance language, which goes beyond
  checking a single call: it can also express controls across time, such as rate limits, prerequisites,
  and cumulative caps. Policy Authoring , a managed feature of AgentCore policy, converts a natural language
  policy document into Dogwood policies, as we described in our earlier post . The writing-agentcore-policy
  skill brings the same translation into the coding agent session where you build the agent. You give
  the skill a policy document or a single rule, and you point it at your AgentCore gateway or your tool
  schema files. The skill reads the tools, splits the rules into atomic rules, and identifies which ones
  map to the tool schema and the policy language. It writes a policy for each rule that maps, and it'
first_seen: '2026-12-23T02:21:51Z'
last_seen: '2026-12-23T02:21:51Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/author-dogwood-policies-in-your-coding-agent-for-amazon-bedrock-agentcore/
  seen_at: '2026-12-23T02:21:51Z'
  metrics: {}
  kind: news
---

# Author Dogwood policies in your coding agent for Amazon Bedrock AgentCore

Developers often write policy rules while they build an agent on Amazon Bedrock AgentCore , an agentic platform for building, deploying, and operating highly effective agents securely at scale. To enforce those rules, you first turn them into policies for AgentCore policy , a capability of Amazon Bedrock AgentCore that evaluates them against the tool calls that an agent makes through the AgentCore gateway . These policies are expressed in Dogwood , an open-source governance language, which goes beyond checking a single call: it can also express controls across time, such as rate limits, prerequisites, and cumulative caps. Policy Authoring , a managed feature of AgentCore policy, converts a natural language policy document into Dogwood policies, as we described in our earlier post . The writing-agentcore-policy skill brings the same translation into the coding agent session where you build the agent. You give the skill a policy document or a single rule, and you point it at your AgentCore gateway or your tool schema files. The skill reads the tools, splits the rules into atomic rules, and identifies which ones map to the tool schema and the policy language. It writes a policy for each rule that maps, and it

## 笔记


