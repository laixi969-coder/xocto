---
slug: how-to-use-prompt-caching-for-llms-on-amazon-sagemaker-ai
name: How to use prompt caching for LLMs on Amazon SageMaker AI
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
url: https://aws.amazon.com/blogs/machine-learning/how-to-use-prompt-caching-for-llms-on-amazon-sagemaker-ai/
canonical_url: https://aws.amazon.com/blogs/machine-learning/how-to-use-prompt-caching-for-llms-on-amazon-sagemaker-ai
summary: 'With prompt caching, an inference engine keeps the intermediate key/value (KV) state it computed
  for a prompt prefix and reuses it on later requests that begin the same way. A cache hit skips the prefill
  work for the shared prefix, which lowers time-to-first-token (TTFT) and frees GPU capacity for more
  requests. Prompt caching is often assumed to be a feature of managed model APIs only. It isn’t: it is
  a property of the inference engine. If your prompts share a long system instruction, tool schema, or
  few-shot block, an engine without prefix caching re-runs prefill over the same thousands of tokens on
  every request, and you pay GPU time for work it did moments earlier. In this post we show how to use
  prefix caching with large language models (LLMs) on Amazon SageMaker AI, using the AWS SGLang Deep Learning
  Container (DLC) and SGLang’s RadixAttention. We deployed DeepSeek-R1-Distill-Qwen-1.5B and DeepSeek-R1-Distill-Qwen-7B
  to SageMaker AI real-time endpoints on a single-GPU ml.g5.xlarge instance (24 GB GPU memory) and measured,
  with the cache on and off: TTFT on a cache hit dropped 86.3% for the 7B model with a 2,048-token shared
  prefix (530.3 ms to 72.6 ms), and 96.4% at 8,192 tokens, with a'
first_seen: '2026-12-08T07:43:35Z'
last_seen: '2026-12-08T07:43:35Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/how-to-use-prompt-caching-for-llms-on-amazon-sagemaker-ai/
  seen_at: '2026-12-08T07:43:35Z'
  metrics: {}
  kind: news
---

# How to use prompt caching for LLMs on Amazon SageMaker AI

With prompt caching, an inference engine keeps the intermediate key/value (KV) state it computed for a prompt prefix and reuses it on later requests that begin the same way. A cache hit skips the prefill work for the shared prefix, which lowers time-to-first-token (TTFT) and frees GPU capacity for more requests. Prompt caching is often assumed to be a feature of managed model APIs only. It isn’t: it is a property of the inference engine. If your prompts share a long system instruction, tool schema, or few-shot block, an engine without prefix caching re-runs prefill over the same thousands of tokens on every request, and you pay GPU time for work it did moments earlier. In this post we show how to use prefix caching with large language models (LLMs) on Amazon SageMaker AI, using the AWS SGLang Deep Learning Container (DLC) and SGLang’s RadixAttention. We deployed DeepSeek-R1-Distill-Qwen-1.5B and DeepSeek-R1-Distill-Qwen-7B to SageMaker AI real-time endpoints on a single-GPU ml.g5.xlarge instance (24 GB GPU memory) and measured, with the cache on and off: TTFT on a cache hit dropped 86.3% for the 7B model with a 2,048-token shared prefix (530.3 ms to 72.6 ms), and 96.4% at 8,192 tokens, with a

## 笔记


