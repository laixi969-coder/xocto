---
slug: ollama-ollama-v04024
name: Ollama
builder: ollama
category: 基础层
summary_zh: 开发者在本地部署模型时，用 Ollama 拉取并运行模型；本次更新后可拉取 MolmoWeb2 浏览器代理模型，由模型读取网页截图完成任务，并修复了工具调用与内存跟踪问题，最终交付是本地可调用的模型服务。
inspiration: 趋势是浏览器代理模型开始能在本地运行，截图理解与工具调用的可靠性成为关键；切入可放在对数据不出本机有要求的旧流程，如内部系统录入、合规网页巡检，按任务结果收费，而不是再做一个模型运行时。
summary_en: Developers deploying models locally use Ollama to pull and run them; this release adds the
  MolmoWeb2 browser-agent models that read website screenshots to complete tasks, plus fixes to tool calling
  and memory tracking, delivering a locally callable model service.
inspiration_en: The trend is browser-agent models becoming runnable locally, with screenshot understanding
  and tool-call reliability as the bottleneck; the opening is legacy workflows that require data to stay
  on-device, such as internal system entry or compliance web checks, priced per completed task rather
  than another model runtime.
priority_review: false
project_type: open_source
industries: []
industries_en: []
jobs: []
jobs_en: []
regions: []
regions_en: []
open_source: true
url: https://github.com/ollama/ollama/releases/tag/v0.40.24
canonical_url: https://github.com/ollama/ollama/releases/tag/v0.40.24
summary: "## MolmoWeb2\r\n\r\nAi2's [molmoweb2](https://ollama.com/library/molmoweb2) is now supported\
  \ locally in Ollama. It is a family of open browser agents, in 2B, 4B, 9B and 27B sizes, that complete\
  \ tasks on websites by reading screenshots.\r\n\r\n```\r\nollama pull molmoweb2:9b\r\n```\r\n\r\nNote:\
  \ MolmoWeb2 is a browser agent and runs through Ai2's Chrome extension. Setup steps are on the model\
  \ page.\r\n\r\n## What's Changed\r\n\r\n* Clef 2 now runs on Windows and Linux by [@dhiltgen](https://github.com/dhiltgen)\
  \ in [#20602](https://github.com/ollama/ollama/pull/20602)\r\n* `ollama launch pi` now sets up Pi through\
  \ the Ollama plugin by [@hoyyeva](https://github.com/hoyyeva) in [#19798](https://github.com/ollama/ollama/pull/19798)\r\
  \n* More reliable tool calling through the OpenAI-compatible API by [@Sampsonyu](https://github.com/Sampsonyu)\
  \ in [#20564](https://github.com/ollama/ollama/pull/20564) and [@milennalim](https://github.com/milennalim)\
  \ in [#20587](https://github.com/ollama/ollama/pull/20587)\r\n* Qwen models no longer return an error\
  \ when a reply contains a malformed tool call and no tools were requested by [@jaingaurav](https://github.com/jaingaurav)\
  \ in [#20597](https://github.com/ollama/ollama/pull/20597)\r\n* Fixed a crash when loading Qwen4 with\
  \ a draft model on Apple silicon by [@jaingaurav](https://github.com/jaingaurav) in [#20592](https://github.com/ollama/ollama/pull/20592)\r\
  \n* Better memory tracking on macOS by [@Lanqiao-Luca](https://github.com/Lanqiao-Luca) in [#19897](https://github.com/ollama/ollama/pull/19897)\r\
  \n* Updated dependencies by [@pdevine](https://github.com/pdevine) in [#20635](https://github.com/ollama/ollama/pull/20635)\r\
  \n\r\n## New Contributors\r\n* @Sampsonyu made their first contribution in https://github.com/ollama/ollama/pull/20564\r\
  \n* @Lanqiao-Luca made their first contribution in https://github.com/ollama/ollama/pull/19897\r\n*\
  \ @jayd609 made their first contribution in https://github.com/ollama/ollama/pull/20606\r\n\r\n**Full\
  \ Changelog**: https://github.com/ollama/ollama/compare/v0.40.23...v0.40.24-rc0"
first_seen: '2026-12-19T01:18:08Z'
last_seen: '2026-12-19T01:18:08Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://github.com/ollama/ollama/releases/tag/v0.40.24
  seen_at: '2026-12-19T01:18:08Z'
  metrics:
    reactions: 7
  kind: news
---

# Ollama

## MolmoWeb2

Ai2's [molmoweb2](https://ollama.com/library/molmoweb2) is now supported locally in Ollama. It is a family of open browser agents, in 2B, 4B, 9B and 27B sizes, that complete tasks on websites by reading screenshots.

```
ollama pull molmoweb2:9b
```

Note: MolmoWeb2 is a browser agent and runs through Ai2's Chrome extension. Setup steps are on the model page.

## What's Changed

* Clef 2 now runs on Windows and Linux by [@dhiltgen](https://github.com/dhiltgen) in [#20602](https://github.com/ollama/ollama/pull/20602)
* `ollama launch pi` now sets up Pi through the Ollama plugin by [@hoyyeva](https://github.com/hoyyeva) in [#19798](https://github.com/ollama/ollama/pull/19798)
* More reliable tool calling through the OpenAI-compatible API by [@Sampsonyu](https://github.com/Sampsonyu) in [#20564](https://github.com/ollama/ollama/pull/20564) and [@milennalim](https://github.com/milennalim) in [#20587](https://github.com/ollama/ollama/pull/20587)
* Qwen models no longer return an error when a reply contains a malformed tool call and no tools were requested by [@jaingaurav](https://github.com/jaingaurav) in [#20597](https://github.com/ollama/ollama/pull/20597)
* Fixed a crash when loading Qwen4 with a draft model on Apple silicon by [@jaingaurav](https://github.com/jaingaurav) in [#20592](https://github.com/ollama/ollama/pull/20592)
* Better memory tracking on macOS by [@Lanqiao-Luca](https://github.com/Lanqiao-Luca) in [#19897](https://github.com/ollama/ollama/pull/19897)
* Updated dependencies by [@pdevine](https://github.com/pdevine) in [#20635](https://github.com/ollama/ollama/pull/20635)

## New Contributors
* @Sampsonyu made their first contribution in https://github.com/ollama/ollama/pull/20564
* @Lanqiao-Luca made their first contribution in https://github.com/ollama/ollama/pull/19897
* @jayd609 made their first contribution in https://github.com/ollama/ollama/pull/20606

**Full Changelog**: https://github.com/ollama/ollama/compare/v0.40.23...v0.40.24-rc0

## 笔记


