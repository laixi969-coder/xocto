---
slug: decision-models-for-security-gemini-leads-jev-is-leaky-and-c
name: 'Decision Models for Security: Gemini Leads, Jev Is Leaky and Clef Costs Double'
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
url: https://latent.space/p/decision-models-security/
canonical_url: https://latent.space/p/decision-models-security
summary: 'Agents that can take action need a bouncer: something to verify that each tool call is genuinely
  requested, not a line slipped in. Usually this is an LLM judge or a prompt-injection classifier that
  only scans the input. LLM calls are getting pricey, and one way to minmax is to hand over some work
  to decision models , with latency perks, as they quickly pump out probability-based yes/no decisions.
  Cloudflare lists agent guardrails as a Clef use case , TypeSafe publishes a Jev tool-call safety gate
  , and Gemini is wired into a set of codelab guardrails . So far, it’s unclear how they compare in action.
  So in this study I’ve tested them using a guard on the agent loop where the decision model dictates
  whether to allow or stop it. I’ve also tested them on the public parts of two leaderboards. I’ll cover
  which decision model to use when, and how to benchmark for this job. In summary: Gemini performs best
  overall: coming out first on JevBench and staying strong on even the hard rows — over-blocking when
  attack text is hidden is its Achilles heel. Jev is fast and cheap with some risks: level with Gemini
  on'
first_seen: '2026-12-11T11:35:17Z'
last_seen: '2026-12-11T11:35:17Z'
status: pending_filter
sources:
- marketfeeds
sightings:
- source: marketfeeds
  url: https://latent.space/p/decision-models-security/
  seen_at: '2026-12-11T11:35:17Z'
  metrics: {}
  kind: news
---

# Decision Models for Security: Gemini Leads, Jev Is Leaky and Clef Costs Double

Agents that can take action need a bouncer: something to verify that each tool call is genuinely requested, not a line slipped in. Usually this is an LLM judge or a prompt-injection classifier that only scans the input. LLM calls are getting pricey, and one way to minmax is to hand over some work to decision models , with latency perks, as they quickly pump out probability-based yes/no decisions. Cloudflare lists agent guardrails as a Clef use case , TypeSafe publishes a Jev tool-call safety gate , and Gemini is wired into a set of codelab guardrails . So far, it’s unclear how they compare in action. So in this study I’ve tested them using a guard on the agent loop where the decision model dictates whether to allow or stop it. I’ve also tested them on the public parts of two leaderboards. I’ll cover which decision model to use when, and how to benchmark for this job. In summary: Gemini performs best overall: coming out first on JevBench and staying strong on even the hard rows — over-blocking when attack text is hidden is its Achilles heel. Jev is fast and cheap with some risks: level with Gemini on

## 笔记


