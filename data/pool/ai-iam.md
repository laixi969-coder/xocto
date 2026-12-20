---
slug: ai-iam
name: AI-IAM
builder: huizhi-ai
category: 基础层
summary_zh: 企业安全或平台团队在让 AI 代理调用内部系统时，用 AI-IAM 为代理签发和交换令牌、配置角色权限，并通过 APISIX 与 MCP 网关控制其可访问的接口；用户最终得到一套人类与代理共用的身份和密钥治理配置，具体部署与交付流程仍待核验。
inspiration: 趋势：AI 代理开始直接调用企业系统，身份与权限治理从“管人”扩展到“管代理”，代理持有过宽密钥成为新的安全缺口。切入：从已使用 APISIX 或 MCP 网关的企业平台团队进入，把代理令牌签发、权限收敛和审计做成可部署的治理层，按企业部署或网关接入收费，而不是只提供开源组件。
summary_en: Enterprise security or platform teams letting AI agents call internal systems use AI-IAM to
  issue and exchange tokens and configure role permissions for agents, controlling accessible APIs through
  APISIX and MCP gateways; users end up with a shared identity and key governance configuration for humans
  and agents, and deployment and delivery flow remain to be verified.
inspiration_en: 'Trend: AI agents are starting to call enterprise systems directly, so identity and permission
  governance is expanding from managing people to managing agents, and agents holding overly broad keys
  become a new security gap. Entry: start from enterprise platform teams already using APISIX or MCP gateways,
  package agent token issuance, permission narrowing, and auditing as a deployable governance layer, and
  charge per enterprise deployment or gateway integration rather than shipping only an open-source component.'
priority_review: false
project_type: open_source
industries:
- 企业软件与 IT 服务
- 网络安全
industries_en:
- Enterprise Software and IT Services
- Cybersecurity
jobs:
- 企业安全或平台团队在让 AI 代理调用内部系统时，通过 AI-IAM 为代理签发和交换令牌、配置角色权限，控制其可访问的接口与数据
- 平台工程师在接入 APISIX 或 MCP 网关时，用 AI-IAM 统一管理人类用户与 AI 代理的身份和密钥，避免代理持有过宽权限
jobs_en:
- Enterprise security or platform teams letting AI agents call internal systems use AI-IAM to issue and
  exchange tokens and configure role permissions for agents, controlling which APIs and data they can
  access
- Platform engineers integrating APISIX or MCP gateways use AI-IAM to manage identities and keys for both
  human users and AI agents, avoiding overly broad agent permissions
regions: []
regions_en: []
open_source: true
url: https://github.com/huizhi-ai/AI-IAM
canonical_url: https://github.com/huizhi-ai/AI-IAM
summary: Enterprise Identity, RBAC & Gateway Governance for Humans and AI Agents (OIDC/JWT, Token Exchange,
  sk_live Keys, APISIX & MCP Gateway)
first_seen: '2026-12-18T01:30:44Z'
last_seen: '2026-12-20T00:58:27Z'
status: queued
sources:
- github
sightings:
- source: github
  url: https://github.com/huizhi-ai/AI-IAM
  seen_at: '2026-12-20T00:58:27Z'
  metrics:
    stars: 829
    forks: 40
    open_issues: 13
  kind: product
---

# AI-IAM

Enterprise Identity, RBAC & Gateway Governance for Humans and AI Agents (OIDC/JWT, Token Exchange, sk_live Keys, APISIX & MCP Gateway)

## 笔记


