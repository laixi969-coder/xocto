---
slug: amazon-sagemaker-feature-store-introduces-updaterecord-for-f
name: Amazon SageMaker Feature Store
builder: ''
category: ''
summary_zh: 这是 AWS 对既有托管特征存储服务的一次 API 能力更新，不是独立产品。它让机器学习团队在在线特征存储中按单个特征值增量写入，而不必整条记录读改写；对 AI 应用而言，这降低了实时特征更新的读写开销与实现复杂度，属于平台层能力变化。
inspiration: ''
summary_en: This is an API capability update to AWS's existing managed feature store, not a standalone
  product. It lets machine learning teams write individual feature values incrementally in the online
  store instead of reading and rewriting whole records; for AI applications this lowers read/write overhead
  and implementation complexity for real-time feature updates, a platform-layer change.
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
url: https://aws.amazon.com/blogs/machine-learning/amazon-sagemaker-feature-store-introduces-updaterecord-for-feature-level-writes/
canonical_url: https://aws.amazon.com/blogs/machine-learning/amazon-sagemaker-feature-store-introduces-updaterecord-for-feature-level-writes
summary: Amazon SageMaker Feature Store now supports feature-level writes. With the new UpdateRecord API,
  you can update one or more feature values in a single call without reading or rewriting the entire record.
  It is available for both the Standard (Amazon DynamoDB) and In-Memory (Amazon ElastiCache) online store
  tiers.
first_seen: '2026-09-08T18:29:15Z'
last_seen: '2026-09-10T05:13:54Z'
status: market_context
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/amazon-sagemaker-feature-store-introduces-updaterecord-for-feature-level-writes/
  seen_at: '2026-09-10T05:13:54Z'
  metrics: {}
  kind: news
---

# Amazon SageMaker Feature Store

Amazon SageMaker Feature Store now supports feature-level writes. With the new UpdateRecord API, you can update one or more feature values in a single call without reading or rewriting the entire record. It is available for both the Standard (Amazon DynamoDB) and In-Memory (Amazon ElastiCache) online store tiers.

## 笔记


