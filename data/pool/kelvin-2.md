---
slug: kelvin-2
name: kelvin
builder: hridaya423
category: AI + 开发
summary_zh: 硬件工程师在修改电路板设计时打开 kelvin，它读取并保存 KiCad 10 工程文件，让用户编辑原理图与版图；同时提供 MCP 服务器，把工程数据交给 AI 代理处理。具体编辑流程与交付结果仍待核验。
inspiration: 趋势是 AI 代理开始接入 EDA 这类专业工程软件，而不只是写代码。切入可从中小硬件团队或独立工程师的 KiCad 工程入手，卖代理辅助的检查与改版服务，而非再做一个通用 PCB
  工具。
summary_en: 'Hardware engineers open kelvin to edit board designs: it reads and saves KiCad 10 project
  files for schematic and layout work, and exposes an MCP server so AI agents can process the project
  data. The concrete editing workflow and deliverables still need verification.'
inspiration_en: The trend is AI agents plugging into professional EDA software rather than only writing
  code. A wedge is small hardware teams or independent engineers working in KiCad, selling agent-assisted
  review and revision services instead of another generic PCB tool.
priority_review: false
project_type: open_source
industries:
- 电子制造
- 硬件研发
industries_en:
- electronics manufacturing
- hardware R&D
jobs:
- 硬件工程师在修改或新建电路板设计时，打开并编辑 KiCad 10 工程文件，完成原理图与版图调整并保存回原格式
- 硬件工程师在让 AI 代理协助检查或修改电路板设计时，通过 MCP 服务器把工程数据交给代理处理
jobs_en:
- Hardware engineers opening and editing KiCad 10 project files to revise schematics and layouts, then
  saving back in the original format
- Hardware engineers handing board design data to an AI agent through the MCP server for review or modification
regions: []
regions_en: []
open_source: true
url: https://trykelvin.app/
canonical_url: https://trykelvin.app
summary: PCB design, reimagined. A free, open-source PCB design tool in Rust that opens and saves KiCad
  10 projects, with an MCP server for AI agents.
first_seen: '2026-12-19T01:18:08Z'
last_seen: '2026-12-19T01:18:08Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://trykelvin.app/
  seen_at: '2026-12-19T01:18:08Z'
  metrics:
    stars: 362
    forks: 29
    open_issues: 4
  kind: product
---

# kelvin

PCB design, reimagined. A free, open-source PCB design tool in Rust that opens and saves KiCad 10 projects, with an MCP server for AI agents.

## 笔记


