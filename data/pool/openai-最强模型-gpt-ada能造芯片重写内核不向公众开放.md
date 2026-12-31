---
slug: openai-最强模型-gpt-ada能造芯片重写内核不向公众开放
name: OpenAI GPT-Ada
builder: ''
category: ''
summary_zh: OpenAI 于 2026-12-21 推出企业/科研前沿合作计划 Voyager 及其首个模型 GPT-Ada（邀请制，首批含 AMD、Epic、Shopify 等）。实测覆盖从零芯片设计、GPU
  内核优化（硬件成本降 72%）、生产级引擎编写与超人类博弈 AI。属模型层发布，非独立应用，进入市场背景流。
inspiration: ''
summary_en: 'OpenAI released GPT-Ada under its new enterprise/research Voyager program (2026-12-21, invitation-only;
  first batch: AMD, Epic, Shopify, etc.). Benchmarks span chip design, GPU kernel optimization (72% hardware-cost
  cut), production engine authoring, and superhuman game AI. Model-layer release, not an independent application;
  routed to market context.'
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
url: http://www.geekpark.net/news/376141
canonical_url: https://geekpark.net/news/376141
summary: 头图来源：OpenAI 官网 在爆出实验大模型「结婚生女儿」的奇闻之后，OpenAI 顺势推出了新模型。 当地时间 12 月 21 日，OpenAI 正式推出面向企业和科研机构的前沿合作计划
  OpenAI Voyager，并同步发布了该计划下的首个模型——GPT-Ada。 OpenAI 推出 OpenAI Voyager，发布 GPT-Ada｜图片来源：X 这个以历史上第一位程序员 Ada
  Lovelace 命名的模型，定位显著高于 OpenAI 目前公开发售的最强旗舰 GPT-6.3 Astra。 和 OpenAI 以往的新模型发布不同，它采取严格的邀请制，首批名单包括 AMD、Epic
  Games、Shopify、Higgsfield 和 Diode Computers 等大公司。 从官网放出的实测来看，GPT-Ada 的能力已经明显超越常规模型。 在芯片设计上，它从零写出了吞吐量达到参考核心
  5 倍的 64 位 RISC-V 处理器，并成功启动了 Linux；在算力优化上，它靠重写底层 GPU 内核，将相当于 1 亿美元的硬件开销降至 2800 万美元，降幅 72%； 在软件与算法领域，一名工程师借助它两天从零写出生产级
  JavaScript 引擎 ，研究员花 6 年读博做出的超人类德州扑克 AI，它只用一个周末就造出了更强的版本。 除此之外，它还交出了两周做完的虚幻引擎 3D 游戏、物理级仿真渲染、真机机器人抓取，以及两篇推进理论物理难题的预印本论文。
  当然，这么强的模型，消费级用户还用不上。 1 在工程约束中，寻找最优解 和上一代推理模型相比，GPT-Ada 真正拉开代差的地方，在于它开始具备在复杂约束里做系统级寻优的能力。 过去的大模型写代码，本质上是做局部模式匹配——给它一个需求，它把人类写过的常见架构拼起来，能跑通就算成功。但在芯片微架构、底层算子、博弈论算法这些硬核工程领域，最难的从来是如何在面积、功耗、延迟、吞吐量这些互相冲突的死约束里，找到一个超越人类经验的最优解。
  GPT-Ada 这次引入了 Persistent mode，模型不再受单次思考的 token 上限约束，而是获得一个模拟时间预算，可以在外部仿真环境（EDA 工具、编译器、物理引擎）的反馈里，沿着「提出假设—跑仿真—看指标—推翻重来」的闭环持续搜索。
  只要一个领域有客观的验证工具，GPT-Ada 就能用算力推演出资深专家，靠十几年经验才摸得到的工程解。 在仿真中，GPT-Ada 设计的 RISC-V 核启动了 Linux，并通过了内存测试｜图片来源：OpenAI
  官网 在芯片设计环节，OpenAI 让 GPT-Ada 根据书面规格，从零编写 RTL 代码来设计一款 64 位乱序执行的 RISC-V CPU 核心，且故意没有给出微架构方案。在最大推理深度下，90%
  的设计通过了仿真验证，成功启动 Linux 并通过内存测试，平均预估吞吐量达到参考核心的 5.0 倍——作为对比，GPT-6.3 Astra 只有 2.1 倍。 在半导体研究机构 SemiAnalysis
  的 GDPx 芯片设计基准测试中，GPT-Ada 拿下 37.1 分，超过 Anthropic 旗舰 Claude Fable 5.2（15.6 分）的两倍。 不过，在重建完整程序的 MirrorCode
  测试中，Claude Fable 5.2 仍以 99% 对 91% 领先；技术社区的分析指出，GPT-Ada 的表现更多依赖每个 token 内部的多步推理，而非显式思维链。 这种能力同样体现在多模块工程和物理约束的处理上：
  自主调度工程闭环 ：在 Blender 中，Voyager 候选模型仅凭文字描述就构建出潮湿森林公路上的拉力赛车场景，自己写了每秒检测 480 次路面的悬架物理模拟程序，并用代码合成了 12 条与雨刮器画面逐帧同步的音轨。
  极速重写底层软件 ：OpenAI 内部一名工程师借助 GPT-Ada，用两天时间从零写出了一个支持任意状态保存与恢复的 JavaScript 引擎，目前已经准备投入生产；OpenAI 研究员、德州扑克
  AI 专家 Noam Brown 也在 X 上发帖称，自己读博花了 6 年研究的超人类扑克 AI，GPT-Ada 用一个周末就造出了更强的版本，还自己琢磨出了新的下注尺度策略。 穿透物理世界 ：从高速混信号
  PCB 布线、整机笔记本 3D 结构与散热设计，到控制真机完成 50 项家居与工业抓取任务，大模型的推理能力开始直接接管物理世界的暗知识。 此外，OpenAI 还同步挂出了两篇物理学预印本论文，分别涉及
  M 理论下的宇宙加速膨胀模型，以及困扰学界 50 年的标准模型实时格点模拟。 2 软件优化，改变了算力成本 在官网列出的七个工程方向中，GPU 内核优化对硬件和算力产业链的影响最直接。 为了测试 GPT-Ada
  压榨硬件性能的上限，OpenAI 拿月之暗面的开源模型 Kimi K3.1-Pro 做实验，分别跑在 NVIDIA GB300 NVL72 和 AMD Instinct MI355X 上。工程师只给了
  Codex 访问 GPU 的权限和一句加速指令，GPT-Ada 就自己拉起一组 Agent 并行跑实验，重写底层 GPU 内核与跨卡调度逻辑。 经
