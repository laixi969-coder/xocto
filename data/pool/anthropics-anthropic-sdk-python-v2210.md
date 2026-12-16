---
slug: anthropics-anthropic-sdk-python-v2210
name: Anthropic SDK for Python
builder: anthropics
category: ''
summary_zh: Anthropic 于 2026 年 12 月 14 日发布 Python SDK v2.21.0，插件与插件市场支持退出 beta，用量与成本报告新增聊天、会话标签及 Claude
  Meetings 产品筛选，webhook 事件改用 session_id 等具名资源 ID。这是模型厂商的平台接口更新，不是独立应用，因此作为市场背景记录。
inspiration: ''
summary_en: Anthropic released Python SDK v2.21.0 on December 14, 2026, moving plugin and plugin marketplace
  support out of beta, adding chat and session tags plus a Claude Meetings product filter to usage and
  cost reports, and switching webhook events to named resource IDs such as session_id. This is a platform
  interface update from a model vendor, not a standalone application, so it is recorded as market context.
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
url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.21.0
canonical_url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.21.0
summary: "### Features\n\n* **api:** add `skill_id`, `message_batch_id` and similar fields to delete responses\
  \ and deprecate their `id`\n* **api:** add allow_on_chats_and_sessions to Project tag keys\n* **api:**\
  \ add chat and session tags to the usage and cost reports\n* **api:** add Claude Meetings to the product\
  \ filter of the usage and cost reports\n* **api:** add named resource IDs such as session_id to webhook\
  \ event data and deprecate data.id\n* **api:** add read-only repositories to Claude Tag Bundles\n* **api:**\
  \ add support for plugins and plugin marketplaces outside beta\n\n  The beta plugins methods and commands\
  \ no longer send the\n  ce-plugins-2026-09-01 beta header, which the API no longer needs.\n\n  In the\
  \ SDK libraries, for beta callers: the errors and details types for\n  plugin_name_taken, registration_pending,\
  \ scan_failed, scan_pending,\n  skill_name_taken and unsupported_charset lose their Beta prefix and\
  \ move out of\n  the beta namespace. Plugin types that were nested under each use are now shared\n \
  \ named types. An installation setting's target no longer has an\n  organization_member variant. Names\
  \ for the gitlab\n  marketplace source and the cli component type now follow each language's\n  spelling\
  \ of GitLab and CLI.\n\n  content_scan.reason is now an enum, and its values change from kebab-case\
  \ to\n  snake_case: credential-exposure becomes credential_exposure. Code that\n  compares the old strings\
  \ stops matching, with no error.\n\n  In the SDK libraries and the CLI, the beta method and command\
  \ that write a\n  plugin's installation setting are renamed from set to update, the name they\n  have\
  \ outside beta.\n\n  Names with the word sha now follow each language's spelling of SHA: commit_sha\n\
  \  and last_sync_read_sha on plugin marketplaces, and sha on the beta Managed\n  Agents commit checkout.\n\
  \n* **api:** add telemetry_destination_id to the telemetry destination delete response and deprecate\
  \ id\n* **api:** add the mcp_server_name_invalid error code\n* **api:** filter the API key list by type\
  \ and principal, list Admin API keys, and add `key_type`\n* **api:** read, update and delete Admin API\
  \ keys\n* **api:** report automatic approvals of spend-limit increases\n* **client:** add the refusal\
  \ category to OpenTelemetry spans\n* **types:** accept a plain map for a custom tool's input schema\n\
  \n\n### Bug Fixes\n\n* **api:** accept null traces when creating telemetry destinations\n* **api:**\
  \ document the storage_quota_exceeded error on Skills uploads\n* **aws:** fall back to the AWS profile's\
  \ region in `AnthropicAWS` and `AnthropicBedrockMantle`\n\n  With no `aws_region` argument and no `AWS_REGION`\
  \ or `AWS_DEFAULT_REGION` variable, `AnthropicAWS`, `AnthropicBedrockMantle` and their async clients\
  \ now use the region of the AWS profile (`aws_profile`, `AWS_PROFILE` or the default profile), as `AnthropicBedrock`\
  \ already does. They used to raise `No AWS region was provided`, and still do when the profile has no\
  \ region or doesn't exist. The lookup needs `boto3`. A client that needs no region, such as one with\
  \ an API key and its own `base_url`, doesn't read the profile.\n\n* **bedrock:** convert streams to\
  \ SSE on clients that have middleware\n* **files:** stop modifying the headers passed in a file tuple\n\
  * **parsing:** accept `cache_control`, `container`, `inference_geo`, `user_profile_id` and `workspace_id`\
  \ in `messages.parse()`\n* **parsing:** accept a JSON schema whose `type` is a list of types\n\n  `transform_schema()`,\
  \ and so `messages.parse()` and `output_format`, raised `AssertionError` on a schema such as `{\"type\"\
  : [\"string\", \"null\"]}`. The list is now sent as written, and the schema's other keywords are handled\
  \ as they are for each type in the list. A type name the SDK doesn't know is also sent as written, for\
  \ the API to reject, where it used to raise `AssertionError`.\n\n* **tools:** say which arguments are\
  \ invalid when a function tool rejects its input\n\n  When Claude calls a `beta_tool` or `beta_async_tool`\
  \ function with input that doesn't fit the function's signature, the error now names each argument and\
  \ what is wrong with it, for example `Invalid arguments for function get_weather: location: Missing\
  \ required argument; units: Input should be 'c' or 'f'`. The tool runner sends that text to Claude in\
  \ the `is_error` tool result, so Claude can correct the call. It used to read only `Invalid arguments\
  \ for function get_weather`. Pydantic's copy of the rejected input is left out.\n\n\n### Performance\
  \ Improvements\n\n* **threads:** spend less time checking `system` and `tools` on each turn\n\n  An\
  \ object that reports `dict` as its class without being one, such as a wrapping or lazy proxy, is now\
  \ compared as a mapping, so an equal one passed on a later turn continues the thread instead of being\
  \ refused.\n\n\n### Chores\n\n* **api:** deprecate three delivery_health fields on telemetry destinations\n\
  * **docs:** clarify when thinking deltas include estimated_tokens\n* **docs:** note deprecated fields\
  \ in doc comments and help text\n* **internal:** change how the dev container sets TLS for Node.js\n\
  * **internal:** keep sq out of the dev container\n* **internal:** read boolean client options from the\
  \ environment in one way\n* **internal:** rename tracing internals\n* **internal:** say which files\
  \ of the Bedrock client are generated\n* **internal:** tidy imports and layout of generated code\n*\
  \ **internal:** use newer TLS settings in the dev container\n\n\n### Documentation\n\n* **tools:** correct\
  \ the examples in the abstract memory tools' docstrings"
