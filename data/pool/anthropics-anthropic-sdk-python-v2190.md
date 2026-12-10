---
slug: anthropics-anthropic-sdk-python-v2190
name: 'anthropics/anthropic-sdk-python: v2.19.0'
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
url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.19.0
canonical_url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.19.0
summary: "### Features\n\n* **api:** add async tools and Managed Agents custom tool policies\n\n  Adds\
  \ `status` on tool results, the `wait_20261101` tool and `capabilities.async_tools`. Managed Agents\
  \ gains `async_tools` on sessions and deployments, and `permission_policy` on custom tools.\n\n* **api:**\
  \ add Claude Tag Bundle repositories and plugins endpoints\n* **api:** add compliance_api_in_use error\
  \ for compliance settings updates\n* **api:** add Connectors, Connector Requests and Connector Request\
  \ Blocks to the Admin API\n* **api:** add cryptanalysis refusal category\n* **api:** add error codes\
  \ for JSON value and document text limits\n* **api:** add session error types for images and documents\
  \ that an agent went on without\n* **api:** add support for reading and replacing the IP allowlist\n\
  * **api:** add the baa_confirmation_required error to workspace create and update\n* **api:** add the\
  \ inference_geo_required error code to messages\n* **api:** add the linked_billing_required error code\n\
  * **api:** add the media_download_failed and media_processing_failed error codes\n* **api:** name the\
  \ compliance review case action refusal\n\n\n### Bug Fixes\n\n* **aws:** sign each request with one\
  \ snapshot of the AWS credentials\n\n  `AnthropicBedrock`, `AnthropicBedrockMantle` and `AnthropicAWS`\
  \ could sign a request with an access key, secret key and session token from different renewals of temporary\
  \ AWS credentials, which AWS refuses with a 403. With an assumed role whose credentials last 15 minutes\
  \ (`duration_seconds = 900`), every request failed this way.\n\n* **google-cloud:** send compliance\
  \ routes to the organization endpoint\n* **parsing:** return an answer that parses to `[]`, `0` or `False`\
  \ from `parsed_output` instead of `None`\n* **streaming:** end a stream that is silent for 5 minutes\n\
  \n  Without a `timeout` of your own, a stream that sends nothing for 5 minutes now raises `anthropic.APITimeoutError`.\
  \ It used to take 10 minutes. Opening the stream still has 10 minutes, and `DefaultAioHttpClient` is\
  \ unchanged.\n\n* **threads:** keep threading when `thread_not_found` follows a change to the request\n\
  \n\n### Chores\n\n* **api:** remove retired Claude Mythos Preview model\n* **docs:** add deprecation\
  \ messages to deprecated fields\n* **docs:** clarify what the Analytics file count includes\n* **docs:**\
  \ clarify when a plugin's skill name is already taken\n* **docs:** drop workspace removal advice from\
  \ telemetry destinations\n* **docs:** say that Managed Agents keeps queued messages after an error\n\
  * **docs:** use valid dates in Analytics API examples\n* **internal:** fix lint with anyio 4.14\n* **internal:**\
  \ record the retry attempt on each request\n* **internal:** wait for the tool to start in session runner\
  \ and environment worker tests\n\n\n### Documentation\n\n* **api:** list the supported order_by values\
  \ for the analytics endpoints\n* **api:** name the action that a compliance review case records\n* **api:**\
  \ say what to check when storage_not_ready lasts\n* **computer-use:** have the sample confirm ask before\
  \ a click, scroll or drag presses a key\n* name the current permission for detaching External Storage"
first_seen: '2026-12-10T10:24:57Z'
last_seen: '2026-12-10T10:24:57Z'
status: pending_filter
sources:
- github
sightings:
- source: github
  url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.19.0
  seen_at: '2026-12-10T10:24:57Z'
  metrics:
    reactions: 0
  kind: news
---

# anthropics/anthropic-sdk-python: v2.19.0

### Features

* **api:** add async tools and Managed Agents custom tool policies

  Adds `status` on tool results, the `wait_20261101` tool and `capabilities.async_tools`. Managed Agents gains `async_tools` on sessions and deployments, and `permission_policy` on custom tools.

* **api:** add Claude Tag Bundle repositories and plugins endpoints
* **api:** add compliance_api_in_use error for compliance settings updates
* **api:** add Connectors, Connector Requests and Connector Request Blocks to the Admin API
* **api:** add cryptanalysis refusal category
* **api:** add error codes for JSON value and document text limits
* **api:** add session error types for images and documents that an agent went on without
* **api:** add support for reading and replacing the IP allowlist
* **api:** add the baa_confirmation_required error to workspace create and update
* **api:** add the inference_geo_required error code to messages
* **api:** add the linked_billing_required error code
* **api:** add the media_download_failed and media_processing_failed error codes
* **api:** name the compliance review case action refusal


### Bug Fixes

* **aws:** sign each request with one snapshot of the AWS credentials

  `AnthropicBedrock`, `AnthropicBedrockMantle` and `AnthropicAWS` could sign a request with an access key, secret key and session token from different renewals of temporary AWS credentials, which AWS refuses with a 403. With an assumed role whose credentials last 15 minutes (`duration_seconds = 900`), every request failed this way.

* **google-cloud:** send compliance routes to the organization endpoint
* **parsing:** return an answer that parses to `[]`, `0` or `False` from `parsed_output` instead of `None`
* **streaming:** end a stream that is silent for 5 minutes

  Without a `timeout` of your own, a stream that sends nothing for 5 minutes now raises `anthropic.APITimeoutError`. It used to take 10 minutes. Opening the stream still has 10 minutes, and `DefaultAioHttpClient` is unchanged.

* **threads:** keep threading when `thread_not_found` follows a change to the request


### Chores

* **api:** remove retired Claude Mythos Preview model
* **docs:** add deprecation messages to deprecated fields
* **docs:** clarify what the Analytics file count includes
* **docs:** clarify when a plugin's skill name is already taken
* **docs:** drop workspace removal advice from telemetry destinations
* **docs:** say that Managed Agents keeps queued messages after an error
* **docs:** use valid dates in Analytics API examples
* **internal:** fix lint with anyio 4.14
* **internal:** record the retry attempt on each request
* **internal:** wait for the tool to start in session runner and environment worker tests


### Documentation

* **api:** list the supported order_by values for the analytics endpoints
* **api:** name the action that a compliance review case records
* **api:** say what to check when storage_not_ready lasts
* **computer-use:** have the sample confirm ask before a click, scroll or drag presses a key
* name the current permission for detaching External Storage

## 笔记