first_seen: '2026-12-31T02:43:24Z'
last_seen: '2026-12-31T02:43:24Z'
status: market_context
sources:
- marketfeeds
sightings:
- source: marketfeeds
  url: http://www.geekpark.net/news/376141
  seen_at: '2026-12-31T02:43:24Z'
  metrics: {}
  kind: news
---

# OpenAI GPT-Ada

头图来源：OpenAI 官网 在爆出实验大模型「结婚生女儿」的奇闻之后，OpenAI 顺势推出了新模型。 当地时间 12 月 21 日，OpenAI 正式推出面向企业和科研机构的前沿合作计划 OpenAI Voyager，并同步发布了该计划下的首个模型——GPT-Ada。 OpenAI 推出 OpenAI Voyager，发布 GPT-Ada｜图片来源：X 这个以历史上第一位程序员 Ada Lovelace 命名的模型，定位显著高于 OpenAI 目前公开发售的最强旗舰 GPT-6.3 Astra。 和 OpenAI 以往的新模型发布不同，它采取严格的邀请制，首批名单包括 AMD、Epic Games、Shopify、Higgsfield 和 Diode Computers 等大公司。 从官网放出的实测来看，GPT-Ada 的能力已经明显超越常规模型。 在芯片设计上，它从零写出了吞吐量达到参考核心 5 倍的 64 位 RISC-V 处理器，并成功启动了 Linux；在算力优化上，它靠重写底层 GPU 内核，将相当于 1 亿美元的硬件开销降至 2800 万美元，降幅 72%； 在软件与算法领域，一名工程师借助它两天从零写出生产级 JavaScript 引擎 ，研究员花 6 年读博做出的超人类德州扑克 AI，它只用一个周末就造出了更强的版本。 除此之外，它还交出了两周做完的虚幻引擎 3D 游戏、物理级仿真渲染、真机机器人抓取，以及两篇推进理论物理难题的预印本论文。 当然，这么强的模型，消费级用户还用不上。 1 在工程约束中，寻找最优解 和上一代推理模型相比，GPT-Ada 真正拉开代差的地方，在于它开始具备在复杂约束里做系统级寻优的能力。 过去的大模型写代码，本质上是做局部模式匹配——给它一个需求，它把人类写过的常见架构拼起来，能跑通就算成功。但在芯片微架构、底层算子、博弈论算法这些硬核工程领域，最难的从来是如何在面积、功耗、延迟、吞吐量这些互相冲突的死约束里，找到一个超越人类经验的最优解。 GPT-Ada 这次引入了 Persistent mode，模型不再受单次思考的 token 上限约束，而是获得一个模拟时间预算，可以在外部仿真环境（EDA 工具、编译器、物理引擎）的反馈里，沿着「提出假设—跑仿真—看指标—推翻重来」的闭环持续搜索。 只要一个领域有客观的验证工具，GPT-Ada 就能用算力推演出资深专家，靠十几年经验才摸得到的工程解。 在仿真中，GPT-Ada 设计的 RISC-V 核启动了 Linux，并通过了内存测试｜图片来源：OpenAI 官网 在芯片设计环节，OpenAI 让 GPT-Ada 根据书面规格，从零编写 RTL 代码来设计一款 64 位乱序执行的 RISC-V CPU 核心，且故意没有给出微架构方案。在最大推理深度下，90% 的设计通过了仿真验证，成功启动 Linux 并通过内存测试，平均预估吞吐量达到参考核心的 5.0 倍——作为对比，GPT-6.3 Astra 只有 2.1 倍。 在半导体研究机构 SemiAnalysis 的 GDPx 芯片设计基准测试中，GPT-Ada 拿下 37.1 分，超过 Anthropic 旗舰 Claude Fable 5.2（15.6 分）的两倍。 不过，在重建完整程序的 MirrorCode 测试中，Claude Fable 5.2 仍以 99% 对 91% 领先；技术社区的分析指出，GPT-Ada 的表现更多依赖每个 token 内部的多步推理，而非显式思维链。 这种能力同样体现在多模块工程和物理约束的处理上： 自主调度工程闭环 ：在 Blender 中，Voyager 候选模型仅凭文字描述就构建出潮湿森林公路上的拉力赛车场景，自己写了每秒检测 480 次路面的悬架物理模拟程序，并用代码合成了 12 条与雨刮器画面逐帧同步的音轨。 极速重写底层软件 ：OpenAI 内部一名工程师借助 GPT-Ada，用两天时间从零写出了一个支持任意状态保存与恢复的 JavaScript 引擎，目前已经准备投入生产；OpenAI 研究员、德州扑克 AI 专家 Noam Brown 也在 X 上发帖称，自己读博花了 6 年研究的超人类扑克 AI，GPT-Ada 用一个周末就造出了更强的版本，还自己琢磨出了新的下注尺度策略。 穿透物理世界 ：从高速混信号 PCB 布线、整机笔记本 3D 结构与散热设计，到控制真机完成 50 项家居与工业抓取任务，大模型的推理能力开始直接接管物理世界的暗知识。 此外，OpenAI 还同步挂出了两篇物理学预印本论文，分别涉及 M 理论下的宇宙加速膨胀模型，以及困扰学界 50 年的标准模型实时格点模拟。 2 软件优化，改变了算力成本 在官网列出的七个工程方向中，GPU 内核优化对硬件和算力产业链的影响最直接。 为了测试 GPT-Ada 压榨硬件性能的上限，OpenAI 拿月之暗面的开源模型 Kimi K3.1-Pro 做实验，分别跑在 NVIDIA GB300 NVL72 和 AMD Instinct MI355X 上。工程师只给了 Codex 访问 GPU 的权限和一句加速指令，GPT-Ada 就自己拉起一组 Agent 并行跑实验，重写底层 GPU 内核与跨卡调度逻辑。 经

## 笔记


