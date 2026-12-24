---
slug: chicane
name: chicane
builder: manifold-security
category: AI + 开发
summary_zh: chicane 是 Manifold Security 开源的 Go 欺骗代理，面向自主 AI 代理可能误用凭证或调用 API 的场景。安全工程师部署后，它把代理请求引向假凭证、诱饵
  API 与模拟写入，让团队观察代理行为而不触碰真实系统；具体部署方式与拦截范围仍待核验。
inspiration: 趋势是自主代理进入企业系统后，安全边界从拦截人转向识别并误导机器行为。切入可从需要让代理访问内部 API 的企业安全团队进入，按代理流量或部署席位收费；但代理绕过代理层、误判诱饵等边界仍需验证。
summary_en: chicane is an open-source Go deception proxy from Manifold Security for scenarios where autonomous
  AI agents may misuse credentials or call APIs. Once deployed by security engineers, it diverts agent
  requests into fake credentials, decoy APIs and simulated writes, letting teams observe agent behavior
  without touching real systems; deployment details and interception scope remain to be verified.
inspiration_en: The trend is that as autonomous agents enter enterprise systems, security shifts from
  blocking humans to identifying and misleading machine behavior. An entry point is enterprise security
  teams that must let agents access internal APIs, priced per agent traffic or seat; whether agents bypass
  the proxy or misjudge decoys still needs verification.
priority_review: false
project_type: open_source
industries:
- 网络安全
- 企业 IT 安全
industries_en:
- cybersecurity
- enterprise IT security
jobs:
- 企业安全工程师在自主 AI 代理可能误触生产凭证或 API 时，处理代理发出的请求，将其引向假凭证与诱饵接口，产出可观察的代理行为记录并避免真实写入
jobs_en:
- Enterprise security engineers, when autonomous AI agents may touch production credentials or APIs, process
  agent requests by diverting them to fake credentials and decoy endpoints, producing observable agent
  behavior records while avoiding real writes
regions: []
regions_en: []
open_source: true
url: https://manifold.security
canonical_url: https://manifold.security
summary: Open-source deception proxy for AI attackers. Divert autonomous agents into fake credentials,
  decoy APIs and simulated writes. Written in Go.
first_seen: '2026-12-20T00:58:27Z'
last_seen: '2026-12-24T02:39:28Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://manifold.security
  seen_at: '2026-12-24T02:39:28Z'
  metrics:
    stars: 228
    forks: 13
    open_issues: 4
  kind: product
---

# chicane

Open-source deception proxy for AI attackers. Divert autonomous agents into fake credentials, decoy APIs and simulated writes. Written in Go.

## 笔记


