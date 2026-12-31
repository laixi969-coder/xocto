---
slug: amazon-sagemaker-optimized-generative-ai-inference-recommend
name: Amazon SageMaker HyperPod
builder: ''
category: ''
summary_zh: AWS 在自有 GPU 集群服务 HyperPod 上增加了 LLM 推理配置自动推荐：工程团队部署模型后，平台根据实际流量自动确定最优容器、并行度、投机解码、副本数与批大小，免去过去每次换模型或规格都需手动逐项试错的循环。对自托管
  GPU 团队，推理调优人力与 GPU 闲置浪费显著下降，在自有硬件上跑 LLM 的运维门槛降低；对依赖按量计费推理 API 的团队，自托管成本优势进一步扩大，推理服务层的竞争向硬件+调优工具链下沉。
inspiration: ''
summary_en: 'AWS added automated LLM serving-configuration tuning to its HyperPod dedicated-GPU clusters:
  after deploying a model, the platform auto-selects the optimal container, parallelism degree, speculative
  decoding, model-copy count, and batch size based on live traffic, eliminating the manual per-setting
  trial-and-error loop. For teams self-hosting LLMs on owned GPUs, tuning labor and idle-GPU waste drop
  substantially; for teams relying on per-token inference APIs, the cost case for self-hosting strengthens
  further, pushing inference-layer competition toward hardware plus auto-tuning toolchains.'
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
status: market_context
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/amazon-sagemaker-optimized-generative-ai-inference-recommendations-are-now-available-on-your-amazon-sagemaker-hyperpod-clusters/
  seen_at: '2026-12-31T02:43:23Z'
  metrics: {}
  kind: news
---

# Amazon SageMaker HyperPod

You can now find the best way to serve a large language model (LLM) on your own HyperPod cluster, measured against your own traffic, with automated deployment and load testing. When you serve LLMs on an Amazon SageMaker HyperPod cluster, you pay for every instance whether or not your serving setup uses its full capacity. Throughput and response speed depend on five settings you choose per model: the serving container, the number of GPUs one model copy spans (tensor parallelism), whether to use speculative decoding, the number of model copies per instance, and the number of requests each copy takes at once. The best combination changes with the model, instance type, traffic shape and serving software version, so teams that tune by hand find it by trial and error: deploy, load test, change one setting, redeploy. Each round of that loop takes time, even for a small model. In our runs with Llama-3.2-3B-Instruct, a new ml.g7.12xlarge node took 12 minutes before it received its first test request, and load testing three configurations on it took another 58 minutes. A team that tunes by hand waits through rounds like these for every setting it changes, and load tests are also error-prone.

## 笔记


