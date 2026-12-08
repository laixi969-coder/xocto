---
slug: anthropics-anthropic-sdk-python-v2180
name: 'anthropics/anthropic-sdk-python: v2.18.0'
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
url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.18.0
canonical_url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.18.0
summary: "### Features\n\n* **api:** add plugin_id to organization skills analytics\n* **api:** add policy\
  \ attestations and eligibility lists to beta user profiles\n\n  The beta user profiles resource no longer\
  \ sends a beta value by default and has the same fields as the generally available resource, plus policy_attestations.\
  \ It keeps the enrollment URL method.\n\n  Added: policy_attestations, eligibility list methods (list,\
  \ retrieve, download), programs, enforcement_status, enforcement_actions and a filter on enforcement\
  \ status when listing.\n\n  Removed: trust_grants and its type, external_id and external_user_onboarded_at.\
  \ Use programs, external_user_details.reference_id and external_user_details.onboarded_at.\n\n  To read\
  \ or write policy_attestations, pass the beta value platform-efs-attestation-2026-11-05. Each value\
  \ is an object, or null to withdraw it. The eligibility list methods send that beta value themselves.\
  \ Passing user-profiles-2026-08-18 or user-profiles-2026-09-04 returns that older format, which these\
  \ types do not describe.\n\n* **api:** add storage_capacity_reached error code on workspaces\n* **api:**\
  \ add typed errors for the eligibility list methods\n* **api:** add user_profile_ids filter to list\
  \ workspaces\n* **middleware:** add `APIRequest.path`\n\n\n### Bug Fixes\n\n* **bedrock,vertex:** re-derive\
  \ base_url when with_options changes region\n* **client:** don't repeat renamed properties in repr()\
  \ and to_json()\n\n  A response property whose Python name differs from its API name, such as `from_`,\
  \ is no longer also kept under its API name among the model's extra properties.\n\n* **client:** fix\
  \ stream and parse crashes on pydantic v1\n* **client:** hide auth headers in debug logs\n* **client:**\
  \ hide sensitive values in repr()\n\n  A property that the API marks as sensitive now prints `REDACTED`\
  \ when you print a model. Read its value from the attribute.\n\n* **client:** pick the variant by its\
  \ discriminator for union responses\n* **client:** raise API errors for raw responses when the client\
  \ has middleware\n* **client:** raise APIConnectionError when a connection drops while a response is\
  \ read\n\n  A connection that fails while the body of a `.with_streaming_response` or raw response is\
  \ read used to raise the HTTP library's own error, such as `httpx2.ReadError`.\n  It now raises `anthropic.APIConnectionError`,\
  \ or its subclass `anthropic.APITimeoutError` for a timeout, with the original error as its `__cause__`.\
  \ Both are also an `anthropic.APIError`.\n  Code that catches `httpx2` errors around these reads should\
  \ catch `anthropic.APIConnectionError` instead.\n  If the connection drops while an error response's\
  \ body is read, the client now raises the error for its status code.\n  An error that your own code\
  \ raises while a stream is read, such as in a wrapper around the response's body, is no longer turned\
  \ into `APIConnectionError`.\n\n* **client:** raise APIConnectionError when a token request loses its\
  \ connection\n\n  A connection that fails while the SDK gets a token or credentials now raises `APIConnectionError`,\
  \ with the original error as its cause, and the request is retried as after any other connection error.\
  \ This covers Google Cloud and Vertex, AWS and Bedrock, workload identity federation and saved logins.\n\
  \n  Code that catches a `google-auth` or `botocore` error for a lost connection should catch `APIConnectionError`\
  \ instead. `except WorkloadIdentityError` still catches what it caught before.\n\n* **environments:**\
  \ protect memory folders and read-only directories from paths with another spelling\n\n  On a disk that\
  \ ignores letter case, the macOS default, a `write` to another spelling of a memory folder's `.anthropic-memory-store`\
  \ file replaced it and stopped the memory sync. It now returns an error, as does a `write` or `edit`\
  \ that spells the path of a memory folder, or of a directory in `read_only_roots`, in another way. A\
  \ memory whose name is another spelling of `.anthropic-memory-store` is no longer synced.\n\n  If the\
  \ disk fails to look up a memory folder or a directory in `read_only_roots`, for example because of\
  \ its permissions, every `write` and `edit` now returns an error that names it.\n\n  `BetaLocalFilePolicy`\
  \ now also refuses a `download_dir` that differs from a path in an upload root only in characters that\
  \ HFS+, an older macOS file system, ignores.\n\n* **environments:** report memory files that are not\
  \ saved after `bash`\n\n  After a `bash` command, the environment worker uploads the memory files that\
  \ changed and waits at most 5 seconds for that. The result of the call then ends with a list of the\
  \ memory files that are not saved, with the reason for each. A file is listed again only if it or its\
  \ reason changes.\n\n* **fallbacks:** fold compaction_delta into the replayed compaction block\n* **pagination:**\
  \ auto-paging continues past an empty page while last_id is set\n* **tools:** detect image and PDF files\
  \ by content in the agent toolset `read` tool\n\n  This applies to a file named `.png`, `.jpg`, `.jpeg`,\
  \ `.gif`, `.webp` or `.pdf`. If its first bytes are another of those formats, the block gets that format's\
  \ media type. If they are none of those formats, `read` treats the file as text: it returns valid UTF-8,\
  \ and gives the model an error for anything else, such as a truncated image, where it used to return\
  \ a block.\n\n\n### Performance Improvements\n\n* **streaming:** free a finished stream that has an\
  \ OpenTelemetry span without waiting for the collector\n\n\n### Chores\n\n* **deps:** bump anyio in\
  \ the dev lockfile\n* **docs:** clarify that a service account's roles limit its org:admin token\n*\
  \ **docs:** clarify when a user profile can be deleted\n* **docs:** correct the availability note on\
  \ the project usage endpoint\n* **docs:** reword Claude Code managed settings descriptions\n* **docs:**\
  \ update telemetry destination descriptions\n* **internal:** add tests for client middleware\n* **internal:**\
  \ fix misc type errors\n* **internal:** let any error be marked as not to retry\n* **internal:** remove\
  \ stale TODO comments\n* **internal:** simplify how the aiohttp client class is defined\n* **internal:**\
  \ use Debian 13 in the dev container\n* **tests:** simplify a type in the request preparation tests\n\
  * **tests:** use the API examples' values for maps of any values in generated tests\n\n\n### Documentation\n\
  \n* **api:** say which user a compliance review item's actor names"
