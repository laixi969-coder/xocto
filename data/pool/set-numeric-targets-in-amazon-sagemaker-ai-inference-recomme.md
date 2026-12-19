---
slug: set-numeric-targets-in-amazon-sagemaker-ai-inference-recomme
name: Set numeric targets in Amazon SageMaker AI inference recommendations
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
url: https://aws.amazon.com/blogs/machine-learning/set-numeric-targets-in-amazon-sagemaker-ai-inference-recommendations/
canonical_url: https://aws.amazon.com/blogs/machine-learning/set-numeric-targets-in-amazon-sagemaker-ai-inference-recommendations
summary: 'Production generative AI workloads usually have a specific requirement: a latency limit for
  90 percent of responses, a minimum throughput at peak, or a cost ceiling per million tokens. Amazon
  SageMaker AI inference recommendations already benchmarks candidate configurations on real GPU instances
  and returns deployment-ready recommendations with measured performance. Until now, though, it could
  only optimize toward a direction: lowest cost, lowest latency, or highest throughput. It couldn’t tell
  you which configuration meets your requirement at the lowest cost. Today, we’re announcing numeric performance
  targets for SageMaker AI inference recommendations. Instead of a direction, you state the number your
  application needs: a latency, throughput, or cost target, such as a 90th-percentile (p90) latency of
  at most 8,500 milliseconds. For each configuration, SageMaker AI reports the measured value, whether
  the target was MET or NOT_MET , and an estimated cost. Configurations that meet your target are ranked
  by cost. If none does, you see the closest options and how far each fell short. Figure 1 shows the difference
  for a model of about 120 billion parameters serving 48 concurrent requests, with a service level objective
  (SLO) of 8.5 seconds at p90. Optimizing for lowest cost returns an option that misses the'
first_seen: '2026-12-19T01:18:32Z'
last_seen: '2026-12-19T01:18:32Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/set-numeric-targets-in-amazon-sagemaker-ai-inference-recommendations/
  seen_at: '2026-12-19T01:18:32Z'
  metrics: {}
  kind: news
---

# Set numeric targets in Amazon SageMaker AI inference recommendations

Production generative AI workloads usually have a specific requirement: a latency limit for 90 percent of responses, a minimum throughput at peak, or a cost ceiling per million tokens. Amazon SageMaker AI inference recommendations already benchmarks candidate configurations on real GPU instances and returns deployment-ready recommendations with measured performance. Until now, though, it could only optimize toward a direction: lowest cost, lowest latency, or highest throughput. It couldn’t tell you which configuration meets your requirement at the lowest cost. Today, we’re announcing numeric performance targets for SageMaker AI inference recommendations. Instead of a direction, you state the number your application needs: a latency, throughput, or cost target, such as a 90th-percentile (p90) latency of at most 8,500 milliseconds. For each configuration, SageMaker AI reports the measured value, whether the target was MET or NOT_MET , and an estimated cost. Configurations that meet your target are ranked by cost. If none does, you see the closest options and how far each fell short. Figure 1 shows the difference for a model of about 120 billion parameters serving 48 concurrent requests, with a service level objective (SLO) of 8.5 seconds at p90. Optimizing for lowest cost returns an option that misses the

## 笔记


