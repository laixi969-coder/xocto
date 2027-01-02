---
slug: co-op
name: co-op
builder: LeoBernazzoli
category: AI + 开发
summary_zh: 多人在同一仓库使用编码代理并发修改代码时，合并冲突通常在代理写入后才被发现。co-op 是团队自部署的轻量中继插件，在编码代理实际提交代码前拦截潜在冲突，让开发者在代理输出阶段就能修正，省掉事后反复调试。
inspiration: 编码代理从单人工具走向团队协作后，冲突治理会成为下一个刚需环节。切入点是从团队自部署的中继层做写前拦截，而非在模型侧修，窗口在各大代理尚未内置冲突治理时。
summary_en: When multiple devs use coding agents on the same repo, merge conflicts surface after the agent
  writes. co-op is a team-self-hosted relay plugin that intercepts conflicts before the agent commits,
  letting developers fix issues at the output stage rather than debugging post-hoc.
inspiration_en: 'As coding agents shift from solo to team workflows, conflict governance becomes the next
  hard requirement. Entry point: a self-hosted relay layer intercepting before write, not a model-side
  patch. Window: major agents have not yet built in conflict resolution.'
priority_review: false
project_type: open_source
industries:
- 软件研发
industries_en:
- software engineering
jobs:
- 后端开发者
- 工程团队负责人
jobs_en:
- backend developers
- engineering team leads
regions:
- 全球
regions_en:
- global
open_source: true
url: https://leobernazzoli.github.io/co-op/
canonical_url: https://leobernazzoli.github.io/co-op
summary: Catch the merge conflict before your coding agent writes it. Plugin for teams on Claude Code,
  Codex and other coding agents, with a small relay your team runs.
first_seen: '2026-12-30T02:42:29Z'
last_seen: '2027-01-02T02:42:37Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://leobernazzoli.github.io/co-op/
  seen_at: '2027-01-02T02:42:37Z'
  metrics:
    stars: 1033
    forks: 73
    open_issues: 75
  kind: product
---

# co-op

Catch the merge conflict before your coding agent writes it. Plugin for teams on Claude Code, Codex and other coding agents, with a small relay your team runs.

## 笔记