first_seen: '2026-12-08T07:43:07Z'
last_seen: '2026-12-08T07:43:07Z'
status: pending_filter
sources:
- github
sightings:
- source: github
  url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.18.0
  seen_at: '2026-12-08T07:43:07Z'
  metrics:
    reactions: 0
  kind: news
---

# anthropics/anthropic-sdk-python: v2.18.0

### Features

* **api:** add plugin_id to organization skills analytics
* **api:** add policy attestations and eligibility lists to beta user profiles

  The beta user profiles resource no longer sends a beta value by default and has the same fields as the generally available resource, plus policy_attestations. It keeps the enrollment URL method.

  Added: policy_attestations, eligibility list methods (list, retrieve, download), programs, enforcement_status, enforcement_actions and a filter on enforcement status when listing.

  Removed: trust_grants and its type, external_id and external_user_onboarded_at. Use programs, external_user_details.reference_id and external_user_details.onboarded_at.

  To read or write policy_attestations, pass the beta value platform-efs-attestation-2026-11-05. Each value is an object, or null to withdraw it. The eligibility list methods send that beta value themselves. Passing user-profiles-2026-08-18 or user-profiles-2026-09-04 returns that older format, which these types do not describe.

* **api:** add storage_capacity_reached error code on workspaces
* **api:** add typed errors for the eligibility list methods
* **api:** add user_profile_ids filter to list workspaces
* **middleware:** add `APIRequest.path`


### Bug Fixes

