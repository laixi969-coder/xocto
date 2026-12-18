---
slug: anthropic-sdk-rust
name: anthropic-sdk-rust
builder: anthropics
category: AI + 开发
summary_zh: Rust 后端工程师在需要把 Claude 模型接入现有服务时打开这个客户端库：它接收请求参数与鉴权信息，向 Claude API 发起调用并解析返回结果，最终交付可编译的 Rust
  调用代码；具体重试、流式与错误处理细节仍待核验。
inspiration: 趋势：模型厂商开始为 Rust 这类系统语言补齐官方客户端，说明模型调用正从脚本原型进入生产服务。切入：可从 Rust 服务端的模型接入与可观测性环节进入，例如面向已有 Rust
  后端的调用封装与成本监控，而非再做通用 SDK。
summary_en: 'Rust backend engineers open this client library when wiring Claude models into existing services:
  it takes request parameters and credentials, calls the Claude API and parses responses, delivering compilable
  Rust call code; retry, streaming and error-handling details remain to be verified.'
inspiration_en: 'Trend: model vendors are shipping official clients for systems languages like Rust, signaling
  model calls moving from scripts into production services. Entry: start from model integration and observability
  in Rust backends, e.g. call wrappers and cost monitoring for existing Rust services, rather than another
  generic SDK.'
priority_review: true
project_type: open_source
industries:
- 软件开发
industries_en:
- Software development
jobs:
- Rust 后端工程师在需要调用 Claude 模型时，用该客户端库把模型请求接入现有 Rust 服务，完成调用与错误处理
- 平台团队在评估模型接入方案时，用该库替代自行封装 HTTP 请求，完成鉴权、重试与响应解析
jobs_en:
- Rust backend engineers calling Claude models use this client library to wire model requests into existing
  Rust services, handling calls and errors
- Platform teams evaluating model integration use the library instead of hand-rolled HTTP calls to handle
  auth, retries and response parsing
regions: []
regions_en: []
open_source: true
url: https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/rust
canonical_url: https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/rust
summary: Anthropic's client library for the Claude API (public beta)
first_seen: '2026-12-17T02:25:47Z'
last_seen: '2026-12-18T01:30:44Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/rust
  seen_at: '2026-12-18T01:30:44Z'
  metrics:
    stars: 158
    forks: 16
    open_issues: 21
  kind: product
---

# anthropic-sdk-rust

Anthropic's client library for the Claude API (public beta)

## 笔记


