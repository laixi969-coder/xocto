---
slug: mekiki
name: mekiki
builder: sahenjp
category: AI + 开发
summary_zh: AI 工程师在 agent 工作流中引入 OSS 依赖前，需确认包名未被仿冒（slopsquatting）。mekiki 以 MCP 服务器和 CLI 形式，接收待验证的包名，检索注册表并比对源码哈希与发布记录，输出核验报告供用户决定是否拉取。
inspiration: 趋势：agent 生态爆发后，依赖供应链安全从边缘问题变成阻塞项，类似 npm audit 但面向 MCP 技能层。切入：面向中小团队和独立开发者，把 OSS 依赖审计嵌入 CI/CD
  管道，按审计次数或团队席位收费，而非卖工具本身。
summary_en: Before pulling an OSS dependency into an agent workflow, engineers run mekiki (MCP server
  / CLI) to verify the package name against registry records, source hashes, and release history, producing
  a human-readable audit report that confirms or flags slopsquatting.
inspiration_en: 'Trend: as agent stacks multiply, dependency supply-chain security shifts from edge concern
  to blocking step. Entry: embed OSS dependency auditing into CI/CD pipelines for small teams and solo
  devs, billing per audit run or team seat rather than selling the tool.'
priority_review: false
project_type: open_source
industries:
- 软件开发
industries_en:
- software development
jobs:
- AI 工程师
- 全栈开发者
jobs_en:
- AI engineer
- full-stack developer
regions:
- 全球
regions_en:
- global
open_source: true
url: https://github.com/sahenjp/mekiki
canonical_url: https://github.com/sahenjp/mekiki
summary: Read-only OSS discovery, comparison, inspection, and anti-slopsquatting verification MCP server,
  CLI, and Agent Skill
first_seen: '2026-12-09T06:46:25Z'
last_seen: '2026-12-24T02:39:28Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://github.com/sahenjp/mekiki
  seen_at: '2026-12-24T02:39:28Z'
  metrics:
    stars: 185
    forks: 6
    open_issues: 0
  kind: product
---

# mekiki

Read-only OSS discovery, comparison, inspection, and anti-slopsquatting verification MCP server, CLI, and Agent Skill

## 笔记