* **bedrock,vertex:** re-derive base_url when with_options changes region
* **client:** don't repeat renamed properties in repr() and to_json()

  A response property whose Python name differs from its API name, such as `from_`, is no longer also kept under its API name among the model's extra properties.

* **client:** fix stream and parse crashes on pydantic v1
* **client:** hide auth headers in debug logs
* **client:** hide sensitive values in repr()

  A property that the API marks as sensitive now prints `REDACTED` when you print a model. Read its value from the attribute.

* **client:** pick the variant by its discriminator for union responses
* **client:** raise API errors for raw responses when the client has middleware
* **client:** raise APIConnectionError when a connection drops while a response is read

  A connection that fails while the body of a `.with_streaming_response` or raw response is read used to raise the HTTP library's own error, such as `httpx2.ReadError`.
  It now raises `anthropic.APIConnectionError`, or its subclass `anthropic.APITimeoutError` for a timeout, with the original error as its `__cause__`. Both are also an `anthropic.APIError`.
  Code that catches `httpx2` errors around these reads should catch `anthropic.APIConnectionError` instead.
  If the connection drops while an error response's body is read, the client now raises the error for its status code.
  An error that your own code raises while a stream is read, such as in a wrapper around the response's body, is no longer turned into `APIConnectionError`.

* **client:** raise APIConnectionError when a token request loses its connection

  A connection that fails while the SDK gets a token or credentials now raises `APIConnectionError`, with the original error as its cause, and the request is retried as after any other connection error. This covers Google Cloud and Vertex, AWS and Bedrock, workload identity federation and saved logins.

  Code that catches a `google-auth` or `botocore` error for a lost connection should catch `APIConnectionError` instead. `except WorkloadIdentityError` still catches what it caught before.

* **environments:** protect memory folders and read-only directories from paths with another spelling

  On a disk that ignores letter case, the macOS default, a `write` to another spelling of a memory folder's `.anthropic-memory-store` file replaced it and stopped the memory sync. It now returns an error, as does a `write` or `edit` that spells the path of a memory folder, or of a directory in `read_only_roots`, in another way. A memory whose name is another spelling of `.anthropic-memory-store` is no longer synced.

  If the disk fails to look up a memory folder or a directory in `read_only_roots`, for example because of its permissions, every `write` and `edit` now returns an error that names it.

  `BetaLocalFilePolicy` now also refuses a `download_dir` that differs from a path in an upload root only in characters that HFS+, an older macOS file system, ignores.

* **environments:** report memory files that are not saved after `bash`

  After a `bash` command, the environment worker uploads the memory files that changed and waits at most 5 seconds for that. The result of the call then ends with a list of the memory files that are not saved, with the reason for each. A file is listed again only if it or its reason changes.

* **fallbacks:** fold compaction_delta into the replayed compaction block
* **pagination:** auto-paging continues past an empty page while last_id is set
* **tools:** detect image and PDF files by content in the agent toolset `read` tool

  This applies to a file named `.png`, `.jpg`, `.jpeg`, `.gif`, `.webp` or `.pdf`. If its first bytes are another of those formats, the block gets that format's media type. If they are none of those formats, `read` treats the file as text: it returns valid UTF-8, and gives the model an error for anything else, such as a truncated image, where it used to return a block.


### Performance Improvements

* **streaming:** free a finished stream that has an OpenTelemetry span without waiting for the collector


### Chores

* **deps:** bump anyio in the dev lockfile
* **docs:** clarify that a service account's roles limit its org:admin token
* **docs:** clarify when a user profile can be deleted
* **docs:** correct the availability note on the project usage endpoint
* **docs:** reword Claude Code managed settings descriptions
* **docs:** update telemetry destination descriptions
* **internal:** add tests for client middleware
* **internal:** fix misc type errors
* **internal:** let any error be marked as not to retry
* **internal:** remove stale TODO comments
* **internal:** simplify how the aiohttp client class is defined
* **internal:** use Debian 13 in the dev container
* **tests:** simplify a type in the request preparation tests
* **tests:** use the API examples' values for maps of any values in generated tests


### Documentation

* **api:** say which user a compliance review item's actor names

## 笔记


