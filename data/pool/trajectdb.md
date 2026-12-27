---
slug: trajectdb
name: trajectdb
builder: future-agi
category: 基础层
summary_zh: AI 应用团队在调试或评测 agent 时，把多轮对话轨迹、语音和多模态遥测写入 trajectdb，再按最多 2000 个属性检索、回放并用于 RLVR 或评测。用户最终拿到可查询的轨迹库和评测数据；具体部署方式与交付流程仍待核验。
inspiration: 趋势是 agent 的可观测与评测数据正从日志文件变成专门的数据层。切入可从需要长期留存轨迹的 agent 平台或强化学习团队入手，卖托管存储与评测数据服务，而非只做开源库。
summary_en: AI application teams debugging or evaluating agents write multi-turn trajectories, voice,
  and multimodal telemetry into trajectdb, then query and replay them across up to 2000 attributes for
  RLVR or evaluation. Users get a queryable trace store and evaluation data; deployment and delivery details
  remain unverified.
inspiration_en: The trend is that agent observability and evaluation data is moving from log files to
  a dedicated data layer. A possible entry is agent platforms or RL teams that need long-term trace retention,
  selling managed storage and evaluation data services rather than only an open-source library.
priority_review: false
project_type: open_source
industries: []
industries_en: []
jobs:
- AI 应用团队在调试或评测 agent 时，需要保存并回放多轮轨迹、语音与多模态遥测数据
- 强化学习与评测工程师需要按宽属性检索历史轨迹，以复现失败案例并构建训练或评测集
jobs_en:
- AI application teams debugging or evaluating agents need to store and replay multi-turn trajectories,
  voice, and multimodal telemetry
- RL and evaluation engineers need to query historical traces by wide attributes to reproduce failures
  and build training or evaluation sets
regions: []
regions_en: []
open_source: true
url: https://future-agi.github.io/trajectdb/
canonical_url: https://future-agi.github.io/trajectdb
summary: Petabyte-scale Rust database for AI agent trajectories, voice/multimodal telemetry, 2000-attr
  wide traces, cognitive memory, MCP, and RLVR/evals.
first_seen: '2026-12-24T02:39:28Z'
last_seen: '2026-12-27T01:31:09Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://future-agi.github.io/trajectdb/
  seen_at: '2026-12-27T01:31:09Z'
  metrics:
    stars: 214
    forks: 16
    open_issues: 163
  kind: product
---

# trajectdb

Petabyte-scale Rust database for AI agent trajectories, voice/multimodal telemetry, 2000-attr wide traces, cognitive memory, MCP, and RLVR/evals.

## 笔记


