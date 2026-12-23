---
slug: edge-search
name: edge-search
builder: renruyi
category: 基础层
summary_zh: 开发者在 Cloudflare Workers、Node.js 或浏览器中需要搜索大量文档时，edge-search 接收文档并建立全文与混合索引，在 R2、D1 或 CDN 上执行查询，返回检索结果；托管服务入口已列出，但具体部署流程、计费与交付边界仍待核验。
inspiration: 趋势是检索能力向边缘运行时下沉，减少常驻搜索集群。切入可从已有大量静态文档的独立站、文档站或小型 SaaS 入手，按索引规模或查询量提供托管检索；但需先确认其索引构建、更新与结果质量能否稳定交付。
summary_en: When developers need to search large document sets in Cloudflare Workers, Node.js, or browsers,
  edge-search ingests documents, builds full-text and hybrid indexes, and runs queries on R2, D1, or CDN
  to return results. A managed service is listed, but deployment flow, pricing, and delivery boundaries
  remain unverified.
inspiration_en: The trend is search moving down into edge runtimes and away from always-on search clusters.
  A possible entry is independent sites, documentation sites, or small SaaS products with large static
  document sets, selling managed search by index size or query volume; first confirm that indexing, updates,
  and result quality can be delivered reliably.
priority_review: false
project_type: open_source
industries: []
industries_en: []
jobs:
- 开发者在无服务器边缘环境中为站点或应用搭建全文与混合检索时，处理文档索引和查询请求，交付可用的搜索接口
jobs_en:
- Developers building full-text and hybrid search for sites or apps in serverless edge environments process
  document indexes and queries to deliver a working search interface
regions: []
regions_en: []
open_source: true
url: https://edgesearch.dev
canonical_url: https://edgesearch.dev
summary: 'Full-text & hybrid search for Cloudflare Workers, Node.js, and Browsers (1k–100M+ docs on R2/D1/CDN,
  zero idle servers). Managed ES/Algolia Cloud: https://edgesearch.dev'
first_seen: '2026-12-23T02:21:15Z'
last_seen: '2026-12-23T02:21:15Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://edgesearch.dev
  seen_at: '2026-12-23T02:21:15Z'
  metrics:
    stars: 205
    forks: 9
    open_issues: 2
  kind: product
---

# edge-search

Full-text & hybrid search for Cloudflare Workers, Node.js, and Browsers (1k–100M+ docs on R2/D1/CDN, zero idle servers). Managed ES/Algolia Cloud: https://edgesearch.dev

## 笔记


