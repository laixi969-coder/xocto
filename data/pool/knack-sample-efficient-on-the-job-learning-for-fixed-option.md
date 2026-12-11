---
slug: knack-sample-efficient-on-the-job-learning-for-fixed-option
name: 'Knack: Sample-Efficient On-the-Job Learning for Fixed-Option and Ranking Tasks'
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
url: https://machinelearning.apple.com/research/knack-sample-efficient-learning
canonical_url: https://machinelearning.apple.com/research/knack-sample-efficient-learning
summary: Small language models rarely run production decisions because they trail large models without
  fine-tuning. Yet parameter count mainly limits knowledge and single-pass depth limits multi-step reasoning.
  For classification, tagging and reranking, a 0.8B model’s pretrained features already suffice and need
  only supervision. We present Knack (Qwen3.5-0.8B), which learns online while serving inputs with no
  human labels. System 1 fetches 50 candidates from a frozen layer-7 bank, aligns them via a contextualizer,
  and ranks all 50 in one pass, while an asynchronous teacher labels a shift-aware subset…
first_seen: '2026-12-11T11:35:16Z'
last_seen: '2026-12-11T11:35:16Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://machinelearning.apple.com/research/knack-sample-efficient-learning
  seen_at: '2026-12-11T11:35:16Z'
  metrics: {}
  kind: news
---

# Knack: Sample-Efficient On-the-Job Learning for Fixed-Option and Ranking Tasks

Small language models rarely run production decisions because they trail large models without fine-tuning. Yet parameter count mainly limits knowledge and single-pass depth limits multi-step reasoning. For classification, tagging and reranking, a 0.8B model’s pretrained features already suffice and need only supervision. We present Knack (Qwen3.5-0.8B), which learns online while serving inputs with no human labels. System 1 fetches 50 candidates from a frozen layer-7 bank, aligns them via a contextualizer, and ranks all 50 in one pass, while an asynchronous teacher labels a shift-aware subset…

## 笔记


