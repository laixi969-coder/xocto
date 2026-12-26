---
slug: baremetalllm
name: baremetal.llm
builder: quanliew28
category: 基础层
summary_zh: 开发者把一台 POCO F3 手机去掉 Linux 和 Android，用 Rust 内核直接启动到 Qwen3.5 推理；同一套代码也能在 QEMU 和电脑上跑。它交付的是一个可复现的裸机推理实验，具体性能与可用性仍待核验。
inspiration: 趋势是模型推理正被压到操作系统之下，手机、车机等受限设备可能不再依赖完整系统栈。切入可从设备厂商或嵌入式团队入手，把裸机推理做成可量化的端侧部署方案，但当前只是实验，尚无付费或采用信号。
summary_en: A developer boots a POCO F3 phone straight into Qwen3.5 inference with a Rust kernel, removing
  Linux and Android; the same code runs in QEMU and on a computer. It delivers a reproducible bare-metal
  inference experiment, with performance and usability still unverified.
inspiration_en: The trend is inference being pushed below the operating system, so constrained devices
  such as phones and car head units may no longer need a full OS stack. An entry point is device makers
  or embedded teams seeking a measurable on-device deployment, but this is still an experiment with no
  payment or adoption signal.
priority_review: false
project_type: open_source
industries:
- 消费电子
- 嵌入式系统
industries_en:
- Consumer Electronics
- Embedded Systems
jobs:
- 在无操作系统的手机上本地运行大模型推理
jobs_en:
- Running local LLM inference on a phone without an operating system
regions: []
regions_en: []
open_source: true
url: https://github.com/quanliew28/baremetal.llm
canonical_url: https://github.com/quanliew28/baremetal.llm
summary: We deleted the operating system and the phone still runs an LLM. 🔥 No Linux. No Android. Just
  a Rust kernel that boots a POCO F3 straight into Qwen3.5. Also runs in QEMU, as an Android app and on
  your computer.
first_seen: '2026-12-23T02:21:15Z'
last_seen: '2026-12-26T02:21:08Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://github.com/quanliew28/baremetal.llm
  seen_at: '2026-12-26T02:21:08Z'
  metrics:
    stars: 246
    forks: 29
    open_issues: 1
  kind: product
---

# baremetal.llm

We deleted the operating system and the phone still runs an LLM. 🔥 No Linux. No Android. Just a Rust kernel that boots a POCO F3 straight into Qwen3.5. Also runs in QEMU, as an Android app and on your computer.

## 笔记


