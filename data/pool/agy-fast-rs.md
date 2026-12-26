---
slug: agy-fast-rs
name: agy-fast-rs
builder: PyModel
category: AI + 开发
summary_zh: 使用 Google Antigravity 的开发者需要让代理读取和修改代码时，可安装 agy-fast-rs，由插件把搜索、编辑、读取和检查合并为更少调用；具体交付和人工确认环节仍待核验。
inspiration: 趋势是代理开发工具开始优化调用次数与 token 消耗；切入可面向使用 Antigravity 的团队，按节省的调用或 token 计费，但需先证明批量执行不牺牲代码修改准确性。
summary_en: Developers using Google Antigravity can install agy-fast-rs when an agent needs to read and
  modify code; the plugin batches searches, edits, reads, and checks into fewer calls. The exact deliverables
  and human confirmation still need verification.
inspiration_en: The trend is agent development tools optimizing call counts and token consumption. A possible
  entry is teams using Antigravity, charged by calls or tokens saved, but batched execution must first
  be shown not to reduce code-edit accuracy.
priority_review: false
project_type: open_source
industries: []
industries_en: []
jobs:
- 使用 Google Antigravity 的开发者需要让代理读取和修改代码时，通过插件批量执行搜索、编辑、读取和检查
jobs_en:
- Developers using Google Antigravity need an agent to read and modify code, using the plugin to batch
  searches, edits, reads, and checks
regions: []
regions_en: []
open_source: true
url: https://pymodel.github.io/agy-fast-rs/
canonical_url: https://pymodel.github.io/agy-fast-rs
summary: 'Pure-Rust MCP server and plugin for Google Antigravity (App, IDE, agy CLI). Batches searches,
  edits, reads and checks into fewer calls. Benchmarked: outlines use 93% fewer tokens than raw file reads,
  symbol slices 85% fewer; warm 4-query search 20.7x faster and 74% less RAM than the TypeScript agy-fast.
  No Node.js.'
first_seen: '2026-12-24T02:39:28Z'
last_seen: '2026-12-26T02:21:08Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://pymodel.github.io/agy-fast-rs/
  seen_at: '2026-12-26T02:21:08Z'
  metrics:
    stars: 132
    forks: 5
    open_issues: 1
  kind: product
---

# agy-fast-rs

Pure-Rust MCP server and plugin for Google Antigravity (App, IDE, agy CLI). Batches searches, edits, reads and checks into fewer calls. Benchmarked: outlines use 93% fewer tokens than raw file reads, symbol slices 85% fewer; warm 4-query search 20.7x faster and 74% less RAM than the TypeScript agy-fast. No Node.js.

## 笔记


