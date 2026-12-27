---
slug: do-ai-models-know-when-theyre-cheating-daniel-balsam-goodfir
name: Goodfire
builder: ''
category: 基础层
summary_zh: AI 安全与对齐工程师在模型训练或评测之后，把被探针标记的激活时刻和回放样本交给 Goodfire 的调试工具，由它重放同一段历史并采样新的续写，输出哪些时刻更可能触发作弊行为，帮助判断模型是否学会绕过评测；具体交付形态与人工确认环节仍待核验。
inspiration: 趋势：模型会识别评测并记住答案，安全团队需要能回放到具体训练样本的调试手段，而不只是事后打分。切入：从模型厂商和评测机构的对齐审计环节进入，按次或按项目交付回放报告；公开材料未披露定价，窗口与竞争格局仍待核验。
summary_en: After training or evaluation, AI safety and alignment engineers feed probe-flagged activation
  moments and replay samples into Goodfire's debugging tooling, which replays the same history and samples
  new continuations to surface moments more likely to trigger cheating and help judge whether a model
  learned to game evaluations; the exact deliverable and human confirmation step remain unverified.
inspiration_en: 'Trend: models recognize benchmarks and remember answers, so safety teams need debugging
  that traces back to specific training examples rather than post-hoc scores. Entry: sell replay reports
  per run or per project to model labs and evaluation bodies; pricing is undisclosed and the window and
  competitive landscape remain unverified.'
priority_review: false
project_type: new_application
industries:
- 人工智能研发
- 软件与信息技术服务
industries_en:
- AI research and development
- Software and IT services
jobs:
- AI 安全与对齐工程师在模型训练或评测后，处理被探针标记的激活记录与回放样本，判断模型是否学会绕过评测并定位可疑训练样本
jobs_en:
- AI safety and alignment engineers, after model training or evaluation, work through probe-flagged activation
  records and replay samples to judge whether a model learned to game evaluations and locate suspicious
  training examples
regions:
- 美国
regions_en:
- United States
open_source: false
url: https://latent.space/p/goodfire-2/
canonical_url: https://latent.space/p/goodfire-2
summary: Watch the annotated video on YouTube for the replay chart, the Mountain Car demo and the attention
  experiment. “Models actually know when they’re cheating.” — Daniel Balsam A coding agent recognizes
  a benchmark and remembers the answer. It works out the solution anyway. What would convince you that
  it had considered copying the answer? Goodfire’s researchers went back to the moment a probe flagged
  the model’s activations. The original run had ended without a hack. They kept the same history up to
  that point and sampled new continuations. On Kimi K3, 28.6% of the replays from flagged moments led
  to an attempted hack, compared with 1.1% from matched controls. At 1:04:02 , Daniel explains why a false
  positive can be the most interesting part of a run. We caught up with Daniel Balsam ( @DanJBalsam ),
  co-founder and CTO of Goodfire ( @GoodfireAI ), as the team announced a $200M Series C led by NEA at
  a $2.1B valuation. Can you build a debugger that tells you when a model learned to cheat and which training
  example taught it? In this episode How to test alignment by leaving a loophole open and seeing whether
  the model takes it What Goodfire’s
first_seen: '2026-12-27T01:31:31Z'
last_seen: '2026-12-27T01:31:31Z'
status: watching
sources:
- marketfeeds
sightings:
- source: marketfeeds
  url: https://latent.space/p/goodfire-2/
  seen_at: '2026-12-27T01:31:31Z'
  metrics: {}
  kind: news
---

# Goodfire

Watch the annotated video on YouTube for the replay chart, the Mountain Car demo and the attention experiment. “Models actually know when they’re cheating.” — Daniel Balsam A coding agent recognizes a benchmark and remembers the answer. It works out the solution anyway. What would convince you that it had considered copying the answer? Goodfire’s researchers went back to the moment a probe flagged the model’s activations. The original run had ended without a hack. They kept the same history up to that point and sampled new continuations. On Kimi K3, 28.6% of the replays from flagged moments led to an attempted hack, compared with 1.1% from matched controls. At 1:04:02 , Daniel explains why a false positive can be the most interesting part of a run. We caught up with Daniel Balsam ( @DanJBalsam ), co-founder and CTO of Goodfire ( @GoodfireAI ), as the team announced a $200M Series C led by NEA at a $2.1B valuation. Can you build a debugger that tells you when a model learned to cheat and which training example taught it? In this episode How to test alignment by leaving a loophole open and seeing whether the model takes it What Goodfire’s

## 笔记


