---
slug: fast-prompt-guard
name: fast-prompt-guard
builder: ocherry6622
category: 基础层
summary_zh: 应用开发者在把用户输入送入大模型前打开它，由轻量模型对文本做提示注入检测，输出是否拦截的判断；模型体积 1.15 MB、宣称 0.15 毫秒运行，具体检测准确率与误报率仍待核验。
inspiration: 趋势是提示注入防护从云端大模型下沉到可嵌入客户端的毫秒级小模型。切入可从客服、内部知识库等低延迟对话场景进入，按调用量或私有部署收费，但需先证明准确率与误报率。
summary_en: Application developers run it before sending user input to an LLM; a lightweight model screens
  the text for prompt injection and returns a block-or-pass judgment. It is 1.15 MB and claims 0.15 ms
  runtime, while detection accuracy and false-positive rates remain unverified.
inspiration_en: The trend is prompt-injection defense moving from cloud LLMs down to millisecond-scale
  small models embeddable in clients. An entry point is low-latency chat in customer service or internal
  knowledge bases, sold per call or as private deployment, but accuracy and false positives must be proven
  first.
priority_review: false
project_type: open_source
industries: []
industries_en: []
jobs:
- 应用开发者在把用户输入送入大模型前，用轻量模型筛查提示注入并决定是否拦截
- 客服或内部工具团队在低延迟对话链路中，对用户提交的文本做实时安全过滤
jobs_en:
- Application developers screening user input for prompt injection before sending it to an LLM and deciding
  whether to block it
- Customer-service or internal-tool teams filtering user-submitted text in real time within low-latency
  chat pipelines
regions: []
regions_en: []
open_source: true
url: https://github.com/anthod0/fast-prompt-guard
canonical_url: https://github.com/anthod0/fast-prompt-guard
summary: A 1.15 MB prompt injection model in TypeScript that runs in 0.15ms
first_seen: '2026-12-25T02:35:33Z'
last_seen: '2026-12-26T02:21:03Z'
status: watching
sources:
- hackernews
sightings:
- source: hackernews
  url: https://github.com/anthod0/fast-prompt-guard
  seen_at: '2026-12-26T02:21:03Z'
  metrics:
    points: 15
    comments: 3
  kind: product
---

# fast-prompt-guard

A 1.15 MB prompt injection model in TypeScript that runs in 0.15ms

## 笔记


