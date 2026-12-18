---
slug: efficient-mixture-of-experts-with-speculative-decoding-via-e
name: Efficient Mixture-of-Experts with Speculative Decoding via Expert Coactivation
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
url: https://machinelearning.apple.com/research/efficient-mixture-experts-speculative-decoding
canonical_url: https://machinelearning.apple.com/research/efficient-mixture-experts-speculative-decoding
summary: Mixture-of-Experts (MoE) models are increasingly deployed alongside Speculative Decoding (SD)
  to accelerate inference, but combining the two is challenging. SD improves the inference speed of dense
  models by verifying groups of tokens in parallel. However, the inference speedup for SD with MoEs depends
  heavily on the number of tokens being verified. Using more verification tokens results in more experts
  being transferred from DRAM to the Neural Processing Unit (NPU), which increases the memory transfer
  cost. This negatively impacts model runtime, as memory transfer is typically the bottleneck…
first_seen: '2026-12-18T01:31:07Z'
last_seen: '2026-12-18T01:31:07Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://machinelearning.apple.com/research/efficient-mixture-experts-speculative-decoding
  seen_at: '2026-12-18T01:31:07Z'
  metrics: {}
  kind: news
---

# Efficient Mixture-of-Experts with Speculative Decoding via Expert Coactivation

Mixture-of-Experts (MoE) models are increasingly deployed alongside Speculative Decoding (SD) to accelerate inference, but combining the two is challenging. SD improves the inference speed of dense models by verifying groups of tokens in parallel. However, the inference speedup for SD with MoEs depends heavily on the number of tokens being verified. Using more verification tokens results in more experts being transferred from DRAM to the Neural Processing Unit (NPU), which increases the memory transfer cost. This negatively impacts model runtime, as memory transfer is typically the bottleneck…

## 笔记


