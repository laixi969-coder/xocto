---
slug: agentic-os-how-aws-quick-runs-and-coordinates-agents
name: 'Agentic OS: How AWS Quick runs and coordinates agents'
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
url: https://aws.amazon.com/blogs/machine-learning/agentic-os-how-aws-quick-runs-and-coordinates-agents/
canonical_url: https://aws.amazon.com/blogs/machine-learning/agentic-os-how-aws-quick-runs-and-coordinates-agents
summary: In the first post of this series, Taxonomy of agentic primitives in AWS Quick , we described
  the primitives that Quick is built from. Those primitives are an agent that does the work, a trigger
  that starts it, and capabilities that give it what it needs. This post is about the system that runs
  these agents. As we built Quick, we kept asking how agents can work on their own for as long as a job
  takes, keep their work when the user closes the laptop, and coordinate when they share a job. For example,
  some requests keep an agent busy for 10 minutes, and the user can close the window and still get the
  result. When an agent needs an answer from a person, which can take an hour, the rest of the work does
  not wait. Operating systems solved this for programs long ago. A program that waits for input is set
  aside until the input arrives, and a program that crashes does not take the others down. We built the
  layer that runs Quick agents the same way and call it the agentic OS. We then released it as open source
  as part of Strands Agents and
first_seen: '2026-12-08T07:43:35Z'
last_seen: '2026-12-08T07:43:35Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/agentic-os-how-aws-quick-runs-and-coordinates-agents/
  seen_at: '2026-12-08T07:43:35Z'
  metrics: {}
  kind: news
---

# Agentic OS: How AWS Quick runs and coordinates agents

In the first post of this series, Taxonomy of agentic primitives in AWS Quick , we described the primitives that Quick is built from. Those primitives are an agent that does the work, a trigger that starts it, and capabilities that give it what it needs. This post is about the system that runs these agents. As we built Quick, we kept asking how agents can work on their own for as long as a job takes, keep their work when the user closes the laptop, and coordinate when they share a job. For example, some requests keep an agent busy for 10 minutes, and the user can close the window and still get the result. When an agent needs an answer from a person, which can take an hour, the rest of the work does not wait. Operating systems solved this for programs long ago. A program that waits for input is set aside until the input arrives, and a program that crashes does not take the others down. We built the layer that runs Quick agents the same way and call it the agentic OS. We then released it as open source as part of Strands Agents and

## 笔记


