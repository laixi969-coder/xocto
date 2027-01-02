---
slug: github-50
name: Github
builder: shibiaono1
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
url: https://github.com/stablyai/orca/blob/main/src/main/text-generation/models/model-discovery-host-cache.ts
canonical_url: https://github.com/stablyai/orca/blob/main/src/main/text-generation/models/model-discovery-host-cache.ts
summary: "最近在用 Go 写一个 AI Agent 桌面应用，期间也看了不少 Orca、Paseo、T3 Code 的源码。\r\n\r\nPaseo 用了 TanStack Query 获取\
  \ Provider 信息、Git 分支列表，Orca 的移动端也用了 TanStack Query 管理 Git 工作区状态，T3 Code 之前也用过，后来换成了 Effect Atom。\r\n\
  \r\n在 Orca 里面还翻到一段[获取模型列表的代码](https://github.com/stablyai/orca/blob/main/src/main/text-generation/models/model-discovery-host-cache.ts)，跟我遇到的问题一样，获取\
  \ Codex 的模型列表需要启动一个 app-server，他们给这部分数据设置了 10 分钟的缓存。\r\n\r\n用户每次打开模型选择器，都需要启动对应的 Codex、OpenCode 进程，等初始化完成后才能获取模型列表，整个过程大概需要\
  \ 3～4 秒。\r\n\r\n另外还需要从 models.dev 获取各个自定义 Provider 的模型信息，以及扫描用户本地安装的 IDE，方便直接使用指定的 IDE 打开项目。\r\n\r\n\
  用户可能一分钟内打开十次模型选择器，但模型列表几个星期都不会变化。每天打开几十次项目，可能几个月才会安装或者卸载一次 IDE。\r\n\r\n这些数据缓存几个小时甚至几天都没什么问题。\r\n\r\n\
  Git 相关的数据就需要频繁更新了。\r\n\r\n比如用户同时开了几个 Codex 会话，让它们在不同的 worktree 里面写代码，左边的项目列表需要显示每个 worktree 当前所在的分支、增加和删除了多少行代码，点进某个会话还需要看到具体修改了哪些文件。\r\
  \n\r\n期间 Codex 随时都有可能修改文件、提交代码、切换分支，用户自己也可能在 IDE 里面做这些操作。\r\n\r\n如果每个组件都单独去获取这些数据，光是 git status 就得重复执行好多次。尤其是同时打开多个窗口的时候，每个窗口都有自己独立的\
  \ WebView。\r\n\r\n之前写前端的时候很喜欢用 TanStack Query，原本也打算直接用的，不过考虑到几个窗口共用一个 Go 进程，还是觉得把这部分逻辑放到 Go 里面比较合适。\r\
  \n\r\n我希望在 Go 里面也能像用 TanStack Query 一样，给个 key，传个获取数据的函数，设置一下缓存时间和轮询间隔，剩下的交给库去处理。\r\n\r\n比如几个地方同时订阅同一个\
  \ worktree 的 Git 状态，共用一份数据和一个轮询任务。关闭其中一个窗口不影响其他窗口，等最后一个订阅取消了再停止轮询。\r\n\r\n在设置页面修改了 Provider 的配置，已经打开的几个聊天窗口也能自动获取最新的模型列表，不用自己维护各个窗口之间的数据同步。\r\
  \n\r\n在 GitHub 上找了一圈，singleflight、otter、dataloader 这些库都能解决一部分需求，没找到一个跟 TanStack Query 比较接近的，就自己写了一个，语法糖相似，零第三方依赖，轻量，性能极快，v0.4.0\
  \ 在 Apple M3 Pro 上，8 个 worker 并发读取同一个已经缓存的 key，每秒能读 2.8 亿次。\r\n\r\n开源仓库：https://github.com/Waterkyuu/soroi\
  \ （感兴趣可以 star 支持一下，有问题可以 issue 我，我会及时反馈）\r\n\r\n取名叫 soroi，来自日语里的「揃い」。\r\n\r\n后来又陆续加了自动批处理、并发限制、失败重试、无限分页、LRU\
  \ 淘汰、Redis 共享缓存、跨实例缓存失效等功能，我想把它做的更全面，更通用，无需再在各个库里统一切换。\r\n\r\n也用 Wails、Fyne、MyGo 等框架写了一些 Demo，包括 Git\
  \ 客户端、Docker 容器管理器、GitHub Actions 监控台、音频编辑器等，感兴趣的可以看看[运行效果](https://github.com/Waterkyuu/soroi#examples)。\r\
  \n\r\nGo 1.22+，核心库零第三方依赖，MIT 协议。"
