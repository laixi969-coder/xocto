---
slug: design-for-fast-changing-models-managing-foundation-model-en
name: 'Design for fast-changing models: Managing foundation model end-of-life on Amazon Bedrock'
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
url: https://aws.amazon.com/blogs/machine-learning/design-for-fast-changing-models-managing-foundation-model-end-of-life-on-amazon-bedrock/
canonical_url: https://aws.amazon.com/blogs/machine-learning/design-for-fast-changing-models-managing-foundation-model-end-of-life-on-amazon-bedrock
summary: 'Picture a team running a customer-facing conversational AI workload on Amazon Bedrock. It is
  deployed across more than 20 AWS Regions, it serves millions of end users, and it has been pinned to
  the same foundation model (FM) since it went live more than two years ago. The application works, the
  model behaves predictably, and nobody has had a reason to touch the model ID in a long time. Then a
  deprecation notice arrives through AWS Health: the model version the workload depends on is moving to
  Legacy and will reach End-of-Life (EOL) sooner than the team expected. This unscheduled migration can
  overwhelm engineering teams, who then work Region by Region to re-point application code. The endpoint
  can differ per Region depending on sovereignty needs, target model availability, and cross-Region inference
  options. Someone asks for a root cause analysis of why there “wasn’t more notice,” even though the model
  had been available for over two years and the clock had, in truth, been running the whole time. We have
  seen versions of this story play out with real enterprise workloads recently, and there is a pattern:
  the foundation model was treated as a fixed dependency rather than a versioned component'
first_seen: '2026-12-29T04:14:29Z'
last_seen: '2026-12-29T04:14:29Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/design-for-fast-changing-models-managing-foundation-model-end-of-life-on-amazon-bedrock/
  seen_at: '2026-12-29T04:14:29Z'
  metrics: {}
  kind: news
---

# Design for fast-changing models: Managing foundation model end-of-life on Amazon Bedrock

Picture a team running a customer-facing conversational AI workload on Amazon Bedrock. It is deployed across more than 20 AWS Regions, it serves millions of end users, and it has been pinned to the same foundation model (FM) since it went live more than two years ago. The application works, the model behaves predictably, and nobody has had a reason to touch the model ID in a long time. Then a deprecation notice arrives through AWS Health: the model version the workload depends on is moving to Legacy and will reach End-of-Life (EOL) sooner than the team expected. This unscheduled migration can overwhelm engineering teams, who then work Region by Region to re-point application code. The endpoint can differ per Region depending on sovereignty needs, target model availability, and cross-Region inference options. Someone asks for a root cause analysis of why there “wasn’t more notice,” even though the model had been available for over two years and the clock had, in truth, been running the whole time. We have seen versions of this story play out with real enterprise workloads recently, and there is a pattern: the foundation model was treated as a fixed dependency rather than a versioned component

## 笔记


