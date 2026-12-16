---
slug: ai-agent-attack-signatures
name: ai-agent-attack-signatures
builder: Raven-Gt
category: AI + 开发
summary_zh: 安全团队在排查未知网络流量时，需判断请求来自人工渗透测试还是 AI 自动化攻击代理。该项目审计了 65 个主流渗透框架的流量特征，发现仅 10 个会在目标端留下可归属指纹，其余 55
  个无法区分。交付物为一份开源检测方法与签名文档，具体部署到生产 SOC 的流程仍待核验。
inspiration: 趋势：AI 代理将渗透测试自动化，但 65 个框架中 55 个不留指纹，现有 WAF 规则大面积失效。切入：面向中大型企业 SOC，按可检测覆盖度收费，帮其把 AI 代理流量纳入告警流程；或向渗透工具厂商出售指纹签名作为合规交付件。
summary_en: Security teams triaging unknown network traffic must distinguish human pentesters from AI
  agents. This open-source audit of 65 frameworks finds only 10 leave a target-side fingerprint. Detection
  methodology and signatures provided; SOC deployment unverified.
inspiration_en: 'Trend: AI agents automate penetration testing, but 55 of 65 frameworks evade detection,
  invalidating existing WAF rules. Entry: sell detection-coverage reports to mid-size SOC teams, or license
  fingerprint signatures to pentest tool vendors as compliance deliverables.'
priority_review: false
project_type: open_source
industries:
- 网络安全
industries_en:
- Cybersecurity
jobs:
- 安全运营分析师
- 渗透测试工程师
jobs_en:
- Security Operations Analyst
- Penetration Tester
regions: []
regions_en: []
open_source: true
url: https://github.com/Raven-Gt/ai-agent-attack-signatures/blob/main/paper/main.pdf
canonical_url: https://github.com/Raven-Gt/ai-agent-attack-signatures/blob/main/paper/main.pdf
summary: Traffic signatures and detection methodology for AI-powered penetration-testing agents. Audited
  65 frameworks; only 10 leave an attributable fingerprint on the target side.
first_seen: '2026-12-03T21:33:32Z'
last_seen: '2026-12-16T09:51:35Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://github.com/Raven-Gt/ai-agent-attack-signatures/blob/main/paper/main.pdf
  seen_at: '2026-12-16T09:51:35Z'
  metrics:
    stars: 81
    forks: 17
    open_issues: 6
  kind: product
---

# ai-agent-attack-signatures

Traffic signatures and detection methodology for AI-powered penetration-testing agents. Audited 65 frameworks; only 10 leave an attributable fingerprint on the target side.

## 笔记


