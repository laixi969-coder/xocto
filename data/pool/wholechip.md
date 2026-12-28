---
slug: wholechip
name: WholeChip
builder: barnabycarter
category: 基础层
summary_zh: WholeChip 是一个开源训练项目，面向在苹果芯片上做模型训练的工程师：它接收训练脚本与模型，通过 Swift Metal 4.1 的 FP8 路径执行训练，并附带 M6 探针，最终交付可运行的本地训练实现。基准测试条件与适用范围仍待核验。
inspiration: 趋势是本地训练开始利用苹果芯片的低精度路径，绕开对云端 GPU 的依赖。切入可从面向苹果设备的小规模微调托管服务入手，按训练任务收费，而不是只提供内核库。
summary_en: 'WholeChip is an open-source training project for engineers training models on Apple silicon:
  it takes training scripts and models, runs training through an FP8 path on Swift Metal 4.1, and includes
  M6 probes, delivering a runnable local training implementation. Benchmark conditions and scope remain
  unverified.'
inspiration_en: The trend is that local training starts using low-precision paths on Apple silicon to
  avoid dependence on cloud GPUs. A wedge is a managed small-scale fine-tuning service for Apple devices
  billed per training job rather than only shipping a kernel library.
priority_review: false
project_type: open_source
industries: []
industries_en: []
jobs:
- 在苹果芯片上做模型训练的工程师，处理训练脚本与 Metal 内核，目标是在本地设备上以 FP8 完成训练并缩短单次训练耗时
- 评估本地训练可行性的技术负责人，处理不同框架的训练基准，目标是判断苹果设备能否承担小规模模型训练任务
jobs_en:
- Engineers training models on Apple silicon handle training scripts and Metal kernels to complete FP8
  training locally and shorten each training run
- Technical leads assessing local training feasibility handle training benchmarks across frameworks to
  judge whether Apple devices can handle small-scale model training
regions: []
regions_en: []
open_source: true
url: https://github.com/RavenscarAI/WholeChip
canonical_url: https://github.com/RavenscarAI/WholeChip
summary: Swift Metal 4.1 FP8 training (2.1–2.4× MLX) & M6 probes
first_seen: '2026-12-27T01:30:38Z'
last_seen: '2026-12-28T02:10:13Z'
status: watching
sources:
- hackernews
sightings:
- source: hackernews
  url: https://github.com/RavenscarAI/WholeChip
  seen_at: '2026-12-28T02:10:13Z'
  metrics:
    points: 23
    comments: 5
  kind: product
---

# WholeChip

Swift Metal 4.1 FP8 training (2.1–2.4× MLX) & M6 probes

## 笔记


