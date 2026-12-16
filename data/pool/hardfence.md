---
slug: hardfence
name: hardfence
builder: mikaozhao-dot
category: AI + 开发
summary_zh: 开发团队在给 Claude Code、Cursor 等编码代理接入多个 MCP 服务器时，用它代理 stdio 通信并压缩工具 schema，同时以确定性规则拦截越权操作和原子化编辑。用户拿到的是更少的上下文
  token 消耗和受约束的代理行为；99.6% 的降幅为项目自述，实际效果仍待独立复现。
inspiration: 趋势是编码代理接入的工具服务器越多，上下文成本和误操作风险越成为瓶颈。切入可从需要审计代理行为的开发团队或 MCP 服务器托管方入手，按代理调用量或合规审计收费，而非卖通用提示词。
summary_en: When development teams connect multiple MCP servers to coding agents such as Claude Code or
  Cursor, hardfence proxies stdio traffic, compresses tool schemas, and applies deterministic rules to
  block out-of-scope actions and enforce atomic edits. Users get lower context token consumption and constrained
  agent behavior; the 99.6% reduction is self-reported and still needs independent reproduction.
inspiration_en: The trend is that as coding agents connect to more tool servers, context cost and misoperation
  risk become the bottleneck. A wedge is development teams needing auditable agent behavior or MCP server
  hosts, charging by agent call volume or compliance audit rather than selling generic prompts.
priority_review: false
project_type: open_source
industries:
- 软件与信息技术服务
industries_en:
- Software and IT services
jobs:
- 开发团队在接入多个 MCP 服务器时，需要控制上下文 token 消耗并约束编码代理的越权操作
jobs_en:
- Development teams connecting multiple MCP servers need to control context token consumption and constrain
  coding agents' out-of-scope actions
regions: []
regions_en: []
open_source: true
url: https://mikaozhao-dot.github.io/hardfence/
canonical_url: https://mikaozhao-dot.github.io/hardfence
summary: Deterministic zero-token Claude Code & AI coding agent guardrails + stdio MCP proxy for MCP token
  reduction (-99.6% schema tokens) & 50-server MCP token benchmark. 5 pure-Python stdlib skills (token-autopsy,
  mcp-diet, egress-shield, atomic-edit-guard, slop-gate) for Claude Code, Cursor, Codex & Antigravity.
first_seen: '2026-12-15T16:02:26Z'
last_seen: '2026-12-16T09:51:35Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://mikaozhao-dot.github.io/hardfence/
  seen_at: '2026-12-16T09:51:35Z'
  metrics:
    stars: 48
    forks: 5
    open_issues: 2
  kind: product
---

# hardfence

Deterministic zero-token Claude Code & AI coding agent guardrails + stdio MCP proxy for MCP token reduction (-99.6% schema tokens) & 50-server MCP token benchmark. 5 pure-Python stdlib skills (token-autopsy, mcp-diet, egress-shield, atomic-edit-guard, slop-gate) for Claude Code, Cursor, Codex & Antigravity.

## 笔记


