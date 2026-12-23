---
slug: tools-2
name: agent-leak-scan
builder: leotyndale
category: AI + 开发
summary_zh: 开发团队在把 Cursor 或 Claude Code 的日志用于排查或共享前打开它，由它离线扫描日志中的密钥等敏感信息，最终给出扫描结果供人工处理；具体检测规则与输出形式仍待核验。
inspiration: 趋势是编码代理进入日常开发后，日志与上下文成为新的敏感信息出口。切入可从安全合规环节进入，把日志扫描做成提交或共享前的固定检查，向开发团队按席位或扫描量收费。
summary_en: Development teams open it before using or sharing Cursor or Claude Code logs for troubleshooting;
  it scans the logs offline for secrets and other sensitive information and returns results for manual
  handling, while detection rules and output format remain unverified.
inspiration_en: 'The trend is that as coding agents enter daily development, logs and context become a
  new exit point for sensitive data. A way in is the security compliance step: make log scanning a fixed
  check before committing or sharing, charging teams per seat or per scan.'
priority_review: false
project_type: new_application
industries:
- 软件与互联网
industries_en:
- Software and Internet
jobs:
- 开发团队在把编码代理日志用于排查或共享前，需要扫描日志中是否混入密钥等敏感信息并处理
jobs_en:
- Development teams needing to scan coding-agent logs for leaked secrets and handle them before using
  or sharing those logs for troubleshooting
regions: []
regions_en: []
open_source: false
url: https://tools.imuxuan.com/agent-leak-scan/
canonical_url: https://tools.imuxuan.com/agent-leak-scan
summary: 10s offline scanner for secrets leaked into Cursor/Claude Code logs
first_seen: '2026-12-23T02:21:10Z'
last_seen: '2026-12-23T02:21:10Z'
status: queued
sources:
- hackernews
sightings:
- source: hackernews
  url: https://tools.imuxuan.com/agent-leak-scan/
  seen_at: '2026-12-23T02:21:10Z'
  metrics:
    points: 6
    comments: 0
  kind: product
---

# agent-leak-scan

10s offline scanner for secrets leaked into Cursor/Claude Code logs

## 笔记


