---
slug: amazon-sagemaker-optimized-generative-ai-inference-recommend
name: Amazon SageMaker Optimized Generative AI inference recommendations are now available on your Amazon
  SageMaker HyperPod clusters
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
url: https://aws.amazon.com/blogs/machine-learning/amazon-sagemaker-optimized-generative-ai-inference-recommendations-are-now-available-on-your-amazon-sagemaker-hyperpod-clusters/
canonical_url: https://aws.amazon.com/blogs/machine-learning/amazon-sagemaker-optimized-generative-ai-inference-recommendations-are-now-available-on-your-amazon-sagemaker-hyperpod-clusters
summary: 'You can now find the best way to serve a large language model (LLM) on your own HyperPod cluster,
  measured against your own traffic, with automated deployment and load testing. When you serve LLMs on
  an Amazon SageMaker HyperPod cluster, you pay for every instance whether or not your serving setup uses
  its full capacity. Throughput and response speed depend on five settings you choose per model: the serving
  container, the number of GPUs one model copy spans (tensor parallelism), whether to use speculative
  decoding, the number of model copies per instance, and the number of requests each copy takes at once.
  The best combination changes with the model, instance type, traffic shape and serving software version,
  so teams that tune by hand find it by trial and error: deploy, load test, change one setting, redeploy.
  Each round of that loop takes time, even for a small model. In our runs with Llama-3.2-3B-Instruct,
  a new ml.g7.12xlarge node took 12 minutes before it received its first test request, and load testing
  three configurations on it took another 58 minutes. A team that tunes by hand waits through rounds like
  these for every setting it changes, and load tests are also error-prone.'
first_seen: '2026-12-31T02:43:23Z'
last_seen: '2026-12-31T02:43:23Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/amazon-sagemaker-optimized-generative-ai-inference-recommendations-are-now-available-on-your-amazon-sagemaker-hyperpod-clusters/
  seen_at: '2026-12-31T02:43:23Z'
  metrics: {}
  kind: news
---

# Amazon SageMaker Optimized Generative AI inference recommendations are now available on your Amazon SageMaker HyperPod clusters

You can now find the best way to serve a large language model (LLM) on your own HyperPod cluster, measured against your own traffic, with automated deployment and load testing. When you serve LLMs on an Amazon SageMaker HyperPod cluster, you pay for every instance whether or not your serving setup uses its full capacity. Throughput and response speed depend on five settings you choose per model: the serving container, the number of GPUs one model copy spans (tensor parallelism), whether to use speculative decoding, the number of model copies per instance, and the number of requests each copy takes at once. The best combination changes with the model, instance type, traffic shape and serving software version, so teams that tune by hand find it by trial and error: deploy, load test, change one setting, redeploy. Each round of that loop takes time, even for a small model. In our runs with Llama-3.2-3B-Instruct, a new ml.g7.12xlarge node took 12 minutes before it received its first test request, and load testing three configurations on it took another 58 minutes. A team that tunes by hand waits through rounds like these for every setting it changes, and load tests are also error-prone.

## 笔记


