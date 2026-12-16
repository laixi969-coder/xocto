---
slug: amda
name: AMDA
builder: cleett
category: 基础层
summary_zh: 开发者在只有 AMD GPU 的机器上运行依赖 CUDA 的现有程序时，可用 AMDA 尝试直接执行 CUDA 二进制文件，而不先安装 ROCm；项目宣称约 10 MB、纯 Rust
  实现，实际兼容范围和交付结果仍待核验。
inspiration: 趋势是 AMD GPU 的可用性受 CUDA 生态锁定，兼容层成为降低迁移成本的关键；切入可从需要复用 CUDA 程序的中小团队或推理部署环节进入，卖兼容性验证与支持，而非重做
  GPU 硬件。
summary_en: When developers run existing CUDA-dependent programs on AMD-only machines, AMDA lets them
  try executing CUDA binaries directly without installing ROCm first; the project claims a roughly 10
  MB pure-Rust implementation, while actual compatibility and delivery results remain to be verified.
inspiration_en: The trend is that AMD GPU usability is constrained by CUDA ecosystem lock-in, making compatibility
  layers key to lowering migration costs; an entry point is small teams or inference deployment steps
  that need to reuse CUDA programs, selling compatibility validation and support rather than GPU hardware.
priority_review: false
project_type: open_source
industries:
- 软件开发
- 人工智能基础设施
industries_en:
- Software development
- AI infrastructure
jobs:
- 开发者在只有 AMD GPU 的机器上运行依赖 CUDA 的现有程序时，用 AMDA 尝试直接执行二进制文件，避免先重写或移植代码
jobs_en:
- Developers running existing CUDA-dependent programs on AMD-only machines use AMDA to try executing binaries
  directly instead of rewriting or porting code first
regions: []
regions_en: []
open_source: true
url: https://github.com/cleett/amda
canonical_url: https://github.com/cleett/amda
summary: Run CUDA Binaries on AMD GPUs Without ROCm (10 MB, Pure Rust)
first_seen: '2026-12-16T09:51:31Z'
last_seen: '2026-12-16T09:51:31Z'
status: watching
sources:
- hackernews
sightings:
- source: hackernews
  url: https://github.com/cleett/amda
  seen_at: '2026-12-16T09:51:31Z'
  metrics:
    points: 171
    comments: 46
  kind: product
---

# AMDA

Run CUDA Binaries on AMD GPUs Without ROCm (10 MB, Pure Rust)

## 笔记


