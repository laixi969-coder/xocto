---
slug: what-if-your-data-analytics-agent-can-learn-in-between-reque
name: What if your data analytics agent can learn in between requests?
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
url: https://blog.github.com/ai-and-ml/github-copilot/qubot-season-two-how-githubs-in-house-analytics-agent-learned-to-dream/
canonical_url: https://blog.github.com/ai-and-ml/github-copilot/qubot-season-two-how-githubs-in-house-analytics-agent-learned-to-dream
summary: Earlier this year, we built a Copilot-powered analytics agent to retrieve data and make it easy
  for teams to self-serve their own data and insights. A curated context layer helped the agent, which
  we call Qubot, answer questions about GitHub’s data warehouse more accurately and three times faster
  in our experiments. We cover this in depth in our first post about Qubot . But some of the most useful
  context lived outside the catalog. It was in the queries Hubbers wrote every day and in Qubot’s own
  session logs, where the same errors and retries kept showing up. Searching months of history for every
  question would add too much time and cost. So we built two automated learning loops that run between
  requests. This is our first step toward a self-improving agent. Here’s how we built both loops, how
  we decide which lessons to carry forward, and how much better Qubot got at answering the hard questions.
  Why we built two learning loops These automations run separately from Qubot's user-driven tasks, allowing
  them to search through more history than Qubot could while responding to a user request. Both learning
  loops produce context artifacts, but every artifact must follow three core
first_seen: '2026-12-23T02:21:51Z'
last_seen: '2026-12-23T02:21:51Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://blog.github.com/ai-and-ml/github-copilot/qubot-season-two-how-githubs-in-house-analytics-agent-learned-to-dream/
  seen_at: '2026-12-23T02:21:51Z'
  metrics: {}
  kind: news
---

# What if your data analytics agent can learn in between requests?

Earlier this year, we built a Copilot-powered analytics agent to retrieve data and make it easy for teams to self-serve their own data and insights. A curated context layer helped the agent, which we call Qubot, answer questions about GitHub’s data warehouse more accurately and three times faster in our experiments. We cover this in depth in our first post about Qubot . But some of the most useful context lived outside the catalog. It was in the queries Hubbers wrote every day and in Qubot’s own session logs, where the same errors and retries kept showing up. Searching months of history for every question would add too much time and cost. So we built two automated learning loops that run between requests. This is our first step toward a self-improving agent. Here’s how we built both loops, how we decide which lessons to carry forward, and how much better Qubot got at answering the hard questions. Why we built two learning loops These automations run separately from Qubot's user-driven tasks, allowing them to search through more history than Qubot could while responding to a user request. Both learning loops produce context artifacts, but every artifact must follow three core

## 笔记


