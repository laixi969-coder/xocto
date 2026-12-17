---
slug: anthropics-anthropic-sdk-python-v2220
name: 'anthropics/anthropic-sdk-python: v2.22.0'
builder: anthropics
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
url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.22.0
canonical_url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.22.0
summary: "### Features\n\n* **api:** add IAM user and root user caller types for Amazon Bedrock\n* **api:**\
  \ add plugin IDs to organization plugin analytics\n* **api:** add support for telemetry destinations\
  \ outside beta\n* **api:** remove deprecated fields from beta telemetry destinations\n\n  The beta telemetry\
  \ destinations resource no longer sends a beta value by default and has the same fields as the generally\
  \ available API.\n\n  Read `last_error`, `last_error_at` and `last_success_at` under `delivery_health.traces`\
  \ instead of directly under `delivery_health`. The API's response to a delete has `telemetry_destination_id`\
  \ instead of `id`.\n\n* **bedrock:** support token counting on the Bedrock client\n\n\n### Bug Fixes\n\
  \n* **client:** correct the token usage reported for server-side and streamed fallbacks, including on\
  \ OpenTelemetry spans\n* **client:** count a fallback during a stream as a resend on OpenTelemetry spans\n\
  * **client:** trim the API key and keep it out of header errors\n\n  An API key or auth token that starts\
  \ or ends with a line break, or ends in a space, now works. For one with a line break inside, the traceback\
  \ of the `APIConnectionError` no longer contains the key.\n\n\n### Chores\n\n* **docs:** clarify when\
  \ Compliance Access Keys are accepted\n* **docs:** describe plugin retry codes, scan findings and rate\
  \ limits\n* **docs:** name flat fees as a case where the Analytics API model field is null\n* **docs:**\
  \ update field descriptions for Amazon Bedrock\n* **docs:** use us-east-1 in the External Storage region\
  \ examples\n* **internal:** generate the platform clients\n* **internal:** keep a blank credential header\
  \ when trimming\n* **internal:** load the platform clients' modules in lib with the package\n* **internal:**\
  \ set up the dev container's TLS before its features\n* **internal:** stop two random failures of the\
  \ session tool runner property tests\n* **internal:** update code owners\n* **internal:** use newer\
  \ TLS settings for Python in the dev container\n\n\n### Documentation\n\n* **api:** clarify compaction\
  \ block descriptions"
first_seen: '2026-12-17T02:25:47Z'
last_seen: '2026-12-17T02:25:47Z'
status: pending_filter
sources:
- github
sightings:
- source: github
  url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.22.0
  seen_at: '2026-12-17T02:25:47Z'
  metrics:
    reactions: 0
  kind: news
---

# anthropics/anthropic-sdk-python: v2.22.0

### Features

* **api:** add IAM user and root user caller types for Amazon Bedrock
* **api:** add plugin IDs to organization plugin analytics
* **api:** add support for telemetry destinations outside beta
* **api:** remove deprecated fields from beta telemetry destinations

  The beta telemetry destinations resource no longer sends a beta value by default and has the same fields as the generally available API.

  Read `last_error`, `last_error_at` and `last_success_at` under `delivery_health.traces` instead of directly under `delivery_health`. The API's response to a delete has `telemetry_destination_id` instead of `id`.

* **bedrock:** support token counting on the Bedrock client


### Bug Fixes

* **client:** correct the token usage reported for server-side and streamed fallbacks, including on OpenTelemetry spans
* **client:** count a fallback during a stream as a resend on OpenTelemetry spans
* **client:** trim the API key and keep it out of header errors

  An API key or auth token that starts or ends with a line break, or ends in a space, now works. For one with a line break inside, the traceback of the `APIConnectionError` no longer contains the key.


### Chores

* **docs:** clarify when Compliance Access Keys are accepted
* **docs:** describe plugin retry codes, scan findings and rate limits
* **docs:** name flat fees as a case where the Analytics API model field is null
* **docs:** update field descriptions for Amazon Bedrock
* **docs:** use us-east-1 in the External Storage region examples
* **internal:** generate the platform clients
* **internal:** keep a blank credential header when trimming
* **internal:** load the platform clients' modules in lib with the package
* **internal:** set up the dev container's TLS before its features
* **internal:** stop two random failures of the session tool runner property tests
* **internal:** update code owners
* **internal:** use newer TLS settings for Python in the dev container


### Documentation

* **api:** clarify compaction block descriptions

## 笔记


