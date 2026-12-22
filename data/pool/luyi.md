---
slug: luyi
name: Luyi
builder: eccstartup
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
status: pending_filter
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

# Luyi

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


