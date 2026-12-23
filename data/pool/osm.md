---
slug: osm
name: osm
builder: Limbo0x01
category: AI + 开发
summary_zh: 安全研究员在漏洞赏金、渗透测试或 CTF 中打开 osm，让终端代理在沙箱里执行命令，并从真实输出中确认漏洞标记；用户最终拿到经输出核验的标记或结果。具体命令范围与人工确认环节仍待核验。
inspiration: 趋势是安全测试中的命令执行与结果核验开始交给代理，但误报和越权执行是主要风险。切入可从需要沙箱隔离和输出核验的赏金或 CTF 工作流入手，卖法可围绕可复现的测试记录设计。
summary_en: Security researchers open osm during bug bounty, pentesting or CTF work, letting a terminal
  agent run commands in a sandbox and confirm flags from real output; users end up with flags or results
  verified against that output. The command scope and human confirmation step still need checking.
inspiration_en: The trend is agents taking over command execution and result verification in security
  testing, with false positives and unauthorized execution as the main risks. A viable entry is bounty
  or CTF workflows needing sandbox isolation and output verification, with pricing around reproducible
  test records.
priority_review: false
project_type: open_source
industries:
- 网络安全
industries_en:
- Cybersecurity
jobs:
- 安全研究员在漏洞赏金或 CTF 中，需要让代理在沙箱里执行探测命令，并从真实输出中确认漏洞标记
jobs_en:
- Security researchers in bug bounty or CTF need an agent to run probing commands in a sandbox and confirm
  flags from real output
regions: []
regions_en: []
open_source: true
url: https://github.com/Limbo0x01/osm
canonical_url: https://github.com/Limbo0x01/osm
summary: The terminal AI agent for bug bounty, pentesting and CTF. Sandboxed commands, any model (local
  or API), flags proven from real output, learns from its wins. Pure Go, zero dependencies.
first_seen: '2026-12-22T03:20:37Z'
last_seen: '2026-12-23T02:21:15Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://github.com/Limbo0x01/osm
  seen_at: '2026-12-23T02:21:15Z'
  metrics:
    stars: 86
    forks: 10
    open_issues: 0
  kind: product
---

# osm

The terminal AI agent for bug bounty, pentesting and CTF. Sandboxed commands, any model (local or API), flags proven from real output, learns from its wins. Pure Go, zero dependencies.

## 笔记


