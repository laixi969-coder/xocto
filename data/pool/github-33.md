---
slug: github-33
name: Github
builder: DavidYuan
category: ''
summary_zh: ''
inspiration: ''
summary_en: ''
inspiration_en: ''
priority_review: false
project_type: new_application
industries: []
industries_en: []
jobs: []
jobs_en: []
regions: []
regions_en: []
open_source: false
url: https://github.com/DavidYuanX/codex-remote
canonical_url: https://github.com/DavidYuanX/codex-remote
summary: "我用 Codex 的方式，越来越像是给它派一个长任务，然后等它自己执行。\r\n\r\n\r\n比如让它改一个跨多个模块的功能，跑测试、修错误、查日志，或者连续处理一批文件。任务启动之后，真正麻烦的往往不是写第一条指令，而是过程中不断出现新的情况：\r\
  \n\r\n\r\n- 命令需要审批\r\n\r\n- 输出需要查看\r\n\r\n- 上下文需要补充\r\n\r\n- 某个任务执行失败，需要继续追问\r\n\r\n- 想打开终端确认一下现场\r\n\
  \r\n- 刚离开电脑，任务就停下来等确认\r\n\r\n\r\n最开始我用 SSH、远程桌面或者 Tailscale 解决这些事，但体验都不太对。\r\n\r\n\r\n远程桌面太重，手机上操作整个桌面很别扭；SSH\
  \ 能看到终端，却看不到 Codex 会话的完整上下文、工具调用和审批界面；而且如果只想在手机上确认一个命令，专门连回电脑的成本太高。\r\n\r\n\r\n于是我开始做 Codex Remote。\r\
  \n\r\n\r\n它不是一个 AI 聊天客户端，也不是云端的 Agent 编排平台，而是一个自托管的 Codex 远程控制层：让工作机上的 Codex 会话可以被手机或浏览器安全地查看和继续。\r\n\
  \r\n\r\n架构上分成 Relay 和 Connector：\r\n\r\n\r\n- Relay 负责认证、权限控制、消息路由和事件持久化\r\n\r\n- Connector 运行在工作机上，主动出站连接\
  \ Relay\r\n\r\n- Connector 通过 stdio JSON-RPC 管理官方的 codex app-server\r\n\r\n- 工作机不需要开放公网入站端口\r\n\r\n\r\
  \n这个设计解决了我最在意的几个问题。\r\n\r\n\r\n第一，离开电脑以后，Codex 不会再变成一个黑盒。手机上可以看到实时输出、工具调用和最终回复，也可以继续对话、中断任务或处理审批。\r\n\
  \r\n\r\n第二，不需要为了远程控制去开放电脑端口。Connector 主动连接 Relay，工作机不监听公网入口，适合自托管和受限网络环境。\r\n\r\n\r\n第三，不只是“远程看终端”。它把\
  \ Codex 的会话、设备、权限、审批和终端放在同一套界面里，并且支持多用户、设备共享和会话共享。\r\n\r\n\r\n第四，任务可以在不同设备之间交接。把一个已有会话整理成交接包，在另一台 Connector\
  \ 上继续，不需要重新解释一遍上下文。\r\n\r\n\r\n目前 Codex Remote 支持：\r\n\r\n\r\n- 手机和浏览器查看 Codex 会话实时输出\r\n\r\n- 新建、重命名、继续和中断会话\r\
  \n\r\n- 工具调用、文件变更和命令审批\r\n\r\n- 远程终端\r\n\r\n- 多用户、设备权限和会话共享\r\n\r\n- 跨机会话交接\r\n\r\n- 模型、推理强度和审批策略切换\r\
  \n\r\n- PWA 安装\r\n\r\n- SQLite 事件持久化和断线续传\r\n\r\n- 受控插件机制\r\n\r\n\r\n项目采用 Apache-2.0 开源，不是 OpenAI 官方产品。\r\
  \n\r\n\r\n这次公开的是框架源码，不包含生产部署配置、真实域名、内部业务插件和运行数据。需要的人可以基于自己的网络和安全策略自行部署。\r\n\r\n\r\nGitHub：\r\n\r\nhttps://github.com/DavidYuanX/codex-remote\r\
  \n\r\n\r\n如果你也有常开的工作机、经常让 Codex 跑长任务，或者想在自己的团队里共享设备和会话，欢迎试用并提 Issue。目前尤其想听大家对权限边界、Connector 隔离和自托管部署体验的意见。"
