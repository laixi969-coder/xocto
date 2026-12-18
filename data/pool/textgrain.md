---
slug: textgrain
name: textGrain
builder: openai
category: 基础层
summary_zh: 模型部署团队在生成文本时调用 textGrain 的参考实现，按熵校准方式嵌入水印；内容审核或来源核验人员随后检测文本是否带有该水印。仓库目前只提供参考实现，具体检测流程、误判率和生产交付仍待核验。
inspiration: 趋势是模型厂商开始把生成文本的来源标记做成可公开复现的基础设施，而不是只停留在政策声明。切入可放在内容平台、新闻机构和模型部署方的合规审核环节：把水印嵌入与检测做成可审计的交付服务，但需先确认检测准确率和跨模型兼容性。
summary_en: Model deployment teams call textGrain's reference implementation to embed an entropy-calibrated
  watermark while generating text; content reviewers or provenance verifiers then test whether the text
  carries that watermark. The repository currently offers only a reference implementation, and the detection
  workflow, error rates and production delivery remain unverified.
inspiration_en: 'The trend is that model vendors are turning provenance marking of generated text into
  publicly reproducible infrastructure rather than policy statements alone. An entry point is compliance
  review for content platforms, newsrooms and model deployers: offer auditable watermark embedding and
  detection as a delivered service, after confirming detection accuracy and cross-model compatibility.'
priority_review: true
project_type: open_source
industries: []
industries_en: []
jobs:
- 内容平台审核人员处理模型生成文本时，需要判断文本是否带有可检测的来源水印
- 模型部署团队在生成文本时嵌入水印，并在下游检测环节核验来源
jobs_en:
- Content-platform reviewers handling model-generated text need to determine whether it carries a detectable
  provenance watermark
- Model deployment teams embed watermarks during text generation and verify provenance downstream
regions: []
regions_en: []
open_source: true
url: https://github.com/openai/textgrain
canonical_url: https://github.com/openai/textgrain
summary: 'Python reference implementation of "textGrain: Entropy-Calibrated Watermarking for Language
  Model Text."'
first_seen: '2026-12-09T06:46:25Z'
last_seen: '2026-12-18T01:30:44Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://github.com/openai/textgrain
  seen_at: '2026-12-18T01:30:44Z'
  metrics:
    stars: 55
    forks: 8
    open_issues: 0
  kind: product
---

# textGrain

Python reference implementation of "textGrain: Entropy-Calibrated Watermarking for Language Model Text."

## 笔记


