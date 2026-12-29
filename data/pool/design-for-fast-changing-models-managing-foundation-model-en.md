---
slug: design-for-fast-changing-models-managing-foundation-model-en
name: Amazon Bedrock
builder: ''
category: ''
summary_zh: AWS 于 2026 年 12 月 28 日发表博客，披露 Bedrock 平台的基础模型遵循"Legacy → EOL"生命周期，弃用通知通过 AWS Health 推送。该文档将企业将模型版本视为固定依赖而非版本化组件描述为常见反模式，指出跨区域端点差异（主权、跨区推理选项）会增加迁移复杂度。对
  AI 应用而言，这意味着 Bedrock 上的生产工作负载必须预留模型版本迁移的运维成本，否则一次非预期 EOL 就可能触发跨 20+ 区域的代码重指向，推高交付与维护成本。
inspiration: ''
summary_en: On 28 Dec 2026 AWS published a blog post documenting that foundation models on Amazon Bedrock
  follow a Legacy-to-EOL lifecycle, with deprecation notices delivered through AWS Health. The post identifies
  treating a model version as a fixed dependency rather than a versioned component as a common enterprise
  anti-pattern and notes that per-Region endpoint differences (sovereignty, cross-region inference options)
  compound migration complexity. For AI applications this means production workloads on Bedrock must budget
  for model-version migration operations; an unexpected EOL can force code re-pointing across 20+ Regions,
  raising delivery and maintenance costs.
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
status: market_context
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/design-for-fast-changing-models-managing-foundation-model-end-of-life-on-amazon-bedrock/
  seen_at: '2026-12-29T04:14:29Z'
  metrics: {}
  kind: news
---

# Amazon Bedrock

Picture a team running a customer-facing conversational AI workload on Amazon Bedrock. It is deployed across more than 20 AWS Regions, it serves millions of end users, and it has been pinned to the same foundation model (FM) since it went live more than two years ago. The application works, the model behaves predictably, and nobody has had a reason to touch the model ID in a long time. Then a deprecation notice arrives through AWS Health: the model version the workload depends on is moving to Legacy and will reach End-of-Life (EOL) sooner than the team expected. This unscheduled migration can overwhelm engineering teams, who then work Region by Region to re-point application code. The endpoint can differ per Region depending on sovereignty needs, target model availability, and cross-Region inference options. Someone asks for a root cause analysis of why there “wasn’t more notice,” even though the model had been available for over two years and the clock had, in truth, been running the whole time. We have seen versions of this story play out with real enterprise workloads recently, and there is a pattern: the foundation model was treated as a fixed dependency rather than a versioned component

## 笔记


