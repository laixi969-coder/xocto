---
slug: github-45
name: DevReaper
builder: '415333856'
category: AI + 开发
summary_zh: 使用 AI 编程代理的开发者，在代理反复创建环境、运行实验并留下大量临时文件后，打开 DevReaper 处理这些产物：它先归档小报告和指标，再把大块临时文件移入可还原的隔离仓，清理前检查占用进程并要求人工确认，最终留下可复查成果和可恢复的磁盘空间。
inspiration: 趋势是 AI 编程代理开始产生需要治理的运行副产物，而不只是代码。切入可从使用代理的独立开发者和小团队做起，围绕实验产物归档、可恢复清理和人工确认设计开源工具或托管服务；是否收费及按什么计价尚未披露。
summary_en: Developers using AI coding agents open DevReaper after agents repeatedly create environments,
  run experiments, and leave large temporary files. It archives small reports and metrics, moves large
  temporary files into a restorable quarantine, checks for processes using files before cleanup, and requires
  human confirmation, leaving reviewable outputs and recoverable disk space.
inspiration_en: The trend is that AI coding agents now generate operational byproducts that need governance,
  not just code. A possible entry point is independent developers and small teams using agents, with open-source
  tooling or a hosted service for experiment-output archiving, restorable cleanup, and human confirmation;
  pricing is not disclosed.
priority_review: false
project_type: open_source
industries:
- 软件开发
industries_en:
- Software development
jobs:
- 使用 AI 编程代理的开发者，在代理反复创建环境、运行实验并留下大量临时文件后，需要保留报告和指标、清理磁盘并避免误删正在使用的文件
jobs_en:
- Developers using AI coding agents who, after agents repeatedly create environments and run experiments,
  need to retain reports and metrics, free disk space, and avoid deleting files still in use
regions: []
regions_en: []
open_source: true
url: https://github.com/shy3130/devreaper
canonical_url: https://github.com/shy3130/devreaper
summary: "受够了 AI 跑完任务全是垃圾，吃了硬盘一大截，文件还不敢乱删，撸了个 Rust 开源工具 **DevReaper**。\r\n\r\n和 CleanMyMac、ncdu 这类通用清理工具不同，DevReaper\
  \ 直接嵌进 AI 工作流里：\r\n\r\n- **干活前先查复用**：避免 AI 反复建新环境和重复跑实验。\r\n- **干完先留成果再清垃圾**：把小报告、指标自动归档以便复查，再把大块临时文件移进可还原的隔离仓（到期自动清理，隔离期限可自由设置）。\r\
  \n- **防误删兜底**：清理前实时查活进程和占用文件；AI 发起清理必须人工确认，永久删除只能在本地界面操作。\r\n- **开箱即用**：纯 Rust 单文件，一键接入多款主流 AI Agent\
  \ / Harness，支持 MCP 直连。\r\n- **跨端离线运行**：不接 AI 也能直接用自带的终端界面（TUI）或本地网页版清盘，服务器上也可以运行。\r\n\r\n仓库地址：https://github.com/shy3130/devreaper"
first_seen: '2026-12-24T02:39:22Z'
last_seen: '2026-12-24T02:39:22Z'
status: watching
sources:
- v2ex
sightings:
- source: v2ex
  url: https://github.com/shy3130/devreaper
  seen_at: '2026-12-24T02:39:22Z'
  metrics:
    comments: 0
  kind: product
---

# DevReaper

受够了 AI 跑完任务全是垃圾，吃了硬盘一大截，文件还不敢乱删，撸了个 Rust 开源工具 **DevReaper**。

和 CleanMyMac、ncdu 这类通用清理工具不同，DevReaper 直接嵌进 AI 工作流里：

- **干活前先查复用**：避免 AI 反复建新环境和重复跑实验。
- **干完先留成果再清垃圾**：把小报告、指标自动归档以便复查，再把大块临时文件移进可还原的隔离仓（到期自动清理，隔离期限可自由设置）。
- **防误删兜底**：清理前实时查活进程和占用文件；AI 发起清理必须人工确认，永久删除只能在本地界面操作。
- **开箱即用**：纯 Rust 单文件，一键接入多款主流 AI Agent / Harness，支持 MCP 直连。
- **跨端离线运行**：不接 AI 也能直接用自带的终端界面（TUI）或本地网页版清盘，服务器上也可以运行。

仓库地址：https://github.com/shy3130/devreaper

## 笔记


