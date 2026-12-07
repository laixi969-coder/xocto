---
slug: easyshell
name: Easyshell
builder: woaipaojiao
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
url: https://easyshell.ai/images/features/ai-chat.png
canonical_url: https://easyshell.ai/images/features/ai-chat.png
summary: "之前在 V2EX 发过一次 EasyShell v1.x，那时候主要做了主机管理、批量脚本、AI 巡检和 Web SSH。最近把 2.0 的底座做出来了，已经发到 2.0.5，来更新一下这个项目。它用\
  \ MIT 协议开源，部署在自己的机器上，主要给手上有多台 Linux 服务器的人用。[之前的帖子](https://www.v2ex.com/t/1196405)\r\n\r\n我管着几台 Linux\
  \ VM。拿一次发布来说，我希望先在 A 机跑检查，把结果拿来判断 B 机能不能发版。检查不通过就停下来，把输出留给我看。通过了，我也想先确认目标是不是 B 机、准备跑哪份发布脚本。做完以后，两台机器分别跑了什么、返回了什么，我希望在同一个地方查到。\r\
  \n\r\n这些步骤我会写。EasyShell 是我想给 AI 的一套工作台，让它能用上已有的主机清单、脚本和流程。我在对话里交代目标，看依据，需要的时候确认执行或自己接手。\r\n\r\n![EasyShell\
  \ AI 对话：工具调用、任务清单、项目笔记与待确认操作](https://easyshell.ai/images/features/ai-chat.png)\r\n\r\n上图是演示环境。从对话里可以展开工具调用、看子任务进度，也能看到一张待确认的执行卡片。日常排查可以从\
  \ **Plan 只读模式**开始。需要操作主机时再切到 Build，执行按配置的风险策略处理，需要确认的任务可以先看脚本再决定。跑过的任务、Shell 输出和审批记录之后也能回查。\r\n\r\n\
  ## EasyShell for AI, AI for human\r\n\r\n**EasyShell for AI** 是给 AI 一本能干活的运维记事本。主机清单和指标告诉它现场是什么样，知识库里是这组机器平时的管理约定，脚本库里存着已经审过的\
  \ Shell，工作流则把每一步在哪台机器上跑、结果给哪一步用写清楚。\r\n\r\n**AI for human** 是让人从对话发起运维。查过什么、用了哪些工具、哪些操作在等确认，都能回看。验证过的做法可以整理成\
  \ SOP，下一次 AI 有东西可参考，接班的人也能直接看懂。\r\n\r\n### Game View：把机群画成一张图\r\n\r\n机器多了，我会先用 **Game View** 看一眼。它把集群画成几个区域，每台主机有自己的位置，可以直接看到哪台离线、哪台负载高，再点进去看详情。\r\
  \n\r\n![EasyShell Game View 按集群展示主机、资源负载和离线状态](https://easyshell.ai/images/features/dashboard-game-view.png)\r\
  \n\r\n### 把验证过的做法留成 SOP\r\n\r\n拿开头那次跨 VM 发布来说，一份 SOP 得让接手的人知道发布前要查什么、每一步跑哪份脚本、出了异常该停在哪。EasyShell 里，这三部分可以分别留在工作流、知识库和脚本库。\r\
  \n\r\n**工作流**负责把步骤串起来。A 机的检查结果交给条件节点，通过就进入人工确认步骤，再由 B 机运行发布脚本。没通过就走通知分支。工作流发布后有版本，每次运行可以按节点回看输出和结果。\r\
  \n\r\n![EasyShell 工作流画布：发布审批与健康检查分支](https://easyshell.ai/images/features/workflows.png)\r\n\r\n上图展示的是演示环境里的发布工作流。\r\
  \n\r\n**知识库**记录为什么这么做，比如发布前要查哪些指标、什么情况要暂停、交班时要留下哪些信息。已有的 Markdown 手册可以导入，需要时用对话输入框的 `+` 菜单为这条消息选中相关手册，让\
  \ AI 参考团队的约定。\r\n\r\n![EasyShell 中文知识库界面，展示共享故障排查手册、备份验证清单和值班交接条目](https://easyshell.ai/images/features/knowledge-library-zh.png)\r\
  \n\r\n**脚本库**保存审过的 Shell，比如 A 机的检查脚本和 B 机的发布脚本。下次遇到同样的任务，AI 可以参考已有脚本，人也能打开核对具体命令。\r\n\r\n![EasyShell\
  \ 脚本库展示可复用的运维脚本及其版本](https://easyshell.ai/images/features/script-library.png)\r\n\r\n### 主机管理：按集群查状态和指标\r\
  \n\r\n需要具体查某台机器时，再到主机列表按集群或标签筛选，查看在线状态和 CPU、内存、磁盘趋势。\r\n\r\n![EasyShell 主机列表展示筛选、在线状态和资源趋势](https://easyshell.ai/images/features/host-management-new.png)\r\
  \n\r\n### 主机安全：先看证据，再看结论\r\n\r\n我想定期看看接入的服务器有没有值得关注的配置风险。发现问题以后，我希望直接看到用什么核验、观察到了什么，以及 AI 为什么这么判断。风险详情把观测证据、AI\
  \ 评估和处置历史放在一起，之后复核还能找到当时的依据。\r\n\r\n![EasyShell 风险详情：观测证据、核验结论与处置历史](https://easyshell.ai/images/features/security-finding-evidence.png)\r\
  \n\r\n### 多主机终端和文件管理：需要的时候，自己接手\r\n\r\n要对照两台机器的现场，我可以把终端并排开着。要确认路径或者传文件，每台主机也有独立的文件面板，支持批量选取和跨主机传输。\r\
  \n\r\n![EasyShell 多主机终端](https://easyshell.ai/images/features/terminal-workspace.png)\r\n\r\n![EasyShell\
  \ 多主机文件管理](https://easyshell.ai/images/features/file-workspace.png)\r\n\r\n## 怎么试\r\n\r\n在支持的 Linux\
  \ 机器上可以按文档用 Docker 部署。想试 AI 的话，接两台测试主机、配好模型，在 Plan 模式先问一句「对比 A 和 B 最近的 CPU、内存和磁盘读数。如果要加一个服务，你建议先看哪台？给出依据。」可以用主机列表对照它的回答。\r\
  \n\r\n[GitHub](https://github.com/easyshell-ai/easyshell) · [官网](https://easyshell.ai/zh) · [中文快速开始](https://docs.easyshell.ai/zh-cn/getting-started/quick-start/)\
  \ · [v2.0.5 更新内容](https://github.com/easyshell-ai/easyshell/releases/tag/v2.0.5)\r\n\r\n如果你也管着几台 Linux\
  \ VM，哪件需要在机器之间来回切的活儿，你最想交给 AI？你会在哪一步要求它停下来给你看？"
