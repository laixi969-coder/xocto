---
slug: where-to-split-large-models-across-gpu-nodes-part-2-inferenc
name: 'Where to split large models across GPU nodes, Part 2: Inference'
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
url: https://aws.amazon.com/blogs/machine-learning/where-to-split-large-models-across-gpu-nodes-part-2-inference/
canonical_url: https://aws.amazon.com/blogs/machine-learning/where-to-split-large-models-across-gpu-nodes-part-2-inference
summary: 'When you serve large language models (LLMs) across GPU nodes, the microseconds the network adds
  reach your users, because generating each token waits on a chain of small messages. In Part 1 , you
  built a placement-aware workflow for multi-node training, where layout decided almost everything and
  placement almost nothing. Inference turns that around. Layout shows up in time per token, and in some
  layouts placement does too. In this post, you apply the workflow to inference on GPU nodes connected
  by Elastic Fabric Adapter (EFA), from deciding whether to span a model at all to keeping each serving
  replica close together on Amazon Elastic Kubernetes Service (Amazon EKS) and Amazon SageMaker HyperPod
  . Solution overview The solution is a decision path for serving one model on more than one node: Replicate
  if it fits – If the weights and the KV cache your traffic needs fit on one node, run one copy per node.
  Pipeline across, tensor inside – If the model doesn’t fit, put pipeline parallelism between nodes and
  keep tensor parallelism inside each one. Go wide on experts only when you must – Run expert parallelism
  across nodes with DeepEP V2 on EFA’s GPU-initiated backend. Disaggregate for'
first_seen: '2026-12-18T01:31:07Z'
last_seen: '2026-12-18T01:31:07Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/where-to-split-large-models-across-gpu-nodes-part-2-inference/
  seen_at: '2026-12-18T01:31:07Z'
  metrics: {}
  kind: news
---

# Where to split large models across GPU nodes, Part 2: Inference

When you serve large language models (LLMs) across GPU nodes, the microseconds the network adds reach your users, because generating each token waits on a chain of small messages. In Part 1 , you built a placement-aware workflow for multi-node training, where layout decided almost everything and placement almost nothing. Inference turns that around. Layout shows up in time per token, and in some layouts placement does too. In this post, you apply the workflow to inference on GPU nodes connected by Elastic Fabric Adapter (EFA), from deciding whether to span a model at all to keeping each serving replica close together on Amazon Elastic Kubernetes Service (Amazon EKS) and Amazon SageMaker HyperPod . Solution overview The solution is a decision path for serving one model on more than one node: Replicate if it fits – If the weights and the KV cache your traffic needs fit on one node, run one copy per node. Pipeline across, tensor inside – If the model doesn’t fit, put pipeline parallelism between nodes and keep tensor parallelism inside each one. Go wide on experts only when you must – Run expert parallelism across nodes with DeepEP V2 on EFA’s GPU-initiated backend. Disaggregate for

## 笔记


