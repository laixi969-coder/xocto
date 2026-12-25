---
slug: the-death-of-human-code-review-greptile-ceo-daksh-gupta
name: Greptile
builder: ''
category: AI + 开发
summary_zh: 开发团队在提交合并请求前打开 Greptile，它读取代码差异并标出缺陷，开发者或编码代理据此修复后再由它复查，最终决定哪些改动可以合并；访谈提到是否放行取决于改动是否涉及计费逻辑，具体流程与交付仍待核验。
inspiration: 趋势：代码审查正从“人看 diff”变成“审查器与编码代理互相校验”的闭环，审查质量开始按误报成本而非召回率衡量。切入：从对误报极敏感的行业（医疗、金融、计费系统）进入，卖“可放行的审查结论”而非席位，先做合并前的门禁环节。
summary_en: Before merging a pull request, development teams open Greptile, which reads the code diff
  and flags defects; developers or coding agents fix them and Greptile rechecks, ultimately deciding which
  changes can merge. The interview notes release depends on whether the diff touches billing logic; the
  exact workflow and deliverable remain to be verified.
inspiration_en: 'Trend: code review is shifting from humans reading diffs to a loop where a reviewer and
  coding agents check each other, and reviewer quality is judged by the cost of false positives rather
  than recall. Entry: start in false-positive-sensitive sectors such as medtech, finance and billing systems,
  selling a mergeable review verdict rather than seats, gating the pre-merge step first.'
priority_review: false
project_type: new_application
industries:
- 软件与信息技术服务
- 医疗科技
industries_en:
- Software and IT services
- Medtech
jobs:
- 开发团队在提交合并请求前，让 Greptile 读取代码差异并标出缺陷，由开发者或编码代理修复后再复查
- 医疗科技公司的开发者在合并 PR 前用 Greptile API 审查代码变更，减少人工逐行审阅
jobs_en:
- Development teams have Greptile read code diffs and flag defects before merge, then fix and recheck
  via developers or coding agents
- Developers at a medtech company use Greptile's API to review code changes before merging PRs, reducing
  manual line-by-line review
regions:
- 北美
- 欧洲
regions_en:
- North America
- Europe
open_source: false
url: https://latent.space/p/greptile/
canonical_url: https://latent.space/p/greptile
summary: Greptile’s customers gave the bot permission to merge pull requests before Greptile did. The
  people who built it knew all the ways it could be wrong. If you can, watch the annotated episode on
  YouTube to see Daksh’s slides, the review comments and Greptile’s flash mob at AI Engineer World’s Fair.
  We sat down with Daksh Gupta (@dakshgup) , cofounder and CEO of Greptile , to ask which changes he’d
  let through today. His answer depends a lot on whether the diff touches billing. The first review bot
  was a customer project In the summer of 2024, a developer at a London medtech company used Greptile’s
  API to review PRs. By the end of the year, review bots accounted for most of the API usage. Then customers
  started wiring the reviewer back into their coding agents. Greptile would flag a bug, the agent would
  push a fix, and Greptile would check again. After watching customers build that loop, the team shipped
  it as Grep Loop . What does a bad comment cost? A human can roll their eyes at a nitpick and move on.
  An agent might dutifully rewrite working code. That changes how you’d score a reviewer. Precision. How
first_seen: '2026-12-25T02:36:00Z'
last_seen: '2026-12-25T02:36:00Z'
status: queued
sources:
- marketfeeds
sightings:
- source: marketfeeds
  url: https://latent.space/p/greptile/
  seen_at: '2026-12-25T02:36:00Z'
  metrics: {}
  kind: news
---

# Greptile

Greptile’s customers gave the bot permission to merge pull requests before Greptile did. The people who built it knew all the ways it could be wrong. If you can, watch the annotated episode on YouTube to see Daksh’s slides, the review comments and Greptile’s flash mob at AI Engineer World’s Fair. We sat down with Daksh Gupta (@dakshgup) , cofounder and CEO of Greptile , to ask which changes he’d let through today. His answer depends a lot on whether the diff touches billing. The first review bot was a customer project In the summer of 2024, a developer at a London medtech company used Greptile’s API to review PRs. By the end of the year, review bots accounted for most of the API usage. Then customers started wiring the reviewer back into their coding agents. Greptile would flag a bug, the agent would push a fix, and Greptile would check again. After watching customers build that loop, the team shipped it as Grep Loop . What does a bad comment cost? A human can roll their eyes at a nitpick and move on. An agent might dutifully rewrite working code. That changes how you’d score a reviewer. Precision. How

## 笔记


