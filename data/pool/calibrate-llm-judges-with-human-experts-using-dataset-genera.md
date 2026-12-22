---
slug: calibrate-llm-judges-with-human-experts-using-dataset-genera
name: Amazon Bedrock AgentCore
builder: ''
category: ''
summary_zh: Amazon Bedrock AgentCore 的评估能力用于持续检查智能体交互；本次说明聚焦如何用业务专家评分生成数据集，校准 LLM 评审员，使自动评分更接近专家判断。
inspiration: ''
summary_en: Amazon Bedrock AgentCore evaluation is used to continuously review agent interactions; this
  note focuses on generating datasets from business-expert scores to calibrate LLM judges so automated
  scores better match expert judgment.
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
url: https://aws.amazon.com/blogs/machine-learning/calibrate-llm-judges-with-human-experts-using-dataset-generation-in-amazon-bedrock-agentcore-evaluation/
canonical_url: https://aws.amazon.com/blogs/machine-learning/calibrate-llm-judges-with-human-experts-using-dataset-generation-in-amazon-bedrock-agentcore-evaluation
summary: An LLM-as-a-judge (LLMaaJ) uses a large language model (LLM) to review and score the responses
  or actions taken by a non-deterministic system. LLMaaJ allows for evaluation that is not purely deterministic
  and requires reasoning such as understanding the intent of queries and using context to judge aspects
  such as accuracy and tone. Teams use LLMaaJ continuously to evaluate many agent interactions, at a scale
  that would be difficult to sustain through manual review alone. They then use those scores to optimize
  the harness of the agent and improve it over time. This iteration loop only works when the judge’s scores
  are aligned with the judgment of subject matter experts (SMEs). A judge is aligned when its scores reflect
  how SMEs would judge the same response or action against the business requirements. This is harder than
  it sounds. An agent can reply clearly and confidently to a user’s request and still reach the wrong
  business outcome. A judge might see that reply and give it a good score because it is complete and well
  written, while an SME would rate the same session as a failure. To check whether a judge is aligned,
  you compare its scores with SME scores on
first_seen: '2026-12-22T03:21:00Z'
last_seen: '2026-12-22T03:21:00Z'
status: market_context
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/calibrate-llm-judges-with-human-experts-using-dataset-generation-in-amazon-bedrock-agentcore-evaluation/
  seen_at: '2026-12-22T03:21:00Z'
  metrics: {}
  kind: news
---

# Amazon Bedrock AgentCore

An LLM-as-a-judge (LLMaaJ) uses a large language model (LLM) to review and score the responses or actions taken by a non-deterministic system. LLMaaJ allows for evaluation that is not purely deterministic and requires reasoning such as understanding the intent of queries and using context to judge aspects such as accuracy and tone. Teams use LLMaaJ continuously to evaluate many agent interactions, at a scale that would be difficult to sustain through manual review alone. They then use those scores to optimize the harness of the agent and improve it over time. This iteration loop only works when the judge’s scores are aligned with the judgment of subject matter experts (SMEs). A judge is aligned when its scores reflect how SMEs would judge the same response or action against the business requirements. This is harder than it sounds. An agent can reply clearly and confidently to a user’s request and still reach the wrong business outcome. A judge might see that reply and give it a good score because it is complete and well written, while an SME would rate the same session as a failure. To check whether a judge is aligned, you compare its scores with SME scores on

## 笔记


