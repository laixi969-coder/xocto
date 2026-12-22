---
slug: legacy-etl-migration-with-snaplogic-and-amazon-bedrock-agent
name: SnapLogic Intelligent Modernizer
builder: ''
category: AI + 开发
summary_zh: 企业数据平台工程师在把 Informatica PowerCenter、IBM DataStage 等旧集成工作流迁往云端时打开 SLIM：AI 代理读取旧流程定义，生成 SnapLogic
  等价流程，并执行测试和文档生成，最终交付可运行的迁移结果；人工仍需确认生成流程与测试结果。
inspiration: 趋势是 AI 开始接手企业软件迁移中“读懂旧流程、重写、测试”的重复劳动，而非只做代码补全。切入可从仍依赖稀缺旧平台工程师的金融、零售数据团队入手，按迁移项目或流程数量收费，先做单一旧平台到目标平台的确定性转换。
summary_en: 'Data platform engineers migrating legacy integration workflows from Informatica PowerCenter
  or IBM DataStage to the cloud open SLIM: AI agents read legacy workflow definitions, generate SnapLogic
  equivalents, and run tests and documentation, delivering runnable migration results; humans still confirm
  generated workflows and test outcomes.'
inspiration_en: The trend is AI taking over the repetitive work of reading, rewriting, and testing legacy
  workflows in enterprise software migration, not just code completion. A startup could enter through
  finance or retail data teams still dependent on scarce legacy-platform engineers, charging per migration
  project or workflow, starting with deterministic conversion from one legacy platform to one target platform.
priority_review: false
project_type: ai_transformation
industries:
- 企业数据集成
- 信息技术服务
industries_en:
- Enterprise Data Integration
- IT Services
jobs:
- 数据平台工程师在替换 Informatica PowerCenter 或 IBM DataStage 时，分析旧集成工作流并生成、测试和记录 SnapLogic 等价流程
jobs_en:
- Data platform engineers replacing Informatica PowerCenter or IBM DataStage analyze legacy integration
  workflows and generate, test, and document SnapLogic equivalents
regions: []
regions_en: []
open_source: false
url: https://aws.amazon.com/blogs/machine-learning/legacy-etl-migration-with-snaplogic-and-amazon-bedrock-agentcore/
canonical_url: https://aws.amazon.com/blogs/machine-learning/legacy-etl-migration-with-snaplogic-and-amazon-bedrock-agentcore
summary: Many enterprises still run thousands of integration workflows on platforms such as Informatica
  PowerCenter and IBM DataStage. These platforms were built for on-premises data centers and scheduled
  batch jobs, not for cloud-native architectures or AI-driven applications. Moving them off is hard. A
  manual migration typically takes 12–18 months, costs millions of dollars, and depends on engineers who
  still know the legacy platform. That skill set is getting harder to find every year. SnapLogic , an
  AWS Advanced Technology Partner, built SnapLogic Intelligent Modernizer (SLIM) to change that. SLIM
  uses AI agents to analyze legacy integrations, generate their SnapLogic equivalents, and test and document
  the result. From early customer feedback, SnapLogic reports that SLIM reduces migration costs by up
  to 80 percent and migration time by about 50 percent. These gains turn projects that used to take six
  months into weeks. In this post, we explain how SnapLogic built SLIM on Amazon Bedrock and Amazon Bedrock
  AgentCore . We cover the five-phase migration workflow and the fundamentals of the agentic pipeline.
  We also explain how a managed agent runtime let SnapLogic go from concept to production without building
  its own agent infrastructure. Throughout, we use migration for moving off the legacy
first_seen: '2026-12-22T03:21:00Z'
last_seen: '2026-12-22T03:21:00Z'
status: queued
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/legacy-etl-migration-with-snaplogic-and-amazon-bedrock-agentcore/
  seen_at: '2026-12-22T03:21:00Z'
  metrics: {}
  kind: news
---

# SnapLogic Intelligent Modernizer

Many enterprises still run thousands of integration workflows on platforms such as Informatica PowerCenter and IBM DataStage. These platforms were built for on-premises data centers and scheduled batch jobs, not for cloud-native architectures or AI-driven applications. Moving them off is hard. A manual migration typically takes 12–18 months, costs millions of dollars, and depends on engineers who still know the legacy platform. That skill set is getting harder to find every year. SnapLogic , an AWS Advanced Technology Partner, built SnapLogic Intelligent Modernizer (SLIM) to change that. SLIM uses AI agents to analyze legacy integrations, generate their SnapLogic equivalents, and test and document the result. From early customer feedback, SnapLogic reports that SLIM reduces migration costs by up to 80 percent and migration time by about 50 percent. These gains turn projects that used to take six months into weeks. In this post, we explain how SnapLogic built SLIM on Amazon Bedrock and Amazon Bedrock AgentCore . We cover the five-phase migration workflow and the fundamentals of the agentic pipeline. We also explain how a managed agent runtime let SnapLogic go from concept to production without building its own agent infrastructure. Throughout, we use migration for moving off the legacy

## 笔记


