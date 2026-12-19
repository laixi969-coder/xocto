---
slug: zword-2
name: zword
builder: sai2fast
category: AI + 开发
summary_zh: 逆向工程师将待分析的编译后二进制文件交给 zword 的 AI 代理，数秒内完成整体反编译；代理以原始字节为据回答控制流、数据结构等提问，用户拿到带字节级溯源的结构化分析结果，替代逐函数手读
  Ghidra 或 IDA 输出的旧步骤。
inspiration: 趋势：AI 代理正在从写代码扩展到读二进制，安全分析工具链被 LLM 驱动的工作流重编，反编译引擎成为可被自然语言直接查询的中间件。切入：面向安全团队和个体逆向工程师的
summary_en: Reverse engineers feed a compiled binary to zword's AI agent, which decompiles the whole file
  in seconds and answers control-flow or data-structure questions with byte-level provenance, replacing
  the manual function-by-function reading of Ghidra or IDA output.
inspiration_en: 'Trend: AI agents are expanding from code generation into binary analysis, turning decompilation
  engines into natural-language-queryable middleware. Entry: sell per-analysis-task pricing to security
  teams or solo reverse engineers; embed into existing SOC/DFIR pipelines so analysts only confirm anomalous
  branches.'
priority_review: false
project_type: open_source
industries:
- 安全与逆向工程
- 软件开发
industries_en:
- security & reverse engineering
- software development
jobs:
- 安全研究员
- 逆向工程师
jobs_en:
- security researchers
- reverse engineers
regions:
- 全球
regions_en:
- global
open_source: true
url: https://zword.to/
canonical_url: https://zword.to
summary: The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every
  answer is backed by the original bytes.
first_seen: '2026-12-09T06:46:25Z'
last_seen: '2026-12-19T01:18:08Z'
status: queued
sources:
- github
sightings:
- source: github
  url: https://zword.to/
  seen_at: '2026-12-19T01:18:08Z'
  metrics:
    stars: 3283
    forks: 404
    open_issues: 19
  kind: product
---

# zword

The reverse engineering engine built for AI agents. Decompile whole binaries in seconds; every answer is backed by the original bytes.

## 笔记


