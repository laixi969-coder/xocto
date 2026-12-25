---
slug: how-hpe-zerto-built-an-agentic-troubleshooting-system-with-a
name: HPE Zerto 智能体故障排查系统
builder: ''
category: AI + 开发
summary_zh: 灾难恢复运维人员在故障或演练时打开它，系统读取客户本地环境中的实时灾备数据，由多个智能体分工排查并给出故障定位线索；最终交付是排查结论，具体输出形式与人工确认环节仍待核验。
inspiration: 趋势是灾备与运维排障开始把智能体放进客户本地数据环境，而不是只做云端问答。切入可从金融、医疗等对数据不出域有硬要求的灾备运维环节进入，按排障结果或演练报告收费；但该案例是厂商自建系统，尚无独立售卖信号。
summary_en: Disaster recovery operators open it during incidents or drills; the system reads live DR data
  inside the customer's on-premises environment and multiple agents split the diagnosis to surface root-cause
  leads. The final deliverable is a diagnosis, while output format and human sign-off remain unverified.
inspiration_en: The trend is moving agentic troubleshooting into the customer's own data environment rather
  than cloud-only Q&A. A wedge is DR operations in finance or healthcare where data cannot leave the premises,
  sold per diagnosis or drill report; this case is a vendor-built system with no independent sales signal
  yet.
priority_review: false
project_type: ai_transformation
industries:
- 信息技术服务
- 企业软件
industries_en:
- IT services
- enterprise software
jobs:
- 灾难恢复运维工程师在故障或演练期间，面对实时灾备数据与日志，需要定位根因并决定恢复动作
jobs_en:
- Disaster recovery operations engineers diagnosing root causes and deciding recovery actions from live
  DR data and logs during incidents or drills
regions: []
regions_en: []
open_source: false
url: https://aws.amazon.com/blogs/machine-learning/how-hpe-zerto-built-an-agentic-troubleshooting-system-with-amazon-bedrock/
canonical_url: https://aws.amazon.com/blogs/machine-learning/how-hpe-zerto-built-an-agentic-troubleshooting-system-with-amazon-bedrock
summary: HPE Zerto built an agentic troubleshooting system powered by Amazon Bedrock that runs on-premises
  inside the customer environment. This post describes the multi-agent architecture, the on-premises deployment
  model built with Strands Agents, and the engineering challenges of grounding agents in live disaster
  recovery data.
first_seen: '2026-09-08T16:15:23Z'
last_seen: '2026-09-10T05:13:54Z'
status: watching
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/how-hpe-zerto-built-an-agentic-troubleshooting-system-with-amazon-bedrock/
  seen_at: '2026-09-10T05:13:54Z'
  metrics: {}
  kind: news
---

# HPE Zerto 智能体故障排查系统

HPE Zerto built an agentic troubleshooting system powered by Amazon Bedrock that runs on-premises inside the customer environment. This post describes the multi-agent architecture, the on-premises deployment model built with Strands Agents, and the engineering challenges of grounding agents in live disaster recovery data.

## 笔记


