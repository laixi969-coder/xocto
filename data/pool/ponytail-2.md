---
slug: ponytail-2
name: ponytail
builder: casoukmilert
category: AI + 开发
summary_zh: 开发者在 Claude Code 或 Codex 中调用 ponytail 的提示词和 JavaScript 技能，让 AI 代理按“最懒的资深开发者”方式处理代码任务，目标是减少不必要的改动。具体如何约束代理行为、是否可核对结果仍待核验。
inspiration: 趋势是 AI 编码代理从“多写代码”转向“少改代码”，用角色提示约束过度设计。切入可面向需要控制 AI 补丁范围的技术团队，把“最小改动”规则做成可检查的评审清单；但需确认它是否只是提示词套壳。
summary_en: Developers invoke ponytail's prompt and JavaScript skill inside Claude Code or Codex so the
  AI agent handles coding tasks like the laziest senior developer, aiming to reduce unnecessary changes.
  How it constrains agent behavior and whether results are checkable remain unverified.
inspiration_en: The trend is coding agents shifting from writing more code to changing less, using role
  prompts to curb over-engineering. A wedge is teams that need to control AI patch scope, turning minimal-change
  rules into a checkable review checklist; first confirm it is more than a prompt wrapper.
priority_review: false
project_type: open_source
industries:
- 软件开发
industries_en:
- software development
jobs:
- 开发者在 Claude Code 或 Codex 中让代理修改代码时，需要代理先判断哪些改动不必要，避免过度设计和多余代码
- 技术负责人在审查 AI 生成的补丁时，需要代理按资深开发者的取舍标准减少改动范围
jobs_en:
- Developers letting an agent edit code in Claude Code or Codex need the agent to judge which changes
  are unnecessary and avoid over-engineering
- Tech leads reviewing AI-generated patches need the agent to narrow change scope using a senior developer's
  judgment
regions: []
regions_en: []
open_source: true
url: https://casoukmilert.github.io/ponytail/
canonical_url: https://casoukmilert.github.io/ponytail
summary: ponytail is an agent prompt and drop-in JavaScript skill that makes your AI agent think like
  the laziest senior dev in the room. Works with Claude Code and Codex.
first_seen: '2026-12-23T02:21:15Z'
last_seen: '2027-01-02T02:42:37Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://casoukmilert.github.io/ponytail/
  seen_at: '2026-12-26T02:21:08Z'
  metrics:
    stars: 315
    forks: 8
    open_issues: 2
  kind: product
- source: github
  url: https://casoukmilert.github.io/chatgpt-prompts/
  seen_at: '2027-01-02T02:42:37Z'
  metrics:
    stars: 332
    forks: 6
    open_issues: 2
  kind: product
---

# ponytail

ponytail is an agent prompt and drop-in JavaScript skill that makes your AI agent think like the laziest senior dev in the room. Works with Claude Code and Codex.

## 笔记


