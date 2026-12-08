---
slug: build-a-governed-generative-ai-inference-solution-on-amazon
name: Build a governed generative AI inference solution on Amazon Bedrock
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
url: https://aws.amazon.com/blogs/machine-learning/build-a-governed-generative-ai-inference-solution-on-amazon-bedrock/
canonical_url: https://aws.amazon.com/blogs/machine-learning/build-a-governed-generative-ai-inference-solution-on-amazon-bedrock
summary: 'In our work with customers, IT administrators who roll out Anthropic’s Claude models , OpenAI
  models, and open-weight models on Amazon Bedrock support several clients. Developers want coding agents
  such as Claude Code , OpenCode, Codex CLI, Pi, and Aider. Business teams want a desktop assistant such
  as Claude Desktop or ChatGPT Work, and internal applications call models through the AWS SDKs. Each
  use case shares the same governance needs: who is calling, which models and AWS Regions a caller can
  use, and what it costs. Without a shared control point, each team builds its own sign-in, model policy,
  and usage tracking for every client. No one has a single view of usage and cost across clients. The
  Governed generative AI inference solution on Amazon Bedrock sample shows how to deploy a shared set
  of controls for supported clients that invoke models in Amazon Bedrock. Users sign in with your OpenID
  Connect (OIDC) identity provider (IdP). AWS Security Token Service (AWS STS) then issues temporary credentials
  that AWS Identity and Access Management (IAM) scopes to approved models and Regions. Clients that get
  AWS credentials from the AWS profile that the sample installs use the same sign-in, IAM policy, and
  optional'
first_seen: '2026-12-08T07:43:35Z'
last_seen: '2026-12-08T07:43:35Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/build-a-governed-generative-ai-inference-solution-on-amazon-bedrock/
  seen_at: '2026-12-08T07:43:35Z'
  metrics: {}
  kind: news
---

# Build a governed generative AI inference solution on Amazon Bedrock

In our work with customers, IT administrators who roll out Anthropic’s Claude models , OpenAI models, and open-weight models on Amazon Bedrock support several clients. Developers want coding agents such as Claude Code , OpenCode, Codex CLI, Pi, and Aider. Business teams want a desktop assistant such as Claude Desktop or ChatGPT Work, and internal applications call models through the AWS SDKs. Each use case shares the same governance needs: who is calling, which models and AWS Regions a caller can use, and what it costs. Without a shared control point, each team builds its own sign-in, model policy, and usage tracking for every client. No one has a single view of usage and cost across clients. The Governed generative AI inference solution on Amazon Bedrock sample shows how to deploy a shared set of controls for supported clients that invoke models in Amazon Bedrock. Users sign in with your OpenID Connect (OIDC) identity provider (IdP). AWS Security Token Service (AWS STS) then issues temporary credentials that AWS Identity and Access Management (IAM) scopes to approved models and Regions. Clients that get AWS credentials from the AWS profile that the sample installs use the same sign-in, IAM policy, and optional

## 笔记


