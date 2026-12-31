---
slug: reva
name: reva
builder: EynaExp
category: AI + 开发
summary_zh: reva 面向需要分析陌生二进制文件的安全研究人员：用户在自托管工作台提交样本，由 AI 分析员在逐文件沙箱中辅助检查，并通过 MCP 工具链调用分析工具。最终交付的具体报告格式、人工确认边界和实际分析效果仍待核验。
inspiration: 趋势是逆向工程开始把 AI 分析员放进隔离沙箱和工具链，而不是只做聊天问答。切入可面向安全团队的自托管样本分析、证据留存和人工复核流程；若不能保证沙箱隔离与结果可追溯，就难以替代现有逆向工具。
summary_en: 'reva targets security researchers analyzing unfamiliar binaries: users submit samples to
  a self-hosted workbench, where an AI analyst assists inspection in a per-file sandbox and invokes analysis
  tools through an MCP toolchain. The exact report format, human-review boundary, and actual analysis
  quality still need verification.'
inspiration_en: The trend is to place an AI analyst inside isolated sandboxes and toolchains for reverse
  engineering rather than using chat-only Q&A. An entry point is self-hosted sample analysis, evidence
  retention, and human review for security teams; without guaranteed sandbox isolation and traceable results,
  it will struggle to replace existing reverse-engineering tools.
priority_review: false
project_type: open_source
industries:
- 软件与信息安全
industries_en:
- Software and information security
jobs:
- 安全研究人员在分析陌生二进制文件时，把样本交给自托管工作台，由 AI 分析员在逐文件沙箱中辅助检查并整理发现
jobs_en:
- Security researchers analyzing unfamiliar binaries submit samples to a self-hosted workbench, where
  an AI analyst assists inspection inside a per-file sandbox and organizes findings
regions: []
regions_en: []
open_source: true
url: https://github.com/EynaExp/reva#readme
canonical_url: https://github.com/EynaExp/reva
summary: REVA — Reverse Anything. Self-hosted reverse engineering workbench with an AI analyst, a per-file
  sandbox and MCP toolchain.
first_seen: '2026-12-26T02:21:08Z'
last_seen: '2026-12-31T02:42:59Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://github.com/EynaExp/reva#readme
  seen_at: '2026-12-31T02:42:59Z'
  metrics:
    stars: 238
    forks: 39
    open_issues: 0
  kind: product
---

# reva

REVA — Reverse Anything. Self-hosted reverse engineering workbench with an AI analyst, a per-file sandbox and MCP toolchain.

## 笔记


