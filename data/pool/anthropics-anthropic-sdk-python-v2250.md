---
slug: anthropics-anthropic-sdk-python-v2250
name: Anthropic Python SDK
builder: anthropics
category: ''
summary_zh: Anthropic 官方 Python SDK 的版本更新，面向调用 Claude API 的开发者，新增中断后续跑、超时控制与凭据管理能力。
inspiration: ''
summary_en: A version update to Anthropic's official Python SDK for developers calling the Claude API,
  adding resume-after-interruption, timeout control and credential management.
inspiration_en: ''
priority_review: false
project_type: open_source
industries: []
industries_en: []
jobs: []
jobs_en: []
regions: []
regions_en: []
open_source: true
url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.25.0
canonical_url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.25.0
summary: "### Features\n\n* **api:** add schema_enforcement_failed to the beta stop_details types\n* **api:**\
  \ add support for Claude Tag Bundle credentials and domains\n* **api:** add support for creating and\
  \ renaming Claude Tag Bundles\n* **api:** add support for resumption and server timeouts\n\n  Send the\
  \ `resumption-2026-10-08` beta and enable `resumption` to continue a response that stopped at a limit.\
  \ `server_timeout_minutes` sets how long the server works on a request. In the beta types, `stop_details`\
  \ is now a union, so check its type before reading a refusal's fields.\n\n* **middleware:** add BetaAutoResumeMiddleware\n\
  * **streaming:** handle incomplete blocks and replayed output\n\n  The `content_block` of the beta `content_block_stop`\
  \ event can now also be a `BetaIncompleteContentBlock`, which it is when a block was cut off with `resumption`\
  \ enabled.\n\n* **threads:** resume a turn from its token\n\n\n### Bug Fixes\n\n* **client:** always\
  \ send raw requests from the cloud platform clients\n* **client:** correct recent regressions in local\
  \ file handling\n* **client:** hide the methods that a cloud platform lacks from its client\n* **tools:**\
  \ continue a paused turn before a new tool runner sends tool changes or a compaction\n* **vertex:**\
  \ send raw requests for `/v1/` paths to the right URL\n\n\n### Chores\n\n* **docs:** describe how analytics\
  \ reports round date ranges\n\n\n### Documentation\n\n* **api:** describe who can set Workspace safeguards_storage\
  \ to none\n* **api:** say when analytics reports withhold a former member's email address\n* **examples:**\
  \ use Claude Opus 5.6 and Sonnet 5.6"
first_seen: '2026-12-23T02:21:15Z'
last_seen: '2026-12-23T02:21:15Z'
status: market_context
sources:
- github
sightings:
- source: github
  url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.25.0
  seen_at: '2026-12-23T02:21:15Z'
  metrics:
    reactions: 0
  kind: news
---

# Anthropic Python SDK

### Features

* **api:** add schema_enforcement_failed to the beta stop_details types
* **api:** add support for Claude Tag Bundle credentials and domains
* **api:** add support for creating and renaming Claude Tag Bundles
* **api:** add support for resumption and server timeouts

  Send the `resumption-2026-10-08` beta and enable `resumption` to continue a response that stopped at a limit. `server_timeout_minutes` sets how long the server works on a request. In the beta types, `stop_details` is now a union, so check its type before reading a refusal's fields.

* **middleware:** add BetaAutoResumeMiddleware
* **streaming:** handle incomplete blocks and replayed output

  The `content_block` of the beta `content_block_stop` event can now also be a `BetaIncompleteContentBlock`, which it is when a block was cut off with `resumption` enabled.

* **threads:** resume a turn from its token


### Bug Fixes

* **client:** always send raw requests from the cloud platform clients
* **client:** correct recent regressions in local file handling
* **client:** hide the methods that a cloud platform lacks from its client
* **tools:** continue a paused turn before a new tool runner sends tool changes or a compaction
* **vertex:** send raw requests for `/v1/` paths to the right URL


### Chores

* **docs:** describe how analytics reports round date ranges


### Documentation

* **api:** describe who can set Workspace safeguards_storage to none
* **api:** say when analytics reports withhold a former member's email address
* **examples:** use Claude Opus 5.6 and Sonnet 5.6

## 笔记


