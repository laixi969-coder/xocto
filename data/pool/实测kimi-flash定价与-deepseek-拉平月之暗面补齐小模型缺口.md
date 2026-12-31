---
slug: 实测kimi-flash定价与-deepseek-拉平月之暗面补齐小模型缺口
name: K3.2 Flash
builder: ''
category: ''
summary_zh: 月之暗面 12 月 30 日发布 K3.2 Flash，国内输入价 2 元/百万 token（7 月 K3 为 20 元），降幅超 90%，与 DeepSeek Flash 级定价拉平；海外缓存命中价仅为常规输入的
  2%。OpenRouter 数据显示 11 月 token 消耗前八模型中五款为 Flash 级，DeepSeek V4.1 Flash 用量约为 K3.1 Pro 的 17 倍。该定价使月之暗面在低成本推理市场正面进入竞争，直接降低依赖轻量
  API 的 Agent 编排、代码补全与批量内容生成应用的推理成本，短期推理预算可压缩至原先的十分之一。
inspiration: ''
summary_en: Moonshot AI launched K3.2 Flash on Dec 30, cutting domestic input price to ¥2/M tokens (vs
  ¥20 for K3 in July), matching DeepSeek's Flash-tier pricing. OpenRouter data shows five of the top-eight
  models by token consumption are Flash-level. This price parity compresses inference budgets for agent
  orchestration, code completion, and batch content generation workloads to roughly one-tenth of prior
  costs.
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
url: http://www.geekpark.net/news/376140
canonical_url: https://geekpark.net/news/376140
summary: 头图来源：Kimi 公众号 前段时间，月之暗面要发 Flash 模型的消息一直在传，开发者圈里也有内测的消息。 今天上午，月之暗面正式通过 Kimi 公众号和官方博客发布 K3.2 Flash，这也是其第一款
  Flash 模型。 模型支持 100 万 token 上下文，原生支持图片和视频输入；国内 API 定价为每百万 token 输入 2 元、输出 8 元，缓存命中的输入 0.04 元；产品端当天起在
  Kimi Work、Kimi Code、Kimi.ai 和手机 App 陆续上线，12 至 24 小时内覆盖全量用户，API 和模型权重在未来几周开放。海外定价则为输入 0.30 美元、输出 1.20
  美元、缓存输入 0.006 美元，缓存价格比常规输入低 98%。 最近，头部厂商接连把资源投向轻量模型，OpenRouter 的数据显示，截至 11 月底，过去 30 天 token 消耗量前八的模型里有五款是
  Flash，排在首位的 DeepSeek V4.1 Flash，用量约为 K3.1 Pro 的 17 倍。 DeepSeek 新竞品 如果把 K3.2 Flash 放到月之暗面自己的产品线里，可以看到价格变化的幅度很明显。
  今年 7 月，月之暗面发布总参数 2.8 万亿的 K3，当时 API 价格为每百万 token 输入 20 元、输出 100 元，上线没几天就因为算力紧缺暂停了新用户订阅。10 月 K3.1 Pro
  发布，输入和输出价格分别降到 13 元和 68 元。到 K3.2 Flash，输出价格进一步落到 8 元。同样输出 100 万 token，K3 时代要花 100 元，现在只需要 8 元。 横向对比的话，K3.2
  Flash 公布的三项价格与 DeepSeek V4.1 Flash 高峰时段完全一致，区别在于 DeepSeek 保留峰谷定价，闲时价格打五折。 跑分方面，官方基准图选取的对照对象是 DeepSeek
  V4.1 Flash 1214、MiniMax M4、GPT-6.2 Sol 和 Claude Opus 5.5，覆盖编码、智能体、推理、知识和多模态五类任务。 在 Terminal-Bench 4.1
  上，K3.2 Flash 得 60.6 分，落后 DeepSeek V4.1 Flash 的 61.1 分 0.5 分，高于 MiniMax M4 的 56.6 分；在 FrontierSWE v2、ProgramBench
  和 BenchCAD 2.1 等测试中，K3.2 Flash 的成绩高于 DeepSeek。差距最大的单项是考察专业长文档处理的 GDP.pdf，K3.2 Flash 得 49 分，领先 DeepSeek
  10.2 分，同时超过 GPT-6.2 Sol 和 Claude Opus 5.5。同时，长文本处理仍然是月之暗面手里最有竞争力的一张牌。 不过，这些成绩全部在最高推理档位 Max 下取得，官方建议日常使用
  Low 或 High 档，只有最棘手的任务才开 Max，档位切换后实际表现会有差异。在模型定位上，官方称，在 Kimi 模型家族内部，K3.1 Pro 在更难的任务上仍然更强，K3.2 Flash 与其他前沿模型之间还存在明显差距。
  我实测了一个大模型测试里常见「鹈鹕骑自行车」，几分钟的时间，K3.2 Flash 在 Max 模式下给出的结果还是蛮不错的。 K3.2 Flash 花了几分钟时间做出的「鹈鹕骑自行车」｜图片来源：极客公园
  它没有停留在生成普通静态图文，而是直接产出了带骨骼 IK 物理、Verlet 绳索阻尼的单文件可交互 HTML 动画，配套速度调节、冲刺模式、昼夜晴雨联动、点击投喂彩蛋等功能，还能同步触发对应情境的旁白
  OS 和音效，音画配合得很完整 ， 成品也可以直接运行。 这个「鹈鹕骑自行车」动画完整性和可交互性都还不错 ｜视频来源：极客公园 作为一个轻量模型，K3.2