first_seen: '2026-12-15T16:02:26Z'
last_seen: '2026-12-15T16:02:26Z'
status: market_context
sources:
- github
sightings:
- source: github
  url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.21.0
  seen_at: '2026-12-15T16:02:26Z'
  metrics:
    reactions: 0
  kind: news
---

# Anthropic SDK for Python

### Features

* **api:** add `skill_id`, `message_batch_id` and similar fields to delete responses and deprecate their `id`
* **api:** add allow_on_chats_and_sessions to Project tag keys
* **api:** add chat and session tags to the usage and cost reports
* **api:** add Claude Meetings to the product filter of the usage and cost reports
* **api:** add named resource IDs such as session_id to webhook event data and deprecate data.id
* **api:** add read-only repositories to Claude Tag Bundles
* **api:** add support for plugins and plugin marketplaces outside beta

  The beta plugins methods and commands no longer send the
  ce-plugins-2026-09-01 beta header, which the API no longer needs.

  In the SDK libraries, for beta callers: the errors and details types for
  plugin_name_taken, registration_pending, scan_failed, scan_pending,
  skill_name_taken and unsupported_charset lose their Beta prefix and move out of
  the beta namespace. Plugin types that were nested under each use are now shared
  named types. An installation setting's target no longer has an
  organization_member variant. Names for the gitlab
  marketplace source and the cli component type now follow each language's
  spelling of GitLab and CLI.

  content_scan.reason is now an enum, and its values change from kebab-case to
  snake_case: credential-exposure becomes credential_exposure. Code that
  compares the old strings stops matching, with no error.

  In the SDK libraries and the CLI, the beta method and command that write a
  plugin's installation setting are renamed from set to update, the name they
  have outside beta.

  Names with the word sha now follow each language's spelling of SHA: commit_sha
  and last_sync_read_sha on plugin marketplaces, and sha on the beta Managed
  Agents commit checkout.

