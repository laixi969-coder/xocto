---
slug: paxproxy
name: Paxproxy
builder: m175075367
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
url: https://paxproxy.org/assets/demo/overview.webp?v=20261207
canonical_url: https://paxproxy.org/assets/demo/overview.webp?v=20261207
summary: "用 **Pure AppKit (Swift 6) + Go (sing-box 1.14.8)** 写了个开源 Mac 代理客户端（Pax Connect，GPL-3.0）。\r\n\
  \r\n刚发 `v1.0` 时其实挺劝退的：三进程加起来吃 **~960 MB 内存**（峰值破 1.1 GB），DMG 66 MB，日志一多就超时，切后台 CPU 还会莫名飙高。\r\n\r\n这\
  \ 3 天用 **Gemini 4 Neon** 一路改到了 `v1.6.2`，没写什么长篇 Prompt 模板，每次基本就是一句话丢过去。先把 `v1.0 → v1.6.2` 的**真实物理数据、产品体验和工程效率**三张表摊开，再贴\
  \ 3 个我这 3 天真实发过的原话例子。\r\n\r\n---\r\n\r\n### 1. 真实物理数据对比（Apple M1 `darwin/arm64` 实机测量）\r\n\r\n| 物理指标\
  \ | `v1.0` | `v1.6.2` | 变化 |\r\n| :--- | ---: | ---: | :--- |\r\n| **三进程总物理内存**（App + Daemon + Core）\
  \ | **~960 MB**（峰值 >1.1 GB） | **~223–238 MB** | **-75%（省 720+ MB）** |\r\n| ↳ 后台 `pax-connectd` | 683\
  \ MB（峰值 845 MB） | **115 MB** | **-83.2%** |\r\n| ↳ 前端 `PaxConnect` App | 195 MB（峰值 250 MB） | **63–97\
  \ MB**（`leaks` 0 泄漏） | **-50%–68%** |\r\n| **后台静默 CPU** | 偶发飙高 26%–128% | **App 0.0% / 后台 0.1%** | 彻底无感挂机\
  \ |\r\n| **网络代理开关 / 释放** | 353–900 ms（`networksetup` 子进程） | **0.22–0.26 ms**（`SCPreferences` 原生，0 分配）\
  \ | **1,607×** |\r\n| **新连接上屏延迟（实时流）** | 450 ms – 5.4 s | **p50 0.035 ms / p95 0.107 ms**（`mmap` Ring）\
  \ | **>10,000×** |\r\n| **Release `.app` / 分发 `.dmg`** | 167 MB / 66 MB | **~75–83 MB / 21.9 MB** |\
  \ **App -50%+ / DMG -66.8%** |\r\n\r\n![Pax Connect 22MB Pure AppKit 原生主界面](https://paxproxy.org/assets/demo/overview.webp?v=20261207)\r\
  \n\r\n---\r\n\r\n### 2. 产品体验前后对比\r\n\r\n| 日常场景 | `v1.0` 体感 | `v1.6.2` 体感 |\r\n| :--- | :--- | :--- |\r\
  \n| **冷启动打开** | 先看空白/骨架屏，等数据慢慢刷出 | **亚秒级秒开**，界面与当日数据同帧呈现 |\r\n| **切「本周 / 本月」流量** | 点「本月」卡半秒（655 ms），切\
  \ Tab 易闪白 | **1 ms 级响应、零闪白**，指尖跟手 |\r\n| **百万条历史日志** | 翻页转圈、经常 5 秒超时 | **32–64 ms 出结果**，120fps 随便翻 |\r\
  \n| **后台挂机续航** | 偶发风扇起飞/发热，后台多处 1Hz–20Hz 轮询 | 原生 `kqueue` **0 轮询**，App 0.0% / 后台 0.1% CPU |\r\n| **系统与更新门槛**\
  \ | 锁死 macOS 26+，更新要手动拖 DMG | **支持 macOS 15.0+**（兼容 Liquid Glass）+ **内置应用内自动更新** |\r\n\r\n![Pax Connect\
  \ 流量监控与 120fps 应用分流视图](https://paxproxy.org/assets/demo/traffic.webp?v=20261207)\r\n\r\n---\r\n\r\n\
  ### 3. 工程、编译与测试效率对比\r\n\r\n| 工程维度 | 优化前 | 优化后 | 核心手段 |\r\n| :--- | :--- | :--- | :--- |\r\n| **SQLite\
  \ 查询与写入** | 5 万行 UDF 23.34ms / 394,870 allocs；Journal 211k/s | **6.62ms / 13 allocs（-99.99% 分配）**；WAL\
  \ **~3M/s（13×）** | 换系统 `libsqlite3.dylib` + 纯 C UDF + 二进制 WAL |\r\n| **本地 MCP 服务** | 59 工具 / 4,835 行\
  \ / 400–900 ms | **10 核心工具 / 2,173 行 / 0.12–0.15 ms（3,000×+）** | 去每调 5 子进程验签 + 持久 UDS HTTP/2 长连接 |\r\
  \n| **Debug 编译与测试** | 完整 `xcodebuild` / 串行无缓存 / 45s 超时单测 | **`make fast` 秒级增量 / 并行 + CAS 缓存 / 60ms（750×）**\
  \ | SHA-256 测试缓存 + 仅编 arm64 + `PAX_FAST_TEST_DB=1` |\r\n| **仓库与 AI 上下文** | 1,860 旧切片 / `AGENTS.md` 9.6KB\
  \ / 架构文档 87.5KB | **0 旧切片 / 2.8KB / 2.4KB 索引（-97.3%）** | 归档历史切片 + 拆按需索引，模型幻觉明显减少 |\r\n\r\n---\r\n\r\n\
  ### 4. 我这 3 天真实发给 Gemini 4 Neon 的 3 句原话\r\n\r\n真没写什么“大师级 Prompt”，就是**给夸张目标 + 要顶尖专家方法 + 先出方案再动代码**：\r\
  \n\r\n**例子 1：把三进程内存从 960 MB 干到 ~230 MB**\r\n> 原话：`帮我提升 应用的 cpu 和内存占用 减少 1000x以上，使用最适合的顶尖专家方法给我一个合适的方案`\r\
  \n\r\n结果它没去瞎改小循环，而是直接跑 `footprint` / `vmmap` / `pprof` 逐兆对账，抓出吃掉 257 MB 匿名页的元凶是纯 Go 转译版 `modernc.org/memory`，直接提出「卸载\
  \ `modernc` + 极薄 CGO 直连系统 `/usr/lib/libsqlite3.dylib` + SwiftNIO 8→1 线程 + `kqueue` 去轮询」，落地后后台内存直接从 683\
  \ MB 掉到 115 MB。\r\n\r\n**例子 2：把 MCP 从 59 个工具砍到 10 个，延迟 400–900 ms → 0.12 ms**\r\n> 原话：`简化 mcp 只做必要的功能。有哪些是不必要的，有哪些是要做的？我还希望在\
  \ 设置 MCP 接入旁边加一个按钮用来弹出如何使用mcp来做。充分思考我们的功能能满足哪些？并提升 1000x 倍性能 使用最匹配的顶尖专家方法出一份方案`\r\n\r\n结果它抓出之前每次调用都在后台跑\
  \ 5 个 `codesign`/`PlistBuddy` 子进程验签（占了 99.5% 耗时），直接改成持久化 UDS HTTP/2 长连接池 + 750ms `singleflight`，工具面从\
  \ 59 个合并成 10 个核心工具，代码砍了一半，顺手把设置页的原生「使用指南」弹窗也做了。\r\n\r\n**例子 3：全项目性能体检 + 体积砍三分之二**\r\n> 原话：`扫描整个项目有哪些地方可以做性能优化，我希望提升\
  \ 1000x 以上，如果影响功能和性能告诉我，还要不影响功能和性能的一块对比 使用最匹配的顶尖专家方法出一份方案`\r\n\r\n它直接输出了一份「Track A 零副作用 vs Track B 有权衡」全项目路线图，把\
  \ Swift gRPC 切到 Apple `NIOTS` 干掉 BoringSSL、开 WMO/Thin LTO + Go PGO、Go 4 个二进制合 1，顺手把代理切换从 `networksetup`\
  \ 换成原生 `SCPreferences`（提速 1,607×），最终 DMG 直接从 66 MB 压到 **21.9 MB**。\r\n\r\n![Pax Connect 线路与防漏一键核验](https://paxproxy.org/assets/screenshots/route-diagnostics.webp?v=20261207)\r\
  \n\r\n---\r\n\r\n项目完全开源（GPL-3.0），定位就是个轻量的原生 Mac 代理客户端（直导 Clash/VLESS/Hysteria2、按 App 分流、两跳链、一键防漏体检，顺带附了个可选的本地\
  \ AI 用量账本，不用 AI 工具完全不占资源）。只支持 Apple Silicon + macOS 15.0+，开源版暂时没买 Apple 付费公证，首次打开需要在系统设置点一下「仍要打开」。\r\
  \n\r\n- 官网（含下载、Homebrew 命令与开源仓库入口）：https://paxproxy.org/\r\n- 顺手做的纯静态免费 DNS 泄漏检测：https://paxproxy.org/tools/dns-leak-test/\r\
  \n\r\n说实话，这 3 天最让我意外的不是跑分本身，而是以前总觉得给 AI 写 Prompt 要铺垫几百字，结果直接喊个「1000x + 顶尖专家方法 + 先出方案」，反而逼出了换系统 `libsqlite3.dylib`、`mmap`\
  \ Ring 这种平时自己懒得动手的狠活。\r\n\r\n不知道大家平时让 AI 改性能或者重构老代码，都是怎么下指令的？手头有 M 芯片 Mac 的朋友也可以 `brew` 装一下测测看，遇到卡顿或者槽点直接来喷。"
