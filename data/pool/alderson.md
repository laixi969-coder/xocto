---
slug: alderson
name: alderson
builder: divergentlabsxyz
category: AI + 开发
summary_zh: 安全工程师或平台团队在部署 AI 代理和云服务时，把 Envoy、CloudTrail、主机及代理遥测交给自托管的 alderson 边车，由它进行流式安全检测；最终得到异常识别结果，具体检测规则、告警交付和人工处置流程仍待核验。
inspiration: 趋势是 AI 代理和云基础设施产生新的安全遥测，企业希望在本机或自有环境内处理；切入可从需要自托管、不能外发遥测的安全团队进入，卖点是本地流式检测而非通用日志平台。
summary_en: When deploying AI agents and cloud services, security engineers or platform teams feed Envoy,
  CloudTrail, host, and agent telemetry into the self-hosted alderson sidecar for streaming security detection.
  The output is anomaly identification, while detection rules, alert delivery, and human response workflows
  remain to be verified.
inspiration_en: The trend is that AI agents and cloud infrastructure generate new security telemetry that
  enterprises want processed in their own environment. A possible entry is security teams that need self-hosting
  and cannot send telemetry out, selling local streaming detection rather than a generic log platform.
priority_review: false
project_type: open_source
industries:
- 网络安全
- 云计算
industries_en:
- cybersecurity
- cloud computing
jobs:
- 安全工程师在部署 AI 代理或云服务时，把 Envoy、CloudTrail、主机和代理遥测送入自托管边车，以识别异常行为
- 平台团队在现有基础设施旁接入流式安全检测，减少把敏感遥测外发到第三方
jobs_en:
- Security engineers deploying AI agents or cloud services feed Envoy, CloudTrail, host, and agent telemetry
  into a self-hosted sidecar to identify anomalous behavior
- Platform teams attach streaming security detection beside existing infrastructure to reduce sending
  sensitive telemetry to third parties
regions: []
regions_en: []
open_source: true
url: https://github.com/divergentlabsxyz/alderson
canonical_url: https://github.com/divergentlabsxyz/alderson
summary: Self-hosted Rust + ONNX streaming security sidecar for Envoy, CloudTrail, Host, and AI-agent
  telemetry
first_seen: '2026-12-25T02:35:37Z'
last_seen: '2026-12-26T02:21:08Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://github.com/divergentlabsxyz/alderson
  seen_at: '2026-12-26T02:21:08Z'
  metrics:
    stars: 230
    forks: 23
    open_issues: 1
  kind: product
---

# alderson

Self-hosted Rust + ONNX streaming security sidecar for Envoy, CloudTrail, Host, and AI-agent telemetry

## 笔记


