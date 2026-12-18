---
slug: where-to-split-large-models-across-gpu-nodes-part-1-training
name: 'Where to split large models across GPU nodes, Part 1: Training'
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
url: https://aws.amazon.com/blogs/machine-learning/where-to-split-large-models-across-gpu-nodes-part-1-training/
canonical_url: https://aws.amazon.com/blogs/machine-learning/where-to-split-large-models-across-gpu-nodes-part-1-training
summary: 'When a training job spans more than one GPU node, part of every step waits on the network, and
  every GPU waits with it. In our internal tests on two p5en.48xlarge nodes, one choice of layout cost
  the same model 47 percent of its throughput, and a silent fallback from Elastic Fabric Adapter (EFA)
  to TCP sockets cost 64 percent. As a cluster grows, some of its nodes also sit closer together in the
  network than others. How much the network costs depends on two decisions you control: how you split
  the model across GPUs (the layout) and which nodes the job runs on (the placement). On these nodes,
  layout decided almost everything, and placement almost nothing. In this first of two posts, you build
  a placement-aware workflow for multi-node training on Amazon Elastic Kubernetes Service (Amazon EKS)
  and Amazon SageMaker HyperPod , with Slurm on HyperPod or AWS ParallelCluster as the alternative. The
  second post applies the workflow to inference, where the answers differ. Solution overview The solution
  turns those two decisions into five steps that you apply to every multi-node training job. Two of them,
  verifying the transport and choosing the layout, carry most of the gain. The'
first_seen: '2026-12-18T01:31:07Z'
last_seen: '2026-12-18T01:31:07Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/where-to-split-large-models-across-gpu-nodes-part-1-training/
  seen_at: '2026-12-18T01:31:07Z'
  metrics: {}
  kind: news
---

# Where to split large models across GPU nodes, Part 1: Training

When a training job spans more than one GPU node, part of every step waits on the network, and every GPU waits with it. In our internal tests on two p5en.48xlarge nodes, one choice of layout cost the same model 47 percent of its throughput, and a silent fallback from Elastic Fabric Adapter (EFA) to TCP sockets cost 64 percent. As a cluster grows, some of its nodes also sit closer together in the network than others. How much the network costs depends on two decisions you control: how you split the model across GPUs (the layout) and which nodes the job runs on (the placement). On these nodes, layout decided almost everything, and placement almost nothing. In this first of two posts, you build a placement-aware workflow for multi-node training on Amazon Elastic Kubernetes Service (Amazon EKS) and Amazon SageMaker HyperPod , with Slurm on HyperPod or AWS ParallelCluster as the alternative. The second post applies the workflow to inference, where the answers differ. Solution overview The solution turns those two decisions into five steps that you apply to every multi-node training job. Two of them, verifying the transport and choosing the layout, carry most of the gain. The

## 笔记


