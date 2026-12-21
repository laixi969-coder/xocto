---
slug: plugin-usage-monitor
name: plugin-usage-monitor
builder: cwycwy31
category: AI + 开发
summary_zh: 使用 DeepSeek Harness 插件的开发者，在插件变慢、失败或 LLM 调用反复循环时打开它，查看哪些插件被使用、耗时或出错，并把问题信息复制给 AI 排查。最终交付是调用与健康状态记录及可复制的问题描述，具体诊断流程仍待核验。
inspiration: 趋势是插件生态开始需要独立的用量与故障观测层；切入可从使用 DSH 插件的开发团队入手，按项目或调用量提供监控与问题打包，但需先确认其数据来源和部署方式。
summary_en: Developers using DeepSeek Harness plugins open this when a plugin is slow, failing, or an
  LLM call loops, to see which plugins are used, slow, or failing and copy issue details for AI diagnosis.
  The deliverable is usage and health records plus a copyable issue description; the exact diagnostic
  workflow remains unverified.
inspiration_en: The trend is that plugin ecosystems need a separate usage and failure observability layer.
  A possible entry is teams using DSH plugins, selling monitoring and issue packaging by project or call
  volume, but its data sources and deployment model need confirmation first.
priority_review: false
project_type: open_source
industries:
- 软件开发
industries_en:
- Software Development
jobs:
- 使用 DeepSeek Harness 插件的开发者排查插件卡顿、失败和异常 LLM 调用时，查看调用记录并整理问题描述
jobs_en:
- Developers using DeepSeek Harness plugins inspect call records and compile issue descriptions when diagnosing
  slow, failing, or looping plugin calls
regions: []
regions_en: []
open_source: true
url: https://github.com/cwycwy31/plugin-usage-monitor
canonical_url: https://github.com/cwycwy31/plugin-usage-monitor
summary: 'Usage, health, uninstall, and LLM-call watchdog for DeepSeek Harness (DSH) plugins: see what
  is used, slow, or failing; catch token burn, loops and stalls; copy issues for AI.'
first_seen: '2026-12-21T01:17:27Z'
last_seen: '2026-12-21T01:17:27Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://github.com/cwycwy31/plugin-usage-monitor
  seen_at: '2026-12-21T01:17:27Z'
  metrics:
    stars: 51
    forks: 2
    open_issues: 0
  kind: product
---

# plugin-usage-monitor

Usage, health, uninstall, and LLM-call watchdog for DeepSeek Harness (DSH) plugins: see what is used, slow, or failing; catch token burn, loops and stalls; copy issues for AI.

## 笔记


