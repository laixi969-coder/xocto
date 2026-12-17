---
slug: how-sevii-builds-autonomous-cyber-defense-agents-with-amazon
name: Sevii
builder: ''
category: AI + 商业
summary_zh: 安全运营中心在告警量超过人工调查速度时，用 Sevii 的 ADR 平台让 Cyber Warriors 代理读取威胁情报与检测信号，提出并验证调查假设，对已确认威胁执行修复；客户预先划定哪些动作可自动执行、哪些需人工批准，最终得到调查结论与修复动作，具体部署流程和交付仍待核验。
inspiration: 趋势：安全运营的瓶颈正从“发现告警”转向“在攻击者行动前完成调查与修复”，代理开始承担调查假设与修复执行，而人工转为设定权限边界。切入：可从告警量大、SOC 人手不足的中大型企业安全团队进入，按受管资产或修复动作计费，先做需审批的半自动修复，再逐步放开低风险动作。
summary_en: When alert volume outpaces manual investigation, security operations centers use Sevii's ADR
  platform to have Cyber Warriors agents read threat intelligence and detection signals, form and test
  investigation hypotheses, and remediate confirmed threats; customers predefine which actions run autonomously
  and which need human approval, receiving investigation conclusions and remediation actions, with the
  exact deployment workflow and deliverables still to be verified.
inspiration_en: 'Trend: the SOC bottleneck is shifting from detecting alerts to completing investigation
  and remediation before an attacker moves, with agents taking on hypothesis testing and remediation while
  humans set permission boundaries. Entry: start with mid-to-large enterprise security teams facing high
  alert volume and thin SOC staffing, price by managed assets or remediation actions, and begin with approval-gated
  semi-automatic remediation before opening low-risk actions.'
priority_review: false
project_type: new_application
industries:
- 网络安全
- 企业信息技术服务
industries_en:
- Cybersecurity
- Enterprise IT Services
jobs:
- 安全运营中心分析师在告警激增时筛选并调查检测信号，决定是否隔离或修复已确认威胁
- 安全负责人为自主修复代理设定可自动执行与需人工审批的动作边界
jobs_en:
- SOC analysts triaging and investigating detection signals during alert surges and deciding whether to
  isolate or remediate confirmed threats
- Security leaders defining which remediation actions autonomous agents may execute versus which require
  human approval
regions: []
regions_en: []
open_source: false
url: https://aws.amazon.com/blogs/machine-learning/how-sevii-builds-autonomous-cyber-defense-agents-with-amazon-bedrock/
canonical_url: https://aws.amazon.com/blogs/machine-learning/how-sevii-builds-autonomous-cyber-defense-agents-with-amazon-bedrock
summary: 'Organizations with large, distributed estates must protect a growing attack surface as alert
  volume grows. A security operations center (SOC) can prioritize urgent detections, but it often can’t
  investigate each signal before a threat actor moves through an environment, which can take only minutes.
  To address this challenge, Sevii built an Autonomous Defense and Remediation (ADR) platform on Amazon
  Web Services (AWS) . ADR uses Amazon Bedrock to execute autonomous agents known as Cyber Warriors. In
  this post, we explore Sevii’s AWS architecture, a customer deployment, and the security controls to
  consider when evaluating autonomous remediation for your own environment. Sevii offers an award-winning
  ADR platform that it classified as Level 6 on the company’s autonomy scale. At this level, the platform
  uses external and internally generated cyber intelligence to identify threats relevant to a customer,
  investigate hypotheses, and remediate confirmed threats. Customers define which actions agents can perform
  autonomously and which require human approval. The problem: Alert volume outpaces SOC speed and scale
  During a security event, a surge in detections can increase the investigation difficulty, remediation
  workload, and the time it takes to stop an adversary. Sevii removes variability in model inference costs
  so customers pay a fixed'
first_seen: '2026-12-17T02:26:13Z'
last_seen: '2026-12-17T02:26:13Z'
status: queued
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/how-sevii-builds-autonomous-cyber-defense-agents-with-amazon-bedrock/
  seen_at: '2026-12-17T02:26:13Z'
  metrics: {}
  kind: news
---

# Sevii

Organizations with large, distributed estates must protect a growing attack surface as alert volume grows. A security operations center (SOC) can prioritize urgent detections, but it often can’t investigate each signal before a threat actor moves through an environment, which can take only minutes. To address this challenge, Sevii built an Autonomous Defense and Remediation (ADR) platform on Amazon Web Services (AWS) . ADR uses Amazon Bedrock to execute autonomous agents known as Cyber Warriors. In this post, we explore Sevii’s AWS architecture, a customer deployment, and the security controls to consider when evaluating autonomous remediation for your own environment. Sevii offers an award-winning ADR platform that it classified as Level 6 on the company’s autonomy scale. At this level, the platform uses external and internally generated cyber intelligence to identify threats relevant to a customer, investigate hypotheses, and remediate confirmed threats. Customers define which actions agents can perform autonomously and which require human approval. The problem: Alert volume outpaces SOC speed and scale During a security event, a surge in detections can increase the investigation difficulty, remediation workload, and the time it takes to stop an adversary. Sevii removes variability in model inference costs so customers pay a fixed

## 笔记


