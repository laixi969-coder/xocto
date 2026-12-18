---
slug: gemini-desktop-commander-mcp
name: gemini-desktop-commander-mcp
builder: kuraneko1
category: AI + 开发
summary_zh: 开发者在本地把 Gemini 接到 Desktop Commander 时，打开这个开源代理完成 OAuth 授权，令牌30天有效且刷新不轮换，授权确认被压缩成一次点击；最终拿到一个可用的本地执行会话，具体能读写哪些文件、执行哪些命令仍待核验。
inspiration: 趋势是模型客户端与本地执行工具之间的授权层正在被单独拆出来做。切入可从开发者本地代理与授权托管入手，卖点是减少反复授权与逐次确认的摩擦；但令牌不轮换意味着安全边界需要另行设计，这是该方向必须先回答的问题。
summary_en: When connecting Gemini to Desktop Commander locally, developers run this open-source proxy
  to complete OAuth authorization; tokens last 30 days without refresh rotation and approval collapses
  to one click, yielding a working local execution session whose file and command scope still needs verification.
inspiration_en: The trend is that the authorization layer between model clients and local execution tools
  is being split out as its own component. A possible entry is a local proxy plus hosted authorization
  for developers, sold on cutting repeated authorization and per-action approval friction; non-rotating
  tokens mean the security boundary must be designed separately, which this direction has to answer first.
priority_review: false
project_type: open_source
industries:
- 软件开发
industries_en:
- Software Development
jobs:
- 开发者在本地用 Gemini 连接 Desktop Commander 读写文件、执行命令时，需要完成 OAuth 授权并逐次确认操作，以拿到可用的本地执行会话
jobs_en:
- Developers connecting Gemini to Desktop Commander locally to read files and run commands need OAuth
  authorization and per-action approval to obtain a working local execution session
regions: []
regions_en: []
open_source: true
url: https://github.com/kuraneko1/gemini-desktop-commander-mcp
canonical_url: https://github.com/kuraneko1/gemini-desktop-commander-mcp
summary: Gemini に Desktop Commander を MCP 接続するための OAuth 認証プロキシと導入指南（トークン30日・リフレッシュ非ローテーション・承認ワンクリック化）
first_seen: '2026-12-18T01:30:44Z'
last_seen: '2026-12-18T01:30:44Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://github.com/kuraneko1/gemini-desktop-commander-mcp
  seen_at: '2026-12-18T01:30:44Z'
  metrics:
    stars: 208
    forks: 18
    open_issues: 0
  kind: product
---

# gemini-desktop-commander-mcp

Gemini に Desktop Commander を MCP 接続するための OAuth 認証プロキシと導入指南（トークン30日・リフレッシュ非ローテーション・承認ワンクリック化）

## 笔记


