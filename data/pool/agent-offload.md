---
slug: agent-offload
name: agent-offload
builder: JazzuLu
category: AI + 开发
summary_zh: agent-offload 是面向开发团队的开源命令行与 MCP 服务，在主代理处理代码库时，把读取、审查和限定编辑交给本地代理命令行，并保留主代理的缓存。用户最终拿到分派后的读取、审查或编辑结果；具体护栏和人工确认方式仍待核验。
inspiration: 趋势是代理工作流开始拆分主脑与廉价执行器，以控制上下文和调用成本。切入可面向需要频繁代码审查的团队，按任务或调用量计费，但必须先证明分派结果可追溯、编辑范围可控。
summary_en: agent-offload is an open-source command-line tool and MCP server for development teams; while
  a main agent works on a codebase, it sends reads, reviews and scoped edits to local agent command-line
  tools and preserves the main agent's cache. Users receive the dispatched read, review or edit results;
  the guardrails and human-confirmation process remain to be verified.
inspiration_en: The trend is that agent workflows are splitting a main brain from cheaper executors to
  control context and call costs. An entry could target teams doing frequent code review and charge per
  task or call, but must first show traceable dispatch results and bounded edits.
priority_review: false
project_type: open_source
industries:
- 软件开发
industries_en:
- Software development
jobs:
- 开发团队在运行主代理处理代码库时，把读取、审查和限定编辑分派给本地代理命令行并保留主上下文
jobs_en:
- Development teams running a main agent on a codebase, dispatching reads, reviews and scoped edits to
  local agent command-line tools while preserving the main context
regions: []
regions_en: []
open_source: true
url: https://github.com/JazzuLu/agent-offload
canonical_url: https://github.com/JazzuLu/agent-offload
summary: 'Zero-dependency MCP server & CLI: keep one flagship Brain with an unbroken KV cache while offloading
  reads, reviews & scoped edits to cheap local agent CLIs with mechanical guardrails.'
first_seen: '2026-12-16T09:51:35Z'
last_seen: '2026-12-21T01:17:27Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://github.com/JazzuLu/agent-offload
  seen_at: '2026-12-21T01:17:27Z'
  metrics:
    stars: 96
    forks: 6
    open_issues: 8
  kind: product
---

# agent-offload

Zero-dependency MCP server & CLI: keep one flagship Brain with an unbroken KV cache while offloading reads, reviews & scoped edits to cheap local agent CLIs with mechanical guardrails.

## 笔记