first_seen: '2026-12-10T10:24:51Z'
last_seen: '2026-12-10T10:24:51Z'
status: pending_filter
sources:
- v2ex
sightings:
- source: v2ex
  url: https://paxproxy.org/assets/demo/overview.webp?v=20261207
  seen_at: '2026-12-10T10:24:51Z'
  metrics:
    comments: 0
  kind: product
---

# Paxproxy

用 **Pure AppKit (Swift 6) + Go (sing-box 1.14.8)** 写了个开源 Mac 代理客户端（Pax Connect，GPL-3.0）。

刚发 `v1.0` 时其实挺劝退的：三进程加起来吃 **~960 MB 内存**（峰值破 1.1 GB），DMG 66 MB，日志一多就超时，切后台 CPU 还会莫名飙高。

这 3 天用 **Gemini 4 Neon** 一路改到了 `v1.6.2`，没写什么长篇 Prompt 模板，每次基本就是一句话丢过去。先把 `v1.0 → v1.6.2` 的**真实物理数据、产品体验和工程效率**三张表摊开，再贴 3 个我这 3 天真实发过的原话例子。

---

### 1. 真实物理数据对比（Apple M1 `darwin/arm64` 实机测量）

| 物理指标 | `v1.0` | `v1.6.2` | 变化 |
| :--- | ---: | ---: | :--- |
| **三进程总物理内存**（App + Daemon + Core） | **~960 MB**（峰值 >1.1 GB） | **~223–238 MB** | **-75%（省 720+ MB）** |
| ↳ 后台 `pax-connectd` | 683 MB（峰值 845 MB） | **115 MB** | **-83.2%** |
| ↳ 前端 `PaxConnect` App | 195 MB（峰值 250 MB） | **63–97 MB**（`leaks` 0 泄漏） | **-50%–68%** |
| **后台静默 CPU** | 偶发飙高 26%–128% | **App 0.0% / 后台 0.1%** | 彻底无感挂机 |
| **网络代理开关 / 释放** | 353–900 ms（`networksetup` 子进程） | **0.22–0.26 ms**（`SCPreferences` 原生，0 分配） | **1,607×** |
| **新连接上屏延迟（实时流）** | 450 ms – 5.4 s | **p50 0.035 ms / p95 0.107 ms**（`mmap` Ring） | **>10,000×** |
| **Release `.app` / 分发 `.dmg`** | 167 MB / 66 MB | **~75–83 MB / 21.9 MB** | **App -50%+ / DMG -66.8%** |

