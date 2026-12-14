---
slug: order-flow-mcp
name: order-flow-mcp
builder: zadescoxp
category: AI + 开发
summary_zh: 量化交易者或金融分析师在搭 AI 盘口分析流水线时，需把交易所实时订单流喂给 LLM 做买卖力量判断；此开源 MCP 服务器拉取实时订单流并以标准工具接口输出给 AI Agent，省去手写数据连接器；拿到的是结构化订单流数据流，支持哪些交易所与字段仍需核验。
inspiration: 趋势：MCP 正成为 AI Agent 取数据的事实标准，金融逐笔数据是第一批高价值场景；切入：从订单流这一高频数据源做垂直金融连接器，未来可叠加信号订阅或按调用计费，向中小私募和独立研究员收费。
summary_en: Open-source MCP server that streams live exchange order-flow data into AI agents, saving quant
  traders and analysts from hand-building custom connectors between exchange feeds and LLM pipelines.
  Outputs structured order-flow streams; supported venues and fields unconfirmed.
inspiration_en: 'MCP is becoming the default data-access layer for AI agents; tick-level financial data
  is an early high-value use case. Entry: build vertical financial data connectors on MCP, later monetize
  via signal subscriptions or per-call pricing for small funds and independent researchers.'
priority_review: false
project_type: open_source
industries:
- 金融交易
industries_en:
- financial trading
jobs:
- 量化开发者
- 金融数据工程师
jobs_en:
- quant developer
- financial data engineer
regions: []
regions_en: []
open_source: true
url: https://mcp.order-flow.zadescoxp.com
canonical_url: https://mcp.order-flow.zadescoxp.com
summary: Open source live mcp server for order flow data
first_seen: '2026-11-30T03:27:21Z'
last_seen: '2026-12-14T10:01:34Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://mcp.order-flow.zadescoxp.com
  seen_at: '2026-12-14T10:01:34Z'
  metrics:
    stars: 110
    forks: 33
    open_issues: 2
  kind: product
---

# order-flow-mcp

Open source live mcp server for order flow data

## 笔记