first_seen: '2026-12-01T10:55:07Z'
last_seen: '2026-12-01T10:55:07Z'
status: pending_filter
sources:
- v2ex
sightings:
- source: v2ex
  url: https://github.com/DavidYuanX/codex-remote
  seen_at: '2026-12-01T10:55:07Z'
  metrics:
    comments: 3
  kind: product
---

# Github

我用 Codex 的方式，越来越像是给它派一个长任务，然后等它自己执行。


比如让它改一个跨多个模块的功能，跑测试、修错误、查日志，或者连续处理一批文件。任务启动之后，真正麻烦的往往不是写第一条指令，而是过程中不断出现新的情况：


- 命令需要审批

- 输出需要查看

- 上下文需要补充

- 某个任务执行失败，需要继续追问

- 想打开终端确认一下现场

- 刚离开电脑，任务就停下来等确认


最开始我用 SSH、远程桌面或者 Tailscale 解决这些事，但体验都不太对。


远程桌面太重，手机上操作整个桌面很别扭；SSH 能看到终端，却看不到 Codex 会话的完整上下文、工具调用和审批界面；而且如果只想在手机上确认一个命令，专门连回电脑的成本太高。


于是我开始做 Codex Remote。


它不是一个 AI 聊天客户端，也不是云端的 Agent 编排平台，而是一个自托管的 Codex 远程控制层：让工作机上的 Codex 会话可以被手机或浏览器安全地查看和继续。


架构上分成 Relay 和 Connector：


- Relay 负责认证、权限控制、消息路由和事件持久化

- Connector 运行在工作机上，主动出站连接 Relay

- Connector 通过 stdio JSON-RPC 管理官方的 codex app-server

- 工作机不需要开放公网入站端口


这个设计解决了我最在意的几个问题。


第一，离开电脑以后，Codex 不会再变成一个黑盒。手机上可以看到实时输出、工具调用和最终回复，也可以继续对话、中断任务或处理审批。


第二，不需要为了远程控制去开放电脑端口。Connector 主动连接 Relay，工作机不监听公网入口，适合自托管和受限网络环境。


第三，不只是“远程看终端”。它把 Codex 的会话、设备、权限、审批和终端放在同一套界面里，并且支持多用户、设备共享和会话共享。


第四，任务可以在不同设备之间交接。把一个已有会话整理成交接包，在另一台 Connector 上继续，不需要重新解释一遍上下文。


目前 Codex Remote 支持：


- 手机和浏览器查看 Codex 会话实时输出

- 新建、重命名、继续和中断会话

- 工具调用、文件变更和命令审批

- 远程终端

- 多用户、设备权限和会话共享

- 跨机会话交接

- 模型、推理强度和审批策略切换

- PWA 安装

- SQLite 事件持久化和断线续传

- 受控插件机制


项目采用 Apache-2.0 开源，不是 OpenAI 官方产品。


这次公开的是框架源码，不包含生产部署配置、真实域名、内部业务插件和运行数据。需要的人可以基于自己的网络和安全策略自行部署。


GitHub：

https://github.com/DavidYuanX/codex-remote


如果你也有常开的工作机、经常让 Codex 跑长任务，或者想在自己的团队里共享设备和会话，欢迎试用并提 Issue。目前尤其想听大家对权限边界、Connector 隔离和自托管部署体验的意见。

## 笔记


