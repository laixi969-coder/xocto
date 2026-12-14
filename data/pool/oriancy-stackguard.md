---
slug: oriancy-stackguard
name: Oriancy StackGuard
builder: Sébastien · Oriancy
category: AI + 开发
summary_zh: DevSecOps 团队在将 MCP 服务器或 Docker 镜像推入生产前，需审计配置中的安全漏洞（权限过宽、未签名镜像、敏感信息暴露）；StackGuard 离线做 AST 静态分析并生成修复补丁，代码不出本机；用户拿到的是漏洞报告与自动修复
  diff，具体检测规则覆盖范围待核验。
inspiration: 趋势：MCP 服务器和 AI Agent 基础设施快速铺开，安全审计工具尚未跟上；切入：做 AI 基础设施专用安全层，离线合规是差异化卖点，优先卖给数据不出域的金融、政企客户，按扫描次数或团队席位收费。
summary_en: Offline AST-based security linter and auto-fixer for MCP server configs and Dockerfiles. Catches
  misconfigurations (over-permissive permissions, unsigned images, exposed secrets) locally without uploading
  code to cloud; outputs a vulnerability report and fix patches. Rule coverage unconfirmed.
inspiration_en: 'MCP and AI-agent infrastructure are scaling faster than security tooling. Entry: build
  a dedicated security layer for AI infra, differentiate on offline/compliance for regulated verticals
  (finance, government), charge per scan or per team seat.'
priority_review: false
project_type: new_application
industries:
- 软件开发
- 安全合规
industries_en:
- software development
- security & compliance
jobs:
- DevSecOps 工程师
- 安全审计人员
jobs_en:
- DevSecOps engineer
- security auditor
regions: []
regions_en: []
open_source: false
url: https://www.producthunt.com/products/oriancy-stackguard
canonical_url: https://producthunt.com/products/oriancy-stackguard
summary: Offline AST security linter + Auto-Fix for MCP & Docker
first_seen: '2026-12-14T10:00:27Z'
last_seen: '2026-12-14T10:00:27Z'
status: watching
sources:
- producthunt
sightings:
- source: producthunt
  url: https://www.producthunt.com/products/oriancy-stackguard
  seen_at: '2026-12-14T10:00:27Z'
  metrics: {}
  kind: product
---

# Oriancy StackGuard

Offline AST security linter + Auto-Fix for MCP & Docker

## 笔记


