---
slug: datasette-agent-sandbox-sprites-01a0
name: datasette-agent-sandbox-sprites
builder: ''
category: AI + 开发
summary_zh: 数据分析师或开发者在 Datasette Agent 会话中需要执行生成的代码时，这个插件把代码交给 Fly 的 Sprites 2.0 沙箱运行，避免直接在本机或数据库环境中执行。用户最终得到沙箱中的执行结果；具体权限边界、日志与人工确认流程仍待核验。
inspiration: 趋势是代理执行代码的隔离层正从自建容器转向托管沙箱。切入可从需要运行不可信查询脚本的数据团队入手，按沙箱执行次数或托管环境收费；但该插件只是 Datasette 生态的一环，独立商业空间有限。
summary_en: When analysts or developers need to run generated code inside a Datasette Agent session, this
  plugin executes it in a Fly Sprites 2.0 sandbox instead of on the local machine or database environment.
  Users receive the sandbox execution result; permission boundaries, logs, and human confirmation remain
  to be verified.
inspiration_en: The trend is that isolation for agent-executed code is moving from self-built containers
  to managed sandboxes. A possible entry is data teams that must run untrusted query scripts, charging
  per sandbox execution or hosted environment; however, this plugin is only one part of the Datasette
  ecosystem and has limited standalone commercial space.
priority_review: false
project_type: open_source
industries: []
industries_en: []
jobs:
- 数据分析师在让 Datasette Agent 处理查询时，需要运行生成的代码并隔离风险
- 开发者在调试 Datasette Agent 会话时，需要可复现的代码执行环境
jobs_en:
- Data analysts running generated code while using Datasette Agent need to isolate execution risk
- Developers debugging Datasette Agent sessions need a reproducible code execution environment
regions: []
regions_en: []
open_source: true
url: https://simonwillison.net/2026/Dec/15/datasette-agent-sandbox-sprites/
canonical_url: https://simonwillison.net/2026/Dec/15/datasette-agent-sandbox-sprites
summary: 'Release: datasette-agent-sandbox-sprites 0.1a0 A new plugin for Datasette Agent that lets your
  agent sessions execute code in a sandbox powered by Fly''s new Sprites 2.0 . See today''s video demo
  for details. Tags: datasette-agent , datasette , fly , sandboxing'
first_seen: '2026-12-16T09:52:07Z'
last_seen: '2026-12-16T09:52:07Z'
status: watching
sources:
- marketfeeds
sightings:
- source: marketfeeds
  url: https://simonwillison.net/2026/Dec/15/datasette-agent-sandbox-sprites/
  seen_at: '2026-12-16T09:52:07Z'
  metrics: {}
  kind: news
---

# datasette-agent-sandbox-sprites

Release: datasette-agent-sandbox-sprites 0.1a0 A new plugin for Datasette Agent that lets your agent sessions execute code in a sandbox powered by Fly's new Sprites 2.0 . See today's video demo for details. Tags: datasette-agent , datasette , fly , sandboxing

## 笔记