first_seen: '2027-01-02T02:42:30Z'
last_seen: '2027-01-02T02:42:30Z'
status: pending_filter
sources:
- v2ex
sightings:
- source: v2ex
  url: https://github.com/stablyai/orca/blob/main/src/main/text-generation/models/model-discovery-host-cache.ts
  seen_at: '2027-01-02T02:42:30Z'
  metrics:
    comments: 0
  kind: product
---

# Github

最近在用 Go 写一个 AI Agent 桌面应用，期间也看了不少 Orca、Paseo、T3 Code 的源码。

Paseo 用了 TanStack Query 获取 Provider 信息、Git 分支列表，Orca 的移动端也用了 TanStack Query 管理 Git 工作区状态，T3 Code 之前也用过，后来换成了 Effect Atom。

在 Orca 里面还翻到一段[获取模型列表的代码](https://github.com/stablyai/orca/blob/main/src/main/text-generation/models/model-discovery-host-cache.ts)，跟我遇到的问题一样，获取 Codex 的模型列表需要启动一个 app-server，他们给这部分数据设置了 10 分钟的缓存。

用户每次打开模型选择器，都需要启动对应的 Codex、OpenCode 进程，等初始化完成后才能获取模型列表，整个过程大概需要 3～4 秒。

另外还需要从 models.dev 获取各个自定义 Provider 的模型信息，以及扫描用户本地安装的 IDE，方便直接使用指定的 IDE 打开项目。

用户可能一分钟内打开十次模型选择器，但模型列表几个星期都不会变化。每天打开几十次项目，可能几个月才会安装或者卸载一次 IDE。

这些数据缓存几个小时甚至几天都没什么问题。

Git 相关的数据就需要频繁更新了。

比如用户同时开了几个 Codex 会话，让它们在不同的 worktree 里面写代码，左边的项目列表需要显示每个 worktree 当前所在的分支、增加和删除了多少行代码，点进某个会话还需要看到具体修改了哪些文件。

期间 Codex 随时都有可能修改文件、提交代码、切换分支，用户自己也可能在 IDE 里面做这些操作。

如果每个组件都单独去获取这些数据，光是 git status 就得重复执行好多次。尤其是同时打开多个窗口的时候，每个窗口都有自己独立的 WebView。

之前写前端的时候很喜欢用 TanStack Query，原本也打算直接用的，不过考虑到几个窗口共用一个 Go 进程，还是觉得把这部分逻辑放到 Go 里面比较合适。

我希望在 Go 里面也能像用 TanStack Query 一样，给个 key，传个获取数据的函数，设置一下缓存时间和轮询间隔，剩下的交给库去处理。

比如几个地方同时订阅同一个 worktree 的 Git 状态，共用一份数据和一个轮询任务。关闭其中一个窗口不影响其他窗口，等最后一个订阅取消了再停止轮询。

在设置页面修改了 Provider 的配置，已经打开的几个聊天窗口也能自动获取最新的模型列表，不用自己维护各个窗口之间的数据同步。

在 GitHub 上找了一圈，singleflight、otter、dataloader 这些库都能解决一部分需求，没找到一个跟 TanStack Query 比较接近的，就自己写了一个，语法糖相似，零第三方依赖，轻量，性能极快，v0.4.0 在 Apple M3 Pro 上，8 个 worker 并发读取同一个已经缓存的 key，每秒能读 2.8 亿次。

开源仓库：https://github.com/Waterkyuu/soroi （感兴趣可以 star 支持一下，有问题可以 issue 我，我会及时反馈）

取名叫 soroi，来自日语里的「揃い」。

后来又陆续加了自动批处理、并发限制、失败重试、无限分页、LRU 淘汰、Redis 共享缓存、跨实例缓存失效等功能，我想把它做的更全面，更通用，无需再在各个库里统一切换。

也用 Wails、Fyne、MyGo 等框架写了一些 Demo，包括 Git 客户端、Docker 容器管理器、GitHub Actions 监控台、音频编辑器等，感兴趣的可以看看[运行效果](https://github.com/Waterkyuu/soroi#examples)。

Go 1.22+，核心库零第三方依赖，MIT 协议。

## 笔记


