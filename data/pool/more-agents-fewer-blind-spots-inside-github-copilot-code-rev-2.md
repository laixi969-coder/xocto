---
slug: more-agents-fewer-blind-spots-inside-github-copilot-code-rev-2
name: 'More agents, fewer blind spots: Inside GitHub Copilot code review'
builder: ''
category: ''
summary_zh: ''
inspiration: ''
summary_en: ''
inspiration_en: ''
priority_review: false
project_type: new_application
industries: []
industries_en: []
jobs: []
jobs_en: []
regions: []
regions_en: []
open_source: false
url: https://blog.github.com/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/
canonical_url: https://blog.github.com/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review
summary: Agents are writing more of our code every day, and every pull request still needs a review before
  it merges. Human reviewers can’t read every line of that growing volume, so teams are using AI to help.
  An AI reviewer has to clear a hard bar, though. If it misses real bugs, nobody trusts its silence. If
  it buries those bugs in false alarms, nobody reads its comments. Getting both right means finding actionable
  bugs, keeping false positives low, and holding latency and cost in check. At a fixed price, we’ve found
  that several smaller, independent reviewers using complementary models often outperform a single reviewer
  powered by a stronger model. We used that idea to rebuild Copilot code review’s Lite and Balanced tiers
  and to launch a new Max tier for your highest-stakes pull requests. This post explains why that works,
  how we turn many reviewers’ findings into one review, and how we used the idea to rebuild Copilot code
  review’s tiers. Why does this work? A simple example Consider a review agent with a fixed prompt, model,
  and set of tools. Suppose it has a 60% chance of flagging a particular bug in a pull request. It might
  catch
first_seen: '2026-12-02T17:29:02Z'
last_seen: '2026-12-02T17:29:02Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://blog.github.com/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/
  seen_at: '2026-12-02T17:29:02Z'
  metrics: {}
  kind: news
---

# More agents, fewer blind spots: Inside GitHub Copilot code review

Agents are writing more of our code every day, and every pull request still needs a review before it merges. Human reviewers can’t read every line of that growing volume, so teams are using AI to help. An AI reviewer has to clear a hard bar, though. If it misses real bugs, nobody trusts its silence. If it buries those bugs in false alarms, nobody reads its comments. Getting both right means finding actionable bugs, keeping false positives low, and holding latency and cost in check. At a fixed price, we’ve found that several smaller, independent reviewers using complementary models often outperform a single reviewer powered by a stronger model. We used that idea to rebuild Copilot code review’s Lite and Balanced tiers and to launch a new Max tier for your highest-stakes pull requests. This post explains why that works, how we turn many reviewers’ findings into one review, and how we used the idea to rebuild Copilot code review’s tiers. Why does this work? A simple example Consider a review agent with a fixed prompt, model, and set of tools. Suppose it has a 60% chance of flagging a particular bug in a pull request. It might catch

## 笔记


