---
slug: from-baseline-to-best-model-customizing-and-hosting-models-w
name: Amazon SageMaker AI optimizer
builder: ''
category: ''
summary_zh: 机器学习工程师和数据科学家在需要为特定领域或任务定制基础模型时，打开 SageMaker Studio 的 Optimize 或通过 SDK、编码代理调用该代理，输入任务描述与质量门槛；代理提出方案、测试
  Bedrock 与 JumpStart 的现成模型并尝试提示优化到微调的实验，创建资源或产生费用的步骤由用户批准，最终交付经评估的模型方案与托管配置。
inspiration: ''
summary_en: When ML engineers and data scientists need to customize foundation models for a domain or
  task, they open Optimize in SageMaker Studio or call the agent via SDK or coding agents, describe the
  task and quality bar; the agent proposes a plan, tests off-the-shelf Bedrock and JumpStart models, and
  runs experiments from prompt optimization to fine-tuning, with user approval for any resource creation
  or cost, delivering an evaluated model plan and hosting configuration.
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
url: https://aws.amazon.com/blogs/machine-learning/from-baseline-to-best-model-customizing-and-hosting-models-with-sagemaker-ai-optimizer/
canonical_url: https://aws.amazon.com/blogs/machine-learning/from-baseline-to-best-model-customizing-and-hosting-models-with-sagemaker-ai-optimizer
summary: Customizing large language models (LLMs) and other foundation models (FMs) for particular domains
  or for specific tasks can increase performance, improve cost-efficiency, or support use cases with certain
  data and model sovereignty requirements. However, choosing the right fine-tuning technique, designing
  evaluation metrics, creating a golden dataset, and determining hosting requirements require specialized
  knowledge and experience. Amazon SageMaker AI now offers Amazon SageMaker AI optimizer , an agent-guided
  experience for machine learning (ML) engineers and data scientists. You describe your task and your
  quality bar, and an AI agent proposes a plan, tests off-the-shelf models from Amazon Bedrock and Amazon
  SageMaker JumpStart , and tries experiments from prompt optimization to fine-tuning. You approve each
  step that creates resources or costs money. The experience is available in Amazon SageMaker Studio (choose
  Optimize from Applications ), through the SageMaker Python SDK , and through SageMaker Agent Skills
  in coding agents such as Claude or Codex. In this post, we walk through the fine-tuning, leaderboard,
  and model hosting features of SageMaker AI optimizer. The AI agent creates a project and generates a
  plan to achieve the goal you specify. Depending on the use case, this includes suggesting suitable evaluation
  metrics, building the evaluation and
first_seen: '2026-12-18T01:31:07Z'
last_seen: '2026-12-18T01:31:07Z'
status: market_context
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/from-baseline-to-best-model-customizing-and-hosting-models-with-sagemaker-ai-optimizer/
  seen_at: '2026-12-18T01:31:07Z'
  metrics: {}
  kind: news
---

# Amazon SageMaker AI optimizer

Customizing large language models (LLMs) and other foundation models (FMs) for particular domains or for specific tasks can increase performance, improve cost-efficiency, or support use cases with certain data and model sovereignty requirements. However, choosing the right fine-tuning technique, designing evaluation metrics, creating a golden dataset, and determining hosting requirements require specialized knowledge and experience. Amazon SageMaker AI now offers Amazon SageMaker AI optimizer , an agent-guided experience for machine learning (ML) engineers and data scientists. You describe your task and your quality bar, and an AI agent proposes a plan, tests off-the-shelf models from Amazon Bedrock and Amazon SageMaker JumpStart , and tries experiments from prompt optimization to fine-tuning. You approve each step that creates resources or costs money. The experience is available in Amazon SageMaker Studio (choose Optimize from Applications ), through the SageMaker Python SDK , and through SageMaker Agent Skills in coding agents such as Claude or Codex. In this post, we walk through the fine-tuning, leaderboard, and model hosting features of SageMaker AI optimizer. The AI agent creates a project and generates a plan to achieve the goal you specify. Depending on the use case, this includes suggesting suitable evaluation metrics, building the evaluation and

## 笔记


