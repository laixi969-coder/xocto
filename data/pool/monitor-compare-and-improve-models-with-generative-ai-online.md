---
slug: monitor-compare-and-improve-models-with-generative-ai-online
name: Amazon SageMaker AI
builder: ''
category: ''
summary_zh: AWS 在 SageMaker AI 中新增生成式 AI 在线模型监控，按最短 5 分钟周期采样线上请求与响应，用内置或自定义评估器打分并写入 CloudWatch 告警，覆盖 SageMaker
  端点与 Bedrock 模型。
inspiration: ''
summary_en: AWS added generative AI online model monitoring to SageMaker AI, sampling live requests and
  responses as often as every 5 minutes, scoring them with built-in or custom evaluators, and writing
  results and alarms to CloudWatch across SageMaker endpoints and Bedrock models.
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
url: https://aws.amazon.com/blogs/machine-learning/monitor-compare-and-improve-models-with-generative-ai-online-model-monitoring-in-sagemaker-ai-optimizer/
canonical_url: https://aws.amazon.com/blogs/machine-learning/monitor-compare-and-improve-models-with-generative-ai-online-model-monitoring-in-sagemaker-ai-optimizer
summary: 'A generative AI assistant can start giving worse answers the day it reaches production, and
  your operational dashboards may not show it. A support assistant that invents a restocking fee or stops
  answering shipping questions because a retrieval step dropped part of its context still returns HTTP
  200 with normal latency. The question you need answered: is each answer good enough? Generative AI online
  model monitoring in Amazon SageMaker AI answers that question on live traffic. On a schedule as frequently
  as every 5 minutes, it samples the requests and responses your model served (each pair is a trace).
  It scores each response with an evaluator and checks it against a pass condition you define. It writes
  per-trace results, the evaluator’s reasoning, and pass rates to Amazon CloudWatch, where you can set
  alarms on them. The evaluator can be a built-in large language model (LLM) judge, your own LLM-as-a-judge
  prompt, or a custom scorer you write as an AWS Lambda function. It monitors models on SageMaker AI endpoints
  and on Amazon Bedrock. On an endpoint, it can score each variant separately, including a shadow variant
  that receives a copy of production traffic. In this post, we set up and use'
first_seen: '2026-12-16T09:52:07Z'
last_seen: '2026-12-16T09:52:07Z'
status: market_context
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/monitor-compare-and-improve-models-with-generative-ai-online-model-monitoring-in-sagemaker-ai-optimizer/
  seen_at: '2026-12-16T09:52:07Z'
  metrics: {}
  kind: news
---

# Amazon SageMaker AI

A generative AI assistant can start giving worse answers the day it reaches production, and your operational dashboards may not show it. A support assistant that invents a restocking fee or stops answering shipping questions because a retrieval step dropped part of its context still returns HTTP 200 with normal latency. The question you need answered: is each answer good enough? Generative AI online model monitoring in Amazon SageMaker AI answers that question on live traffic. On a schedule as frequently as every 5 minutes, it samples the requests and responses your model served (each pair is a trace). It scores each response with an evaluator and checks it against a pass condition you define. It writes per-trace results, the evaluator’s reasoning, and pass rates to Amazon CloudWatch, where you can set alarms on them. The evaluator can be a built-in large language model (LLM) judge, your own LLM-as-a-judge prompt, or a custom scorer you write as an AWS Lambda function. It monitors models on SageMaker AI endpoints and on Amazon Bedrock. On an endpoint, it can score each variant separately, including a shadow variant that receives a copy of production traffic. In this post, we set up and use

## 笔记