* **api:** add telemetry_destination_id to the telemetry destination delete response and deprecate id
* **api:** add the mcp_server_name_invalid error code
* **api:** filter the API key list by type and principal, list Admin API keys, and add `key_type`
* **api:** read, update and delete Admin API keys
* **api:** report automatic approvals of spend-limit increases
* **client:** add the refusal category to OpenTelemetry spans
* **types:** accept a plain map for a custom tool's input schema


### Bug Fixes

* **api:** accept null traces when creating telemetry destinations
* **api:** document the storage_quota_exceeded error on Skills uploads
* **aws:** fall back to the AWS profile's region in `AnthropicAWS` and `AnthropicBedrockMantle`

  With no `aws_region` argument and no `AWS_REGION` or `AWS_DEFAULT_REGION` variable, `AnthropicAWS`, `AnthropicBedrockMantle` and their async clients now use the region of the AWS profile (`aws_profile`, `AWS_PROFILE` or the default profile), as `AnthropicBedrock` already does. They used to raise `No AWS region was provided`, and still do when the profile has no region or doesn't exist. The lookup needs `boto3`. A client that needs no region, such as one with an API key and its own `base_url`, doesn't read the profile.

* **bedrock:** convert streams to SSE on clients that have middleware
* **files:** stop modifying the headers passed in a file tuple
* **parsing:** accept `cache_control`, `container`, `inference_geo`, `user_profile_id` and `workspace_id` in `messages.parse()`
* **parsing:** accept a JSON schema whose `type` is a list of types

  `transform_schema()`, and so `messages.parse()` and `output_format`, raised `AssertionError` on a schema such as `{"type": ["string", "null"]}`. The list is now sent as written, and the schema's other keywords are handled as they are for each type in the list. A type name the SDK doesn't know is also sent as written, for the API to reject, where it used to raise `AssertionError`.

* **tools:** say which arguments are invalid when a function tool rejects its input

  When Claude calls a `beta_tool` or `beta_async_tool` function with input that doesn't fit the function's signature, the error now names each argument and what is wrong with it, for example `Invalid arguments for function get_weather: location: Missing required argument; units: Input should be 'c' or 'f'`. The tool runner sends that text to Claude in the `is_error` tool result, so Claude can correct the call. It used to read only `Invalid arguments for function get_weather`. Pydantic's copy of the rejected input is left out.


### Performance Improvements

* **threads:** spend less time checking `system` and `tools` on each turn

  An object that reports `dict` as its class without being one, such as a wrapping or lazy proxy, is now compared as a mapping, so an equal one passed on a later turn continues the thread instead of being refused.


### Chores

* **api:** deprecate three delivery_health fields on telemetry destinations
* **docs:** clarify when thinking deltas include estimated_tokens
* **docs:** note deprecated fields in doc comments and help text
* **internal:** change how the dev container sets TLS for Node.js
* **internal:** keep sq out of the dev container
* **internal:** read boolean client options from the environment in one way
* **internal:** rename tracing internals
* **internal:** say which files of the Bedrock client are generated
* **internal:** tidy imports and layout of generated code
* **internal:** use newer TLS settings in the dev container


### Documentation

* **tools:** correct the examples in the abstract memory tools' docstrings

## 笔记


