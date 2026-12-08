---
slug: how-telia-scales-team-owned-ai-agents-on-amazon-bedrock-agen
name: How Telia scales team-owned AI agents on Amazon Bedrock AgentCore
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
url: https://aws.amazon.com/blogs/machine-learning/how-telia-scales-team-owned-ai-agents-on-amazon-bedrock-agentcore/
canonical_url: https://aws.amazon.com/blogs/machine-learning/how-telia-scales-team-owned-ai-agents-on-amazon-bedrock-agentcore
summary: 'This post was co-written with Tomas Brimor, Technical Engineering Manager at Telia. Fewer than
  half of enterprise AI proofs of concept make it to production: 46 percent, according to IDC research
  for the Lenovo CIO Playbook 2026 . One design flaw might stall many of the rest: a single agent, built
  by one central team, that must understand everyone’s data and hold everyone’s permissions. The engineering
  organization behind Telia Play , Telia’s TV and streaming service, took the opposite route. The team
  that owns a domain builds the agent for that domain, and an orchestration layer sits in front of them.
  Every team keeps its own trust boundary, and every hop verifies the user’s identity again. The first
  domain agent helped bring support effort down by close to 90 percent from its peak, with a potential
  return of about 3.3 times its run cost. This post shows how Telia built it and what you can reuse. That
  agent went from a whiteboard in December 2025 to daily production by late May 2026. The Enrichment &
  Platform API team built it on Amazon Bedrock AgentCore , a platform to build, connect, and optimize
  agents at scale, with any framework or model.'
first_seen: '2026-12-08T07:43:35Z'
last_seen: '2026-12-08T07:43:35Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/how-telia-scales-team-owned-ai-agents-on-amazon-bedrock-agentcore/
  seen_at: '2026-12-08T07:43:35Z'
  metrics: {}
  kind: news
---

# How Telia scales team-owned AI agents on Amazon Bedrock AgentCore

This post was co-written with Tomas Brimor, Technical Engineering Manager at Telia. Fewer than half of enterprise AI proofs of concept make it to production: 46 percent, according to IDC research for the Lenovo CIO Playbook 2026 . One design flaw might stall many of the rest: a single agent, built by one central team, that must understand everyone’s data and hold everyone’s permissions. The engineering organization behind Telia Play , Telia’s TV and streaming service, took the opposite route. The team that owns a domain builds the agent for that domain, and an orchestration layer sits in front of them. Every team keeps its own trust boundary, and every hop verifies the user’s identity again. The first domain agent helped bring support effort down by close to 90 percent from its peak, with a potential return of about 3.3 times its run cost. This post shows how Telia built it and what you can reuse. That agent went from a whiteboard in December 2025 to daily production by late May 2026. The Enrichment & Platform API team built it on Amazon Bedrock AgentCore , a platform to build, connect, and optimize agents at scale, with any framework or model.

## 笔记


