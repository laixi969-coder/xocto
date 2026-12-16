---
slug: how-churchill-downs-prepared-paddock-pro-for-derby-scale-on
name: Paddock PRO
builder: ''
category: AI + 生活
summary_zh: 肯塔基德比日，TwinSpires 的投注玩家在下注前打开 Paddock PRO，询问马匹、骑师和赛道状况，并借助它梳理投注思路；助手基于 Amazon Bedrock 回答，平台方则需在赛事高峰前完成容量与准确性准备。
inspiration: 趋势：赛事类平台正把 AI 助手嵌入下注前的决策环节，并围绕单日极端流量做工程准备。切入：从赛马、体育赛事或彩票类平台的“首次下注者”环节进入，卖的是高峰日可用的问答与投注思路梳理，而非通用聊天。
summary_en: On Kentucky Derby day, TwinSpires bettors open Paddock PRO before wagering to ask about horses,
  jockeys and track conditions and to think through wagers; the assistant answers on Amazon Bedrock, while
  the platform must prepare capacity and accuracy for the event peak.
inspiration_en: 'Trend: event-driven platforms are embedding AI assistants into the pre-wager decision
  step and engineering for single-day traffic spikes. Entry: start with first-time bettors on racing,
  sports or lottery platforms, selling peak-day Q&A and wager reasoning rather than a generic chatbot.'
priority_review: false
project_type: ai_transformation
industries:
- 体育博彩
- 赛马
industries_en:
- sports betting
- horse racing
jobs:
- 赛马投注玩家在德比日下注前，向助手询问马匹、骑师和赛道状况，并梳理投注思路
- 投注平台运营团队在赛事高峰前，对问答助手做容量与准确性评估
jobs_en:
- Derby-day bettors ask the assistant about horses, jockeys and track conditions before deciding a wager
- Wagering platform teams evaluate assistant capacity and accuracy ahead of event peaks
regions:
- 美国
regions_en:
- United States
open_source: false
url: https://aws.amazon.com/blogs/machine-learning/how-churchill-downs-prepared-paddock-pro-for-derby-scale-on-amazon-bedrock/
canonical_url: https://aws.amazon.com/blogs/machine-learning/how-churchill-downs-prepared-paddock-pro-for-derby-scale-on-amazon-bedrock
summary: This post is co-written with Ryan Kiel from AWS and Harold Reed from TwinSpires, a Churchill
  Downs company. Churchill Downs prepared Paddock PRO, its agentic AI assistant built on Amazon Bedrock,
  for Derby scale. Kentucky Derby day is the busiest afternoon of the year on TwinSpires, the company’s
  online wagering site. On TwinSpires.com, Paddock PRO answers questions about horses, jockeys, and track
  conditions. It also helps players, many of them placing their first wager of the year, think through
  wagers before deciding what, if anything, to bet. Getting ready took months of work. Scientists and
  architects from the AWS Generative AI Innovation Center worked side by side with the Churchill Downs
  engineering team as it prepared Paddock PRO for Derby traffic. They also helped design its next version
  on Amazon Bedrock AgentCore . In this post, we share how the Churchill Downs team prepared an agent
  built for 10–15 prompts per minute for hundreds of thousands of players. We cover the optimizations,
  the AgentCore architecture along with early results from a parallel prototype, and the evaluation design
  built around ground truth and simulated players. Why the Kentucky Derby is a hard peak for an agent
  Most AI assistants grow into
first_seen: '2026-12-16T09:52:07Z'
last_seen: '2026-12-16T09:52:07Z'
status: queued
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/how-churchill-downs-prepared-paddock-pro-for-derby-scale-on-amazon-bedrock/
  seen_at: '2026-12-16T09:52:07Z'
  metrics: {}
  kind: news
---

# Paddock PRO

This post is co-written with Ryan Kiel from AWS and Harold Reed from TwinSpires, a Churchill Downs company. Churchill Downs prepared Paddock PRO, its agentic AI assistant built on Amazon Bedrock, for Derby scale. Kentucky Derby day is the busiest afternoon of the year on TwinSpires, the company’s online wagering site. On TwinSpires.com, Paddock PRO answers questions about horses, jockeys, and track conditions. It also helps players, many of them placing their first wager of the year, think through wagers before deciding what, if anything, to bet. Getting ready took months of work. Scientists and architects from the AWS Generative AI Innovation Center worked side by side with the Churchill Downs engineering team as it prepared Paddock PRO for Derby traffic. They also helped design its next version on Amazon Bedrock AgentCore . In this post, we share how the Churchill Downs team prepared an agent built for 10–15 prompts per minute for hundreds of thousands of players. We cover the optimizations, the AgentCore architecture along with early results from a parallel prototype, and the evaluation design built around ground truth and simulated players. Why the Kentucky Derby is a hard peak for an agent Most AI assistants grow into

## 笔记