first_seen: '2026-12-07T03:31:01Z'
last_seen: '2026-12-07T03:31:01Z'
status: pending_filter
sources:
- v2ex
sightings:
- source: v2ex
  url: https://easyshell.ai/images/features/ai-chat.png
  seen_at: '2026-12-07T03:31:01Z'
  metrics:
    comments: 0
  kind: product
---

# Easyshell

之前在 V2EX 发过一次 EasyShell v1.x，那时候主要做了主机管理、批量脚本、AI 巡检和 Web SSH。最近把 2.0 的底座做出来了，已经发到 2.0.5，来更新一下这个项目。它用 MIT 协议开源，部署在自己的机器上，主要给手上有多台 Linux 服务器的人用。[之前的帖子](https://www.v2ex.com/t/1196405)

我管着几台 Linux VM。拿一次发布来说，我希望先在 A 机跑检查，把结果拿来判断 B 机能不能发版。检查不通过就停下来，把输出留给我看。通过了，我也想先确认目标是不是 B 机、准备跑哪份发布脚本。做完以后，两台机器分别跑了什么、返回了什么，我希望在同一个地方查到。

这些步骤我会写。EasyShell 是我想给 AI 的一套工作台，让它能用上已有的主机清单、脚本和流程。我在对话里交代目标，看依据，需要的时候确认执行或自己接手。

![EasyShell AI 对话：工具调用、任务清单、项目笔记与待确认操作](https://easyshell.ai/images/features/ai-chat.png)

上图是演示环境。从对话里可以展开工具调用、看子任务进度，也能看到一张待确认的执行卡片。日常排查可以从 **Plan 只读模式**开始。需要操作主机时再切到 Build，执行按配置的风险策略处理，需要确认的任务可以先看脚本再决定。跑过的任务、Shell 输出和审批记录之后也能回查。

## EasyShell for AI, AI for human

**EasyShell for AI** 是给 AI 一本能干活的运维记事本。主机清单和指标告诉它现场是什么样，知识库里是这组机器平时的管理约定，脚本库里存着已经审过的 Shell，工作流则把每一步在哪台机器上跑、结果给哪一步用写清楚。

**AI for human** 是让人从对话发起运维。查过什么、用了哪些工具、哪些操作在等确认，都能回看。验证过的做法可以整理成 SOP，下一次 AI 有东西可参考，接班的人也能直接看懂。

### Game View：把机群画成一张图

机器多了，我会先用 **Game View** 看一眼。它把集群画成几个区域，每台主机有自己的位置，可以直接看到哪台离线、哪台负载高，再点进去看详情。

![EasyShell Game View 按集群展示主机、资源负载和离线状态](https://easyshell.ai/images/features/dashboard-game-view.png)

### 把验证过的做法留成 SOP

拿开头那次跨 VM 发布来说，一份 SOP 得让接手的人知道发布前要查什么、每一步跑哪份脚本、出了异常该停在哪。EasyShell 里，这三部分可以分别留在工作流、知识库和脚本库。

**工作流**负责把步骤串起来。A 机的检查结果交给条件节点，通过就进入人工确认步骤，再由 B 机运行发布脚本。没通过就走通知分支。工作流发布后有版本，每次运行可以按节点回看输出和结果。

![EasyShell 工作流画布：发布审批与健康检查分支](https://easyshell.ai/images/features/workflows.png)

上图展示的是演示环境里的发布工作流。

**知识库**记录为什么这么做，比如发布前要查哪些指标、什么情况要暂停、交班时要留下哪些信息。已有的 Markdown 手册可以导入，需要时用对话输入框的 `+` 菜单为这条消息选中相关手册，让 AI 参考团队的约定。

![EasyShell 中文知识库界面，展示共享故障排查手册、备份验证清单和值班交接条目](https://easyshell.ai/images/features/knowledge-library-zh.png)

**脚本库**保存审过的 Shell，比如 A 机的检查脚本和 B 机的发布脚本。下次遇到同样的任务，AI 可以参考已有脚本，人也能打开核对具体命令。

![EasyShell 脚本库展示可复用的运维脚本及其版本](https://easyshell.ai/images/features/script-library.png)

### 主机管理：按集群查状态和指标

需要具体查某台机器时，再到主机列表按集群或标签筛选，查看在线状态和 CPU、内存、磁盘趋势。

![EasyShell 主机列表展示筛选、在线状态和资源趋势](https://easyshell.ai/images/features/host-management-new.png)

### 主机安全：先看证据，再看结论

我想定期看看接入的服务器有没有值得关注的配置风险。发现问题以后，我希望直接看到用什么核验、观察到了什么，以及 AI 为什么这么判断。风险详情把观测证据、AI 评估和处置历史放在一起，之后复核还能找到当时的依据。

![EasyShell 风险详情：观测证据、核验结论与处置历史](https://easyshell.ai/images/features/security-finding-evidence.png)

### 多主机终端和文件管理：需要的时候，自己接手

要对照两台机器的现场，我可以把终端并排开着。要确认路径或者传文件，每台主机也有独立的文件面板，支持批量选取和跨主机传输。

![EasyShell 多主机终端](https://easyshell.ai/images/features/terminal-workspace.png)

![EasyShell 多主机文件管理](https://easyshell.ai/images/features/file-workspace.png)

## 怎么试

在支持的 Linux 机器上可以按文档用 Docker 部署。想试 AI 的话，接两台测试主机、配好模型，在 Plan 模式先问一句「对比 A 和 B 最近的 CPU、内存和磁盘读数。如果要加一个服务，你建议先看哪台？给出依据。」可以用主机列表对照它的回答。

[GitHub](https://github.com/easyshell-ai/easyshell) · [官网](https://easyshell.ai/zh) · [中文快速开始](https://docs.easyshell.ai/zh-cn/getting-started/quick-start/) · [v2.0.5 更新内容](https://github.com/easyshell-ai/easyshell/releases/tag/v2.0.5)

如果你也管着几台 Linux VM，哪件需要在机器之间来回切的活儿，你最想交给 AI？你会在哪一步要求它停下来给你看？

## 笔记


