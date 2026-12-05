---
slug: openai-openai-python-v3640
name: 'openai/openai-python: v3.64.0'
builder: openai
category: ''
summary_zh: ''
inspiration: ''
summary_en: ''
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
url: https://github.com/openai/openai-python/releases/tag/v3.64.0
canonical_url: https://github.com/openai/openai-python/releases/tag/v3.64.0
summary: '## [3.64.0](https://github.com/openai/openai-python/compare/v3.63.0...v3.64.0) (2026-12-05)



  ### ⚠ BREAKING CHANGES


  * **api:** Type checkers can flag direct `provider.region` access even for bucket-only callers. At runtime,
  reading it on a custom endpoint raises `AttributeError`. Check `provider.type != "custom_endpoint"`
  first. ([#4374](https://github.com/openai/openai-python/issues/4374))


  ### Features


  * **api:** add memory and history to beta agents ([#4372](https://github.com/openai/openai-python/issues/4372))
  ([cc52701](https://github.com/openai/openai-python/commit/cc52701034dd9843c84640415604e03a47b2a8d1))

  * **api:** add model and token category to organization costs ([#4365](https://github.com/openai/openai-python/issues/4365))
  ([43b6ff6](https://github.com/openai/openai-python/commit/43b6ff60b2751dcb25167d6b010e603d31b9b5b0))

  * **api:** add project API key status filters ([#4371](https://github.com/openai/openai-python/issues/4371))
  ([7adbcba](https://github.com/openai/openai-python/commit/7adbcba5279589f3b23028510ac37b1467634ae9))

  * **api:** support custom HTTPS providers for external storage ([#4374](https://github.com/openai/openai-python/issues/4374))
  ([dfed070](https://github.com/openai/openai-python/commit/dfed070a4e65acb475ec0946c4ea32518a71af0d))



  ### Bug Fixes


  * **streaming:** omit payloads from invalid delta errors ([#4375](https://github.com/openai/openai-python/issues/4375))
  ([ba6e577](https://github.com/openai/openai-python/commit/ba6e57797bfcc9a9a700ee1ef4263b3cf16cf747))



  ### Chores


  * **api:** clarify agent session deletion ([#4368](https://github.com/openai/openai-python/issues/4368))
  ([8f651c7](https://github.com/openai/openai-python/commit/8f651c7cf245d34236dd2c4a8f734f5a0bb46add))'
first_seen: '2026-12-05T03:39:33Z'
last_seen: '2026-12-05T03:39:33Z'
status: pending_filter
sources:
- github
sightings:
- source: github
  url: https://github.com/openai/openai-python/releases/tag/v3.64.0
  seen_at: '2026-12-05T03:39:33Z'
  metrics:
    reactions: 0
  kind: news
---

# openai/openai-python: v3.64.0

## [3.64.0](https://github.com/openai/openai-python/compare/v3.63.0...v3.64.0) (2026-12-05)


### ⚠ BREAKING CHANGES

* **api:** Type checkers can flag direct `provider.region` access even for bucket-only callers. At runtime, reading it on a custom endpoint raises `AttributeError`. Check `provider.type != "custom_endpoint"` first. ([#4374](https://github.com/openai/openai-python/issues/4374))

### Features

* **api:** add memory and history to beta agents ([#4372](https://github.com/openai/openai-python/issues/4372)) ([cc52701](https://github.com/openai/openai-python/commit/cc52701034dd9843c84640415604e03a47b2a8d1))
* **api:** add model and token category to organization costs ([#4365](https://github.com/openai/openai-python/issues/4365)) ([43b6ff6](https://github.com/openai/openai-python/commit/43b6ff60b2751dcb25167d6b010e603d31b9b5b0))
* **api:** add project API key status filters ([#4371](https://github.com/openai/openai-python/issues/4371)) ([7adbcba](https://github.com/openai/openai-python/commit/7adbcba5279589f3b23028510ac37b1467634ae9))
* **api:** support custom HTTPS providers for external storage ([#4374](https://github.com/openai/openai-python/issues/4374)) ([dfed070](https://github.com/openai/openai-python/commit/dfed070a4e65acb475ec0946c4ea32518a71af0d))


### Bug Fixes

* **streaming:** omit payloads from invalid delta errors ([#4375](https://github.com/openai/openai-python/issues/4375)) ([ba6e577](https://github.com/openai/openai-python/commit/ba6e57797bfcc9a9a700ee1ef4263b3cf16cf747))


### Chores

* **api:** clarify agent session deletion ([#4368](https://github.com/openai/openai-python/issues/4368)) ([8f651c7](https://github.com/openai/openai-python/commit/8f651c7cf245d34236dd2c4a8f734f5a0bb46add))

## 笔记