![Pax Connect 22MB Pure AppKit 原生主界面](https://paxproxy.org/assets/demo/overview.webp?v=20261207)

---

### 2. 产品体验前后对比

| 日常场景 | `v1.0` 体感 | `v1.6.2` 体感 |
| :--- | :--- | :--- |
| **冷启动打开** | 先看空白/骨架屏，等数据慢慢刷出 | **亚秒级秒开**，界面与当日数据同帧呈现 |
| **切「本周 / 本月」流量** | 点「本月」卡半秒（655 ms），切 Tab 易闪白 | **1 ms 级响应、零闪白**，指尖跟手 |
| **百万条历史日志** | 翻页转圈、经常 5 秒超时 | **32–64 ms 出结果**，120fps 随便翻 |
| **后台挂机续航** | 偶发风扇起飞/发热，后台多处 1Hz–20Hz 轮询 | 原生 `kqueue` **0 轮询**，App 0.0% / 后台 0.1% CPU |
| **系统与更新门槛** | 锁死 macOS 26+，更新要手动拖 DMG | **支持 macOS 15.0+**（兼容 Liquid Glass）+ **内置应用内自动更新** |

![Pax Connect 流量监控与 120fps 应用分流视图](https://paxproxy.org/assets/demo/traffic.webp?v=20261207)

---

### 3. 工程、编译与测试效率对比

| 工程维度 | 优化前 | 优化后 | 核心手段 |
| :--- | :--- | :--- | :--- |
| **SQLite 查询与写入** | 5 万行 UDF 23.34ms / 394,870 allocs；Journal 211k/s | **6.62ms / 13 allocs（-99.99% 分配）**；WAL **~3M/s（13×）** | 换系统 `libsqlite3.dylib` + 纯 C UDF + 二进制 WAL |
| **本地 MCP 服务** | 59 工具 / 4,835 行 / 400–900 ms | **10 核心工具 / 2,173 行 / 0.12–0.15 ms（3,000×+）** | 去每调 5 子进程验签 + 持久 UDS HTTP/2 长连接 |
| **Debug 编译与测试** | 完整 `xcodebuild` / 串行无缓存 / 45s 超时单测 | **`make fast` 秒级增量 / 并行 + CAS 缓存 / 60ms（750×）** | SHA-256 测试缓存 + 仅编 arm64 + `PAX_FAST_TEST_DB=1` |
| **仓库与 AI 上下文** | 1,860 旧切片 / `AGENTS.md` 9.6KB / 架构文档 87.5KB | **0 旧切片 / 2.8KB / 2.4KB 索引（-97.3%）** | 归档历史切片 + 拆按需索引，模型幻觉明显减少 |

---

### 4. 我这 3 天真实发给 Gemini 4 Neon 的 3 句原话

真没写什么“大师级 Prompt”，就是**给夸张目标 + 要顶尖专家方法 + 先出方案再动代码**：

**例子 1：把三进程内存从 960 MB 干到 ~230 MB**
> 原话：`帮我提升 应用的 cpu 和内存占用 减少 1000x以上，使用最适合的顶尖专家方法给我一个合适的方案`

结果它没去瞎改小循环，而是直接跑 `footprint` / `vmmap` / `pprof` 逐兆对账，抓出吃掉 257 MB 匿名页的元凶是纯 Go 转译版 `modernc.org/memory`，直接提出「卸载 `modernc` + 极薄 CGO 直连系统 `/usr/lib/libsqlite3.dylib` + SwiftNIO 8→1 线程 + `kqueue` 去轮询」，落地后后台内存直接从 683 MB 掉到 115 MB。

**例子 2：把 MCP 从 59 个工具砍到 10 个，延迟 400–900 ms → 0.12 ms**
> 原话：`简化 mcp 只做必要的功能。有哪些是不必要的，有哪些是要做的？我还希望在 设置 MCP 接入旁边加一个按钮用来弹出如何使用mcp来做。充分思考我们的功能能满足哪些？并提升 1000x 倍性能 使用最匹配的顶尖专家方法出一份方案`

结果它抓出之前每次调用都在后台跑 5 个 `codesign`/`PlistBuddy` 子进程验签（占了 99.5% 耗时），直接改成持久化 UDS HTTP/2 长连接池 + 750ms `singleflight`，工具面从 59 个合并成 10 个核心工具，代码砍了一半，顺手把设置页的原生「使用指南」弹窗也做了。

**例子 3：全项目性能体检 + 体积砍三分之二**
> 原话：`扫描整个项目有哪些地方可以做性能优化，我希望提升 1000x 以上，如果影响功能和性能告诉我，还要不影响功能和性能的一块对比 使用最匹配的顶尖专家方法出一份方案`

它直接输出了一份「Track A 零副作用 vs Track B 有权衡」全项目路线图，把 Swift gRPC 切到 Apple `NIOTS` 干掉 BoringSSL、开 WMO/Thin LTO + Go PGO、Go 4 个二进制合 1，顺手把代理切换从 `networksetup` 换成原生 `SCPreferences`（提速 1,607×），最终 DMG 直接从 66 MB 压到 **21.9 MB**。

![Pax Connect 线路与防漏一键核验](https://paxproxy.org/assets/screenshots/route-diagnostics.webp?v=20261207)

---

项目完全开源（GPL-3.0），定位就是个轻量的原生 Mac 代理客户端（直导 Clash/VLESS/Hysteria2、按 App 分流、两跳链、一键防漏体检，顺带附了个可选的本地 AI 用量账本，不用 AI 工具完全不占资源）。只支持 Apple Silicon + macOS 15.0+，开源版暂时没买 Apple 付费公证，首次打开需要在系统设置点一下「仍要打开」。

- 官网（含下载、Homebrew 命令与开源仓库入口）：https://paxproxy.org/
- 顺手做的纯静态免费 DNS 泄漏检测：https://paxproxy.org/tools/dns-leak-test/

说实话，这 3 天最让我意外的不是跑分本身，而是以前总觉得给 AI 写 Prompt 要铺垫几百字，结果直接喊个「1000x + 顶尖专家方法 + 先出方案」，反而逼出了换系统 `libsqlite3.dylib`、`mmap` Ring 这种平时自己懒得动手的狠活。

不知道大家平时让 AI 改性能或者重构老代码，都是怎么下指令的？手头有 M 芯片 Mac 的朋友也可以 `brew` 装一下测测看，遇到卡顿或者槽点直接来喷。

## 笔记


