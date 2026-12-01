---
slug: anthropics-anthropic-sdk-python-v2150
name: 'anthropics/anthropic-sdk-python: v2.15.0'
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
url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.15.0
canonical_url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.15.0
summary: "### Features\n\n* **api:** add api_key_requester_unconfirmed error code to the Admin API\n*\
  \ **api:** add error codes for cost report size limits\n* **api:** add the user_profile_cleared error\
  \ code to workspace updates\n\n\n### Bug Fixes\n\n* **client:** tighten argument checks in structured\
  \ output helpers\n* **credentials:** refresh after a 401 even if a hook changes the Authorization header\n\
  \n  A 401 now also drops the cached token when `max_retries=0`, so the next call refreshes it.\n\n*\
  \ **credentials:** stop processes sharing one login from refreshing each other's tokens in a loop\n\n\
  \n### Chores\n\n* **api:** remove retired Claude Sonnet 4.5 models\n* **docs:** clarify which speed\
  \ needs the fast mode beta header\n* **docs:** explain the compliance review policy category values"
first_seen: '2026-12-01T10:55:12Z'
last_seen: '2026-12-01T10:55:12Z'
status: pending_filter
sources:
- github
sightings:
- source: github
  url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.15.0
  seen_at: '2026-12-01T10:55:12Z'
  metrics:
    reactions: 0
  kind: news
---

# anthropics/anthropic-sdk-python: v2.15.0

### Features

* **api:** add api_key_requester_unconfirmed error code to the Admin API
* **api:** add error codes for cost report size limits
* **api:** add the user_profile_cleared error code to workspace updates


### Bug Fixes

* **client:** tighten argument checks in structured output helpers
* **credentials:** refresh after a 401 even if a hook changes the Authorization header

  A 401 now also drops the cached token when `max_retries=0`, so the next call refreshes it.

* **credentials:** stop processes sharing one login from refreshing each other's tokens in a loop


### Chores

* **api:** remove retired Claude Sonnet 4.5 models
* **docs:** clarify which speed needs the fast mode beta header
* **docs:** explain the compliance review policy category values

## 笔记


