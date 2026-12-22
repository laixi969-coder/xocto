---
slug: luyi
name: routerplus
builder: eccstartup
category: AI + 开发
summary_zh: 开发者在接入新模型供应商时打开它，把供应商名和 API Key 交给 resolveConnection，取回拼好的请求地址、认证头、协议类型和示例模型；请求仍由自己的程序直连上游，也可选用统一调用层，最终拿到可直接发请求的连接配置。
inspiration: 趋势是模型供应商数量膨胀后，接入资料的维护本身成了重复劳动，目录与核对状态可以独立于 SDK 版本更新。切入可从多供应商接入的团队工具或托管目录服务做起，按目录维护与核对收费，而非卖
  token 差价。
summary_en: When integrating a new model provider, a developer passes the provider name and API key to
  resolveConnection and gets back the assembled request URL, auth headers, protocol type, and example
  models; requests still go directly from their own program to the upstream, with an optional unified
  call layer, yielding a connection config ready to send.
inspiration_en: The trend is that as model providers multiply, maintaining integration details becomes
  repetitive work, and a catalog with verification status can update independently of SDK versions. An
  entry point is a team tool or hosted catalog service for multi-provider integration, charging for catalog
  maintenance and verification rather than token markup.
priority_review: false
project_type: open_source
industries:
- 软件开发
industries_en:
- Software Development
jobs:
- 开发者在接入多家模型 API 时，需要反复核对各家的请求地址、认证头和协议格式，以完成调用代码的编写与维护
jobs_en:
- Developers integrating multiple model APIs must repeatedly check each provider's request URL, auth headers,
  and protocol format to write and maintain calling code
regions: []
regions_en: []
open_source: true
url: https://luyi.science/routerplus/catalog.json
canonical_url: https://luyi.science/routerplus/catalog.json
summary: "最近接各种模型 API，最烦的不是调不通，是每次都要重新对一遍：base URL 后面到底拼什么、认证头叫 `Authorization` 还是 `x-api-key`、模型列表去哪拉、响应长什么样、同一个供应商的\
  \ coding plan 和按量计费是不是两个地址……这些事不难，就是碎。过两个月再回来看，又忘了。\r\n\r\n所以我把它们整理成了一个开源库：routerplus。MIT，TypeScript\
  \ / Python / Rust 都有。\r\n\r\n它不代理请求，也不是 one-api 那种网关。最基础的一层就是一份带校验的“供应商接入资料”和几个函数：给 `provider`、`apiKey`，最多再加个\
  \ endpoint 或参数，它把拼好的 URL、请求头、协议类型和示例模型还给你。请求从你自己的程序发给上游，不经过第三方服务器；你也可以用它带的统一调用层。\r\n\r\n```ts\r\nimport\
  \ { resolveConnection } from 'routerplus';\r\n\r\nconst conn = resolveConnection({\r\n  provider: 'deepseek',\r\
  \n  apiKey: process.env.DEEPSEEK_API_KEY!,\r\n});\r\n\r\nconn.url;           // 请求地址\r\nconn.headers;\
  \       // 请求头\r\nconn.apiStyle;      // 该走哪种协议\r\nconn.exampleModels; // 看文档时拿来填的示例模型\r\n```\r\n\r\n\
  目前目录里收了 48 个供应商、331 个端点，除了 chat，也有 TTS、STT、embeddings、图片、视频这些。不过数量不是重点，也不是每个都真机跑过：每一项标了 `verified` /\
  \ `partial` / `untested`，带来源链接和核对日期。没测过的就写了没测过，别把它当“全都可用”的保证。\r\n\r\n几个可能对做工具的人有用的点：\r\n\r\n- 三种语言吃同一份\
  \ snake_case JSON，共用一套测试夹具。TS 零运行时依赖，Python 只用标准库。\r\n- 目录不用跟着版本走：应用启动时 `refreshProviderCatalog()` 拉一下\
  \ <https://luyi.science/routerplus/catalog.json>，加模型、改端点不用等发新包。缓存里只有目录和 ETag，不放 API Key。\r\n- 还带了一层统一调用：`callModel`\
  \ / `streamModel` 把 7 种 chat 协议的请求和响应转成同一套格式，支持流式、工具调用、图片和思考往返。非 chat 端点没做“统一所有格式”的梦，老实提供一个 `callEndpoint`，只帮你把地址和认证头准备好。\r\
  \n- 自带的连接模板把各家常用端点列好了，空 Key，可以按需填；Key 落盘时 POSIX 权限是 `0600`。\r\n\r\n当然它也有明显边界：不是多 Key 轮询、计费和转发网关；不是 agent\
  \ 框架；不是所有供应商 API 的万能抽象。如果你的问题本来就应该交给 LiteLLM 或 OpenRouter，那用它们更省事。routerplus 想省的是“每次接一家模型前，先去翻一遍文档，再手写一遍\
  \ URL 和 header”的这点破事。\r\n\r\n仓库（MIT）：<https://github.com/eccstartup/routerplus>\r\n目录浏览：<https://luyi.science/routerplus/>\r\
  \n\r\n版本还是 0.1.0，接口后面可能还会改。有端点写错、协议行为对不上，欢迎直接提 issue 或 PR。"
