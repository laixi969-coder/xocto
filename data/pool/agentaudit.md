---
slug: agentaudit
name: agentaudit
builder: abdelrahmanwesamgad
category: AI + 开发
summary_zh: 开发者在克隆或打开陌生仓库、接入第三方 MCP 服务器之前运行它，由工具只读扫描仓库中的自动运行任务、伪装恶意代码、钩子、代理权限与泄露密钥，输出检查结果供人决定是否使用；扫描覆盖范围与误报情况公开材料未说明。
inspiration: 趋势是代理开始自动执行仓库里的任务与工具调用，信任边界从“读代码”前移到“运行前审查”。切入可放在给团队做第三方仓库与 MCP 接入前的准入检查，按仓库或按次收费；目前只有功能描述与星数，缺少使用与误报证据。
summary_en: Developers run it before cloning or opening an unfamiliar repository or connecting a third-party
  MCP server; the tool performs a read-only scan for auto-run tasks, disguised malware, hooks, agent permissions,
  and exposed keys, and outputs findings for a human to decide whether to use it. Scan coverage and false-positive
  behavior are not stated publicly.
inspiration_en: The trend is that agents now auto-execute tasks and tool calls inside repositories, moving
  the trust boundary from reading code to pre-run review. An entry point is admission checks for third-party
  repositories and MCP connections inside teams, sold per repository or per scan; only a feature description
  and star count exist, with no usage or false-positive evidence.
priority_review: false
project_type: open_source
industries:
- 软件与互联网服务
industries_en:
- Software and internet services
jobs:
- 开发者在克隆或打开陌生仓库、接入第三方 MCP 服务器之前，需要检查其中是否存在自动运行任务、恶意代码、过度权限或泄露密钥，再决定是否使用
jobs_en:
- Before cloning or opening an unfamiliar repository or connecting a third-party MCP server, developers
  need to check for auto-run tasks, malware, excessive permissions, or exposed keys before deciding to
  use it
regions: []
regions_en: []
open_source: true
url: https://github.com/abdelrahmanwesamgad/agentaudit
canonical_url: https://github.com/abdelrahmanwesamgad/agentaudit
summary: 'Check a repo before you open it: hidden auto-run tasks, disguised malware, hooks, risky MCP
  servers, agent permissions, exposed keys. Read-only. Rust, no dependencies.'
first_seen: '2026-12-25T02:35:37Z'
last_seen: '2026-12-26T02:21:08Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://github.com/abdelrahmanwesamgad/agentaudit
  seen_at: '2026-12-26T02:21:08Z'
  metrics:
    stars: 252
    forks: 22
    open_issues: 0
  kind: product
---

# agentaudit

Check a repo before you open it: hidden auto-run tasks, disguised malware, hooks, risky MCP servers, agent permissions, exposed keys. Read-only. Rust, no dependencies.

## 笔记


