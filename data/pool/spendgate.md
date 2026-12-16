---
slug: spendgate
name: spendgate
builder: proofofian
category: 基础层
summary_zh: 账户所有者在让 AI 代理从自己的链上账户付款时使用 spendgate，由链上模块按单笔上限、每日上限、收款白名单和到期时间限制支出；目前是本地原型，实际部署与交付仍待核验。
inspiration: 趋势是 AI 代理开始执行支付，需要可执行的支出边界；切入可从代理支付的风控与审计服务做起，但链上原型离真实资金场景仍有距离。
summary_en: Account owners letting AI agents pay from their on-chain accounts use spendgate, whose on-chain
  module limits spending by per-payment cap, daily cap, recipient allowlist, and expiry. It is currently
  a local prototype; actual deployment and delivery still need verification.
inspiration_en: The trend is AI agents executing payments, which requires enforceable spending boundaries.
  A possible entry is risk control and audit services for agent payments, though an on-chain prototype
  is still far from real-money use.
priority_review: false
project_type: open_source
industries:
- 区块链与加密支付
industries_en:
- Blockchain and Crypto Payments
jobs:
- 账户所有者在让 AI 代理代为付款时，用 spendgate 设置单笔上限、每日上限、收款白名单和到期时间
jobs_en:
- Account owners delegating payments to AI agents use spendgate to set per-payment caps, daily caps, recipient
  allowlists, and expiry
regions: []
regions_en: []
open_source: true
url: https://github.com/proofofian/spendgate
canonical_url: https://github.com/proofofian/spendgate
summary: 'A Cosmos SDK layer 1 where AI agents can spend from an owner''s account only within on-chain
  limits: a per-payment cap, a daily cap that resets at 00:00 UTC, a recipient allowlist and an expiry,
  enforced by a custom x/spendlimit module. Local prototype.'
first_seen: '2026-12-13T09:40:55Z'
last_seen: '2026-12-15T16:02:26Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://github.com/proofofian/spendgate
  seen_at: '2026-12-15T16:02:26Z'
  metrics:
    stars: 65
    forks: 1
    open_issues: 0
  kind: product
---

# spendgate

A Cosmos SDK layer 1 where AI agents can spend from an owner's account only within on-chain limits: a per-payment cap, a daily cap that resets at 00:00 UTC, a recipient allowlist and an expiry, enforced by a custom x/spendlimit module. Local prototype.

## 笔记