first_seen: '2026-12-22T03:20:29Z'
last_seen: '2026-12-22T03:20:29Z'
status: queued
sources:
- v2ex
sightings:
- source: v2ex
  url: https://luyi.science/routerplus/catalog.json
  seen_at: '2026-12-22T03:20:29Z'
  metrics:
    comments: 0
  kind: product
---

# routerplus

最近接各种模型 API，最烦的不是调不通，是每次都要重新对一遍：base URL 后面到底拼什么、认证头叫 `Authorization` 还是 `x-api-key`、模型列表去哪拉、响应长什么样、同一个供应商的 coding plan 和按量计费是不是两个地址……这些事不难，就是碎。过两个月再回来看，又忘了。

所以我把它们整理成了一个开源库：routerplus。MIT，TypeScript / Python / Rust 都有。

它不代理请求，也不是 one-api 那种网关。最基础的一层就是一份带校验的“供应商接入资料”和几个函数：给 `provider`、`apiKey`，最多再加个 endpoint 或参数，它把拼好的 URL、请求头、协议类型和示例模型还给你。请求从你自己的程序发给上游，不经过第三方服务器；你也可以用它带的统一调用层。

```ts
import { resolveConnection } from 'routerplus';

const conn = resolveConnection({
  provider: 'deepseek',
  apiKey: process.env.DEEPSEEK_API_KEY!,
});

conn.url;           // 请求地址
conn.headers;       // 请求头
conn.apiStyle;      // 该走哪种协议
conn.exampleModels; // 看文档时拿来填的示例模型
```

目前目录里收了 48 个供应商、331 个端点，除了 chat，也有 TTS、STT、embeddings、图片、视频这些。不过数量不是重点，也不是每个都真机跑过：每一项标了 `verified` / `partial` / `untested`，带来源链接和核对日期。没测过的就写了没测过，别把它当“全都可用”的保证。

几个可能对做工具的人有用的点：

- 三种语言吃同一份 snake_case JSON，共用一套测试夹具。TS 零运行时依赖，Python 只用标准库。
- 目录不用跟着版本走：应用启动时 `refreshProviderCatalog()` 拉一下 <https://luyi.science/routerplus/catalog.json>，加模型、改端点不用等发新包。缓存里只有目录和 ETag，不放 API Key。
- 还带了一层统一调用：`callModel` / `streamModel` 把 7 种 chat 协议的请求和响应转成同一套格式，支持流式、工具调用、图片和思考往返。非 chat 端点没做“统一所有格式”的梦，老实提供一个 `callEndpoint`，只帮你把地址和认证头准备好。
- 自带的连接模板把各家常用端点列好了，空 Key，可以按需填；Key 落盘时 POSIX 权限是 `0600`。

当然它也有明显边界：不是多 Key 轮询、计费和转发网关；不是 agent 框架；不是所有供应商 API 的万能抽象。如果你的问题本来就应该交给 LiteLLM 或 OpenRouter，那用它们更省事。routerplus 想省的是“每次接一家模型前，先去翻一遍文档，再手写一遍 URL 和 header”的这点破事。

仓库（MIT）：<https://github.com/eccstartup/routerplus>
目录浏览：<https://luyi.science/routerplus/>

版本还是 0.1.0，接口后面可能还会改。有端点写错、协议行为对不上，欢迎直接提 issue 或 PR。

## 笔记


