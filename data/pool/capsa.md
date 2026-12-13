---
slug: capsa
name: capsa
builder: svetlovtech
category: AI + 开发
summary_zh: 构建多轮 AI 代理的开发者将 OKF 标记文件或 Obsidian 笔记库导入自托管 PostgreSQL，通过 MCP 协议向代理暴露检索端点。搜索走语义加关键词匹配，不额外调用大模型，由代理自行决定哪些内容沉淀为知识。交付为一个可运行的
  MCP 服务与纯文本存储，导入内容需人工确认。
inspiration: 趋势：代理记忆正从云向量库转向自托管、无大模型依赖的检索，MCP 成为代理与知识层之间的标准接口。切入：面向已运行 PostgreSQL 的团队，把它当现有代理栈的即插即用知识层；或从
  Obsidian 笔记用户向代理工作流迁移的窗口切入。
summary_en: 'Self-hosted agent knowledge base: ingest OKF markdown or an Obsidian vault into PostgreSQL,
  serve retrieval over MCP. Search uses meaning plus keywords with no LLM call in the loop; the agent
  decides what persists. Single binary, plain-text store; human confirms imports.'
inspiration_en: 'Trend: agent memory shifts from cloud vector DBs to self-hosted, LLM-free retrieval via
  MCP. Entry: teams already on PostgreSQL adding a plug-in knowledge layer to existing agent stacks; or
  Obsidian users migrating notes into agentic workflows.'
priority_review: false
project_type: open_source
industries:
- AI agent 开发
- 软件工程
industries_en:
- AI agent development
- software engineering
jobs:
- AI 代理开发者
- 后端工程师
jobs_en:
- AI agent developers
- backend engineers
regions:
- 全球
regions_en:
- Global
open_source: true
url: https://svetlovtech.github.io/capsa/
canonical_url: https://svetlovtech.github.io/capsa
summary: 'Memory and knowledge base for AI agents: OKF markdown bundles on one HelixDB server, served
  over MCP. Search by meaning and by words with no LLM in the loop — the agent decides what becomes knowledge.
  Self-hosted: one binary, one server, plaintext, Apache-2.0.'
first_seen: '2026-12-06T03:16:02Z'
last_seen: '2026-12-13T09:40:55Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://svetlovtech.github.io/capsa/
  seen_at: '2026-12-13T09:40:55Z'
  metrics:
    stars: 47
    forks: 1
    open_issues: 56
  kind: product
---

# capsa

Memory and knowledge base for AI agents: OKF markdown bundles on one HelixDB server, served over MCP. Search by meaning and by words with no LLM in the loop — the agent decides what becomes knowledge. Self-hosted: one binary, one server, plaintext, Apache-2.0.

## 笔记


