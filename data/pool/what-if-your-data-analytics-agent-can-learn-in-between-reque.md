---
slug: what-if-your-data-analytics-agent-can-learn-in-between-reque
name: Qubot
builder: ''
category: AI + 商业
summary_zh: 数据分析师或业务团队在向公司数据仓库提问时打开它：代理接收自然语言问题，检索数据并生成查询与答案，同时从日常查询记录和自身会话日志中提炼经验，减少重复报错与重试；最终交付是可直接使用的数据回答，具体流程与交付仍待核验。
inspiration: 趋势：数据分析代理的竞争点正从“能查数”转向“能否记住团队历史查询与踩过的坑”，上下文积累成为新的护城河。切入：从已有大量查询日志的中型公司数据团队进入，卖“代理记忆层”而非再做一个聊天入口，按接入的数据源或查询量计费。
summary_en: 'Data analysts or business teams open it when querying the company data warehouse: the agent
  takes natural-language questions, retrieves data and produces queries and answers, while distilling
  lessons from everyday query history and its own session logs to cut repeated errors and retries; the
  deliverable is a usable data answer, with the exact workflow and output still to be verified.'
inspiration_en: 'Trend: competition among analytics agents is shifting from ''can it query data'' to ''can
  it remember the team''s past queries and mistakes'', making accumulated context a new moat. Entry: start
  with data teams at mid-sized firms that already hold large query logs, selling an agent memory layer
  rather than another chat entry point, priced by connected data source or query volume.'
priority_review: false
project_type: ai_transformation
industries:
- 软件与互联网服务
industries_en:
- Software and Internet Services
jobs:
- 数据分析师或业务团队在向数据仓库提问时，处理查询记录与会话日志，让代理复用历史经验并给出更准确的答案
jobs_en:
- Data analysts or business teams querying a data warehouse, working from query history and session logs
  so the agent reuses past lessons and returns more accurate answers
regions:
- 美国
regions_en:
- United States
open_source: false
url: https://blog.github.com/ai-and-ml/github-copilot/qubot-season-two-how-githubs-in-house-analytics-agent-learned-to-dream/
canonical_url: https://blog.github.com/ai-and-ml/github-copilot/qubot-season-two-how-githubs-in-house-analytics-agent-learned-to-dream
summary: Earlier this year, we built a Copilot-powered analytics agent to retrieve data and make it easy
  for teams to self-serve their own data and insights. A curated context layer helped the agent, which
  we call Qubot, answer questions about GitHub’s data warehouse more accurately and three times faster
  in our experiments. We cover this in depth in our first post about Qubot . But some of the most useful
  context lived outside the catalog. It was in the queries Hubbers wrote every day and in Qubot’s own
  session logs, where the same errors and retries kept showing up. Searching months of history for every
  question would add too much time and cost. So we built two automated learning loops that run between
  requests. This is our first step toward a self-improving agent. Here’s how we built both loops, how
  we decide which lessons to carry forward, and how much better Qubot got at answering the hard questions.
  Why we built two learning loops These automations run separately from Qubot's user-driven tasks, allowing
  them to search through more history than Qubot could while responding to a user request. Both learning
  loops produce context artifacts, but every artifact must follow three core
first_seen: '2026-12-23T02:21:51Z'
last_seen: '2026-12-23T02:21:51Z'
status: watching
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://blog.github.com/ai-and-ml/github-copilot/qubot-season-two-how-githubs-in-house-analytics-agent-learned-to-dream/
  seen_at: '2026-12-23T02:21:51Z'
  metrics: {}
  kind: news
---

# Qubot

Earlier this year, we built a Copilot-powered analytics agent to retrieve data and make it easy for teams to self-serve their own data and insights. A curated context layer helped the agent, which we call Qubot, answer questions about GitHub’s data warehouse more accurately and three times faster in our experiments. We cover this in depth in our first post about Qubot . But some of the most useful context lived outside the catalog. It was in the queries Hubbers wrote every day and in Qubot’s own session logs, where the same errors and retries kept showing up. Searching months of history for every question would add too much time and cost. So we built two automated learning loops that run between requests. This is our first step toward a self-improving agent. Here’s how we built both loops, how we decide which lessons to carry forward, and how much better Qubot got at answering the hard questions. Why we built two learning loops These automations run separately from Qubot's user-driven tasks, allowing them to search through more history than Qubot could while responding to a user request. Both learning loops produce context artifacts, but every artifact must follow three core

## 笔记