first_seen: '2026-12-31T02:43:24Z'
last_seen: '2026-12-31T02:43:24Z'
status: market_context
sources:
- marketfeeds
sightings:
- source: marketfeeds
  url: http://www.geekpark.net/news/376140
  seen_at: '2026-12-31T02:43:24Z'
  metrics: {}
  kind: news
---

# K3.2 Flash

头图来源：Kimi 公众号 前段时间，月之暗面要发 Flash 模型的消息一直在传，开发者圈里也有内测的消息。 今天上午，月之暗面正式通过 Kimi 公众号和官方博客发布 K3.2 Flash，这也是其第一款 Flash 模型。 模型支持 100 万 token 上下文，原生支持图片和视频输入；国内 API 定价为每百万 token 输入 2 元、输出 8 元，缓存命中的输入 0.04 元；产品端当天起在 Kimi Work、Kimi Code、Kimi.ai 和手机 App 陆续上线，12 至 24 小时内覆盖全量用户，API 和模型权重在未来几周开放。海外定价则为输入 0.30 美元、输出 1.20 美元、缓存输入 0.006 美元，缓存价格比常规输入低 98%。 最近，头部厂商接连把资源投向轻量模型，OpenRouter 的数据显示，截至 11 月底，过去 30 天 token 消耗量前八的模型里有五款是 Flash，排在首位的 DeepSeek V4.1 Flash，用量约为 K3.1 Pro 的 17 倍。 DeepSeek 新竞品 如果把 K3.2 Flash 放到月之暗面自己的产品线里，可以看到价格变化的幅度很明显。 今年 7 月，月之暗面发布总参数 2.8 万亿的 K3，当时 API 价格为每百万 token 输入 20 元、输出 100 元，上线没几天就因为算力紧缺暂停了新用户订阅。10 月 K3.1 Pro 发布，输入和输出价格分别降到 13 元和 68 元。到 K3.2 Flash，输出价格进一步落到 8 元。同样输出 100 万 token，K3 时代要花 100 元，现在只需要 8 元。 横向对比的话，K3.2 Flash 公布的三项价格与 DeepSeek V4.1 Flash 高峰时段完全一致，区别在于 DeepSeek 保留峰谷定价，闲时价格打五折。 跑分方面，官方基准图选取的对照对象是 DeepSeek V4.1 Flash 1214、MiniMax M4、GPT-6.2 Sol 和 Claude Opus 5.5，覆盖编码、智能体、推理、知识和多模态五类任务。 在 Terminal-Bench 4.1 上，K3.2 Flash 得 60.6 分，落后 DeepSeek V4.1 Flash 的 61.1 分 0.5 分，高于 MiniMax M4 的 56.6 分；在 FrontierSWE v2、ProgramBench 和 BenchCAD 2.1 等测试中，K3.2 Flash 的成绩高于 DeepSeek。差距最大的单项是考察专业长文档处理的 GDP.pdf，K3.2 Flash 得 49 分，领先 DeepSeek 10.2 分，同时超过 GPT-6.2 Sol 和 Claude Opus 5.5。同时，长文本处理仍然是月之暗面手里最有竞争力的一张牌。 不过，这些成绩全部在最高推理档位 Max 下取得，官方建议日常使用 Low 或 High 档，只有最棘手的任务才开 Max，档位切换后实际表现会有差异。在模型定位上，官方称，在 Kimi 模型家族内部，K3.1 Pro 在更难的任务上仍然更强，K3.2 Flash 与其他前沿模型之间还存在明显差距。 我实测了一个大模型测试里常见「鹈鹕骑自行车」，几分钟的时间，K3.2 Flash 在 Max 模式下给出的结果还是蛮不错的。 K3.2 Flash 花了几分钟时间做出的「鹈鹕骑自行车」｜图片来源：极客公园 它没有停留在生成普通静态图文，而是直接产出了带骨骼 IK 物理、Verlet 绳索阻尼的单文件可交互 HTML 动画，配套速度调节、冲刺模式、昼夜晴雨联动、点击投喂彩蛋等功能，还能同步触发对应情境的旁白 OS 和音效，音画配合得很完整 ， 成品也可以直接运行。 这个「鹈鹕骑自行车」动画完整性和可交互性都还不错 ｜视频来源：极客公园 作为一个轻量模型，K3.2

## 笔记


