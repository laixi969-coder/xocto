---
slug: web2cli
name: web2cli
builder: warmsum
category: AI + 开发
summary_zh: 运营或开发人员在需要反复操作某个没有开放接口的网站时，录制一次网页操作，工具将其编译为本地命令行与 MCP 服务，之后可直接调用完成取数或提交，运行时不再消耗 LLM token；录制覆盖范围与稳定性仍待核验。
inspiration: 趋势是 AI 代理需要稳定调用没有接口的旧网站，而每次让模型实时操作网页既慢又费 token。切入可面向电商运营、财务对账等需要重复取数的团队，把录制好的操作打包成按站点或按次收费的自动化任务。
summary_en: Operations staff or developers who repeatedly act on a website without an open API record
  the operation once; the tool compiles it into a local CLI and MCP server that can later pull data or
  submit forms without runtime LLM tokens; recording coverage and stability remain unverified.
inspiration_en: The trend is that AI agents need stable access to legacy websites without APIs, while
  letting a model drive the browser live is slow and token-heavy. The entry point is teams doing repeated
  data pulls such as e-commerce operations or finance reconciliation, packaging recorded actions as per-site
  or per-run paid automations.
priority_review: false
project_type: open_source
industries:
- 软件与互联网服务
- 企业运营
industries_en:
- software and internet services
- business operations
jobs:
- 运营或开发人员在需要反复从某个网站取数或提交表单时，录制一次操作并生成可重复调用的本地命令
- 自动化工程师把没有开放接口的网站操作编译为 MCP 工具，供 AI 代理稳定调用
jobs_en:
- Operations or developers who repeatedly pull data or submit forms on a website record the action once
  and generate a reusable local command
- Automation engineers compile website operations without open APIs into MCP tools for stable agent calls
regions: []
regions_en: []
open_source: true
url: https://github.com/warmsum/web2cli
canonical_url: https://github.com/warmsum/web2cli
summary: Record any website once and compile it into a local CLI and MCP server with 0 runtime LLM tokens.
  录制一次网页操作，将任意网站编译为本地 CLI 与 MCP 工具。
first_seen: '2026-12-20T00:58:27Z'
last_seen: '2026-12-22T03:20:37Z'
status: queued
sources:
- github
sightings:
- source: github
  url: https://github.com/warmsum/web2cli
  seen_at: '2026-12-22T03:20:37Z'
  metrics:
    stars: 108
    forks: 0
    open_issues: 0
  kind: product
---

# web2cli

Record any website once and compile it into a local CLI and MCP server with 0 runtime LLM tokens. 录制一次网页操作，将任意网站编译为本地 CLI 与 MCP 工具。

## 笔记


