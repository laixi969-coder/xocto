---
slug: agent-dispatch
name: agent-dispatch
builder: Audrey-cn
category: AI + 开发
summary_zh: 开发者在本地运行编码代理时打开 agent-dispatch，把发往 OpenAI、Anthropic、Gemini 等模型服务的请求交给它路由，由它修复损坏的工具调用和 SSE
  流，并在本地检查每个请求；最终拿到可继续执行的代理请求与可查看的请求记录。具体修复范围和人工确认方式仍待核验。
inspiration: 趋势是编码代理开始跨多个模型服务运行，协议差异和流式响应故障成为新的运维环节。切入可面向使用多个模型服务的开发团队，做本地请求诊断与兼容层；仓库星标只说明关注度，不能证明持续使用。
summary_en: Developers running coding agents locally open agent-dispatch to route requests to model services
  such as OpenAI, Anthropic, and Gemini; it repairs broken tool calls and SSE streams and inspects each
  request locally, delivering executable agent requests and inspectable request records. The repair scope
  and human confirmation remain unverified.
inspiration_en: The trend is coding agents running across multiple model services, making protocol differences
  and streaming failures a new operational step. A possible entry is local request diagnostics and compatibility
  for teams using multiple model services; repository stars indicate attention, not sustained use.
priority_review: false
project_type: open_source
industries: []
industries_en: []
jobs:
- 开发者在本地运行编码代理时，需要把请求路由到不同模型服务，并排查工具调用或流式响应中断的问题
jobs_en:
- Developers running coding agents locally need to route requests to different model services and diagnose
  broken tool calls or interrupted streaming responses
regions: []
regions_en: []
open_source: true
url: https://github.com/Audrey-cn/agent-dispatch
canonical_url: https://github.com/Audrey-cn/agent-dispatch
summary: Dispatch — Local AI model gateway & protocol compatibility layer (OpenAI, Anthropic, Gemini).
  Route coding agents, repair broken tool calls & SSE streams, and inspect every request locally.
first_seen: '2026-12-24T02:39:28Z'
last_seen: '2026-12-24T02:39:28Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://github.com/Audrey-cn/agent-dispatch
  seen_at: '2026-12-24T02:39:28Z'
  metrics:
    stars: 329
    forks: 3
    open_issues: 4
  kind: product
---

# agent-dispatch

Dispatch — Local AI model gateway & protocol compatibility layer (OpenAI, Anthropic, Gemini). Route coding agents, repair broken tool calls & SSE streams, and inspect every request locally.

## 笔记


