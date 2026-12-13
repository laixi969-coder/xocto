---
slug: php2shell-checker
name: php2shell-checker
builder: openai
category: AI + 开发
summary_zh: 面向 PHP 开发者与安全工程师的开源扫描工具，用于检测代码中可能导致 shell 注入的 unsafe 模式（如未过滤用户输入传入 exec/system 等函数），输出标注了具体文件与行号的风险清单。具体检测原理、是否引入
  AI 以及误报控制策略未在公开材料中说明，仍待核验。
inspiration: 趋势：Web 安全审计正从通用 SAST 平台走向语言级、漏洞级专项扫描器，更易嵌入 CI 管道按次调用。切入：PHP 在中小企业与遗留系统中仍占大份额，可围绕 PHP 安全做按次扫描或
  SaaS 审计服务，与 CI/CD 绑定、按发现结果计费，而非卖席位。
summary_en: Open-source scanner for PHP developers and security engineers that flags shell-injection risk
  patterns (e.g., unfiltered input passed to exec/system), returning a list of flagged files and line
  numbers. Detection methodology, AI involvement, and false-positive controls are not yet documented in
  public materials.
inspiration_en: 'Trend: security auditing is shifting from general-purpose SAST to language-specific,
  vuln-targeted scanners that slot into CI pipelines. Entry: PHP still powers a large share of SME and
  legacy stacks; a per-scan or SaaS audit service bound to CI/CD and priced by result fills a clear gap.'
priority_review: true
project_type: open_source
industries:
- 软件开发
- Web 安全
industries_en:
- software development
- web security
jobs:
- PHP 开发者
- 安全工程师
- DevOps 工程师
jobs_en:
- PHP developers
- security engineers
- DevOps engineers
regions:
- 全球
regions_en:
- global
open_source: true
url: https://github.com/openai/php2shell-checker
canonical_url: https://github.com/openai/php2shell-checker
summary: ''
first_seen: '2026-10-22T00:42:25Z'
last_seen: '2026-11-10T04:07:38Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://github.com/openai/php2shell-checker
  seen_at: '2026-11-10T04:07:38Z'
  metrics:
    stars: 1468
    forks: 147
    open_issues: 2
  kind: product
---

# php2shell-checker

_（源没给简介）_

## 笔记


