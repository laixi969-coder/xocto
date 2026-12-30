---
slug: blooddb
name: BloodDB
builder: 0xkernveil
category: 基础层
summary_zh: 开发者在调试 AI 代理或维护本地数据时打开 BloodDB，把代理记忆或本地数据存成单文件版本库，用分支、三方合并和向量检索对比或回滚不同版本，最终拿到可合并、可检索的数据版本；具体交付流程仍待核验。
inspiration: 趋势是 AI 代理的记忆与本地数据开始需要版本控制，而不只是向量库。切入可从需要审计和回滚代理状态的开发团队入手，卖点放在可复现的记忆快照与合并，而非通用数据库。
summary_en: Developers debugging AI agents or maintaining local data open BloodDB to store agent memory
  or local data as a single-file versioned repository, using branches, three-way merge and vector search
  to compare or roll back versions and obtain mergeable, searchable data versions; the exact delivery
  workflow remains to be verified.
inspiration_en: The trend is that AI agent memory and local data are beginning to need version control,
  not just vector storage. An entry point is development teams that need to audit and roll back agent
  state, selling reproducible memory snapshots and merges rather than a general-purpose database.
priority_review: false
project_type: open_source
industries: []
industries_en: []
jobs:
- 开发者在调试 AI 代理时，需要回滚或对比代理记忆与本地数据的不同版本，并合并并行修改
jobs_en:
- Developers debugging AI agents need to roll back or compare versions of agent memory and local data
  and merge parallel edits
regions: []
regions_en: []
open_source: true
url: https://github.com/0xkernveil/BloodDB
canonical_url: https://github.com/0xkernveil/BloodDB
summary: Git for local data & AI agent memory — single-file versioned database with branches, 3-way merge,
  exact SIMD vector search & WASM, built in Blood.
first_seen: '2026-12-25T02:35:37Z'
last_seen: '2026-12-30T02:42:29Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://github.com/0xkernveil/BloodDB
  seen_at: '2026-12-30T02:42:29Z'
  metrics:
    stars: 153
    forks: 11
    open_issues: 2
  kind: product
---

# BloodDB

Git for local data & AI agent memory — single-file versioned database with branches, 3-way merge, exact SIMD vector search & WASM, built in Blood.

## 笔记


