---
slug: cyber-security-llm-training-and-long-context-inference-at-tr
name: TrendAI
builder: ''
category: AI + 商业
summary_zh: 安全分析师在调查告警时，把大量端点与安全遥测交给 TrendAI 定制的较小语言模型，由模型基于证据判断是否为真实攻击并给出可解释结论。最终交付是供分析师评估和行动的判断与解释；具体产品形态、定价与部署方式公开材料未说明。
inspiration: 趋势：安全运营正把长上下文遥测分析交给定制小模型，以控制成本与延迟。切入：可从误报分流环节进入，按调查结果或告警处理量收费；但需先确认模型在真实告警上的准确率与人工复核边界。
summary_en: During alert investigations, security analysts feed large volumes of endpoint and security
  telemetry to TrendAI's customized smaller language models, which judge whether activity is a real attack
  and provide explainable conclusions grounded in evidence. The deliverable is a judgment and explanation
  for analysts to evaluate and act on; product form, pricing, and deployment are not described in public
  materials.
inspiration_en: 'Trend: security operations are moving long-context telemetry analysis to customized small
  models to control cost and latency. Entry: start at the false-positive triage step and charge per investigation
  result or alert volume; accuracy on real alerts and human review boundaries must be confirmed first.'
priority_review: false
project_type: ai_transformation
industries:
- 网络安全
industries_en:
- Cybersecurity
jobs:
- 安全分析师在调查告警时，用模型分析大量端点与安全遥测，区分真实攻击与正常运维活动
- 安全团队评估模型输出时，要求模型基于所给证据给出可解释的判断
jobs_en:
- Security analysts use models to analyze large volumes of endpoint and security telemetry during alert
  investigations, distinguishing real attacks from benign operations
- Security teams evaluating model output require evidence-grounded, explainable judgments
regions: []
regions_en: []
open_source: false
url: https://aws.amazon.com/blogs/machine-learning/cyber-security-llm-training-and-long-context-inference-at-trendai/
canonical_url: https://aws.amazon.com/blogs/machine-learning/cyber-security-llm-training-and-long-context-inference-at-trendai
summary: 'This post was co-written by TrendAI and Amazon Web Services (AWS) with technical advisory from
  the AWS Forward Deployed Engineering (FDE). Cyber security professionals analyze large volumes of endpoint
  and security telemetry to distinguish genuine attacks from benign operational activity. Getting this
  distinction right has direct operational and business impact: false positives consume analysts’ time
  and slow investigations, whereas missed threats can delay response and increase business risk. This
  distinction is challenging even for frontier-sized large language models (LLMs), and applying them to
  large volumes of telemetry also raises cost and latency concerns. A suspicious keyword or process name
  might indicate an attack, but it can also appear during legitimate administration. As you evaluate a
  cyber security model, you need more than an accurate label. The model should ground its decisions in
  the supplied evidence, reason about the surrounding context, and provide explanations that security
  analysts can evaluate and act on. In this post, we describe how TrendAI and the AWS Forward Deployed
  Engineering (FDE) worked together to improve these capabilities, helping security teams investigate
  threats faster and use their expertise more effectively. To address this challenge, TrendAI develops
  customized smaller language models for long-context cyber security analysis. Customizing a'
first_seen: '2026-12-22T03:21:00Z'
last_seen: '2026-12-22T03:21:00Z'
status: watching
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/cyber-security-llm-training-and-long-context-inference-at-trendai/
  seen_at: '2026-12-22T03:21:00Z'
  metrics: {}
  kind: news
---

# TrendAI

This post was co-written by TrendAI and Amazon Web Services (AWS) with technical advisory from the AWS Forward Deployed Engineering (FDE). Cyber security professionals analyze large volumes of endpoint and security telemetry to distinguish genuine attacks from benign operational activity. Getting this distinction right has direct operational and business impact: false positives consume analysts’ time and slow investigations, whereas missed threats can delay response and increase business risk. This distinction is challenging even for frontier-sized large language models (LLMs), and applying them to large volumes of telemetry also raises cost and latency concerns. A suspicious keyword or process name might indicate an attack, but it can also appear during legitimate administration. As you evaluate a cyber security model, you need more than an accurate label. The model should ground its decisions in the supplied evidence, reason about the surrounding context, and provide explanations that security analysts can evaluate and act on. In this post, we describe how TrendAI and the AWS Forward Deployed Engineering (FDE) worked together to improve these capabilities, helping security teams investigate threats faster and use their expertise more effectively. To address this challenge, TrendAI develops customized smaller language models for long-context cyber security analysis. Customizing a

## 笔记


