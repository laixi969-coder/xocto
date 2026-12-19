---
slug: anthropics-anthropic-sdk-python-v2230
name: Anthropic SDK for Python
builder: anthropics
category: ''
summary_zh: 这是 Anthropic 官方 Python SDK 的一次版本更新，属于开发者接口与平台能力变化，而非独立应用。它让用量与成本报表可按产品筛选、用户分析可统计连接器文件与标记请求，并让
  MCP 工具结果支持图片、Workspace 支持零数据保留配置。对 AI 应用而言，这降低了成本归因、用量审计与数据保留合规的实现门槛；但仅凭一次 SDK 发布不能推断行业整体转向。
inspiration: ''
summary_en: This is a version update to Anthropic's official Python SDK, a developer interface and platform
  capability change rather than a standalone application. It lets usage and cost reports filter by product,
  lets user analytics count connector files and tagged requests, and adds image support in MCP tool results
  plus a zero-data-retention option for Workspace. For AI applications this lowers the effort of cost
  attribution, usage auditing and data-retention compliance; a single SDK release does not show the whole
  industry has shifted.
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
url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.23.0
canonical_url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.23.0
summary: "### Features\n\n* **api:** add Claude Science to the product filter of the usage and cost reports\n\
  * **api:** add connector file upload and download counts to user analytics\n* **api:** add each user's\
  \ tagged request count to the analytics users report\n* **api:** add images in MCP tool results\n\n\
  \  Send `mcp-client-2026-11-21` in place of earlier MCP beta headers. In the beta types, the items of\
  \ `mcp_tool_result` content are now text or image blocks, so code that assumes text needs to check each\
  \ item's type.\n\n* **api:** add none to Workspace safeguards_storage for zero data retention\n* **api:**\
  \ add organization_mcp_servers_disabled and organization_media_urls_disabled error codes\n* **api:**\
  \ add resource-named ID fields to Claude Tag delete responses and deprecate `id`\n* **api:** add the\
  \ schema_compilation_rate_limit_exceeded error code\n\n\n### Bug Fixes\n\n* **api:** declare organization_mcp_servers_disabled\
  \ and organization_media_urls_disabled as 403 errors\n* **bedrock:** send betas, including those set\
  \ for the whole client, in the request body\n* **client:** raise when middleware sets a header to `None`\n\
  * **deps:** require truststore 0.10.5 for TLS fixes on macOS and Windows\n\n  With truststore 0.10.5,\
  \ threads that share a client do TLS handshakes one at a time.\n\n* **foundry:** don't print the token\
  \ when the token provider returns the wrong type\n* **tools:** keep the agent toolset's file tools in\
  \ their directories while symlinks change\n\n  `read`, `write`, `edit`, `glob` and `grep` now refuse\
  \ a path through an absolute symlink, or with control or text-direction characters. Relative symlinks\
  \ that stay inside `workdir`, or inside one of `allowed_roots`, still work. `write` and `edit` replace\
  \ a file instead of changing it in place, so it then belongs to the process's user, and the files and\
  \ directories that `write` creates are private to the user. `resolve_path` is deprecated. The shell\
  \ of `bash` starts with `PWD` set to `workdir`, and the environment worker no longer lists memory folders\
  \ inside `workdir` in `allowed_roots`.\n\n* **tools:** keep the installation of skills inside the working\
  \ directory\n\n  A skill must be a zip archive that unpacks to at most 1 GiB and 10,000 files and directories,\
  \ and its name must be one file name. The installed files are now readable only by their owner. A `skills`\
  \ directory that is an absolute symlink, or leads out of the working directory, is refused.\n\n* **tools:**\
  \ keep the memory tool and the memory sync inside their folders\n\n  Both now refuse absolute symlinks\
  \ and names with control or text-direction characters, and the errors of the memory tool for existing\
  \ files and paths outside `/memories` have a new text. The memory tool also raises `ToolError` if its\
  \ directory cannot be created. Memory files with a backslash in their name now sync.\n\n* **tools:**\
  \ run ripgrep in the grep tool with a time limit and without the process's environment\n\n  `rg` is\
  \ stopped after 60 seconds. It gets only the locale, `TZ` and `TMPDIR` from the environment. On Windows,\
  \ `grep` always uses its built-in search.\n\n* **tools:** run the `bash` tool's shell through the internal\
  \ process module\n\n  A timeout, a cancellation or a close also stops jobs in a process group of their\
  \ own. The output loses control characters such as `\\r`, and stdout and stderr are capped at 8 MiB\
  \ each. Relative entries of `PATH` and the loader's variables are dropped. A shell that can't start\
  \ raises `AnthropicError`. `BashSession.exec` raises `RuntimeError` if `close` is called meanwhile and\
  \ `ValueError` for a timeout of 0, less or more than 24 days, and its `exit_code` is -1 for a shell\
  \ that a signal ended. A long output is saved in `TMPDIR` or `/tmp`. `BashSession()` takes other arguments,\
  \ so use `BashSession.start()`.\n\n* **tools:** use the internal file system module in the glob tool\
  \ and the browser file policy\n\n  `glob` no longer enters a symlinked directory that a wildcard matches\
  \ (name it in the pattern or in `path` instead), and leaves out absolute symlinks. A pattern that ends\
  \ in `**` lists files too on every Python version. `BetaLocalFilePolicy` and `beta_check_upload_path`\
  \ refuse a path through an absolute symlink, through a symlink from one root into another, or with control\
  \ or text-direction characters. An upload root must be a directory, and an uploaded file must exist.\
  \ With `strict_roots=False`, `beta_check_upload_path` now also refuses `..` and a path that reaches\
  \ a root through a symlink outside it. `BetaLocalFilePolicy` raises `ToolsetConfigError` if `download_dir`\
  \ is set and it or an upload root can't be resolved, as in a symlink loop.\n\n\n### Chores\n\n* **api:**\
  \ remove deprecated beta header values\n\n  Delete `message-batches-2024-09-24`, `prompt-caching-2024-07-31`,\
  \ `pdfs-2024-09-25`, `token-counting-2024-11-01`, `token-efficient-tools-2025-02-19`, `extended-cache-ttl-2025-04-11`,\
  \ `cache-diagnosis-2026-04-07` and `ce-user-management-2026-07-13` from your requests. `files-api-2025-04-14`\
  \ and `skills-2025-10-02` select the beta response shapes, so pass them as strings until you have followed\
  \ the [Files API](https://platform.claude.com/docs/en/build-with-claude/files#migrate-from-files-api-2025-04-14)\
  \ and [Skills](https://platform.claude.com/docs/en/build-with-claude/skills-guide#migrate-from-skills-2025-10-02)\
  \ migration guides.\n\n* **docs:** clarify sandbox, skill and S3 descriptions on Amazon Bedrock\n* **docs:**\
  \ reword the transcripts_storage_required error description\n* **internal:** add file system and process\
  \ modules\n* **internal:** remove unreleased code\n* **internal:** update the generator's config\n*\
  \ **internal:** use newer TLS and SSH settings in the dev container\n\n\n### Documentation\n\n* **api:**\
  \ attaching safeguards storage turns retention on with zero data retention\n* improve the documentation\
  \ of the messages helper methods\n\n\n### Refactors\n\n* **credentials:** read credential and config\
  \ files through the internal file system module\n\n  A profile name may now contain any character that\
  \ a file name may, such as a leading dot, and a credentials or config file may be a symlink to any place.\
  \ A credentials or config file is now refused if it belongs to another user who is not root, and so\
  \ is an `active_config` that other users can change. A credentials file that cannot be written raises\
  \ `CredentialsError`. The errors for a file that cannot be read no longer have an `OSError` as their\
  \ cause."
first_seen: '2026-12-19T01:18:08Z'
last_seen: '2026-12-19T01:18:08Z'
status: market_context
sources:
- github
sightings:
- source: github
  url: https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.23.0
  seen_at: '2026-12-19T01:18:08Z'
  metrics:
    reactions: 0
  kind: news
---

# Anthropic SDK for Python

### Features

* **api:** add Claude Science to the product filter of the usage and cost reports
* **api:** add connector file upload and download counts to user analytics
* **api:** add each user's tagged request count to the analytics users report
* **api:** add images in MCP tool results

  Send `mcp-client-2026-11-21` in place of earlier MCP beta headers. In the beta types, the items of `mcp_tool_result` content are now text or image blocks, so code that assumes text needs to check each item's type.

* **api:** add none to Workspace safeguards_storage for zero data retention
* **api:** add organization_mcp_servers_disabled and organization_media_urls_disabled error codes
* **api:** add resource-named ID fields to Claude Tag delete responses and deprecate `id`
* **api:** add the schema_compilation_rate_limit_exceeded error code


### Bug Fixes

* **api:** declare organization_mcp_servers_disabled and organization_media_urls_disabled as 403 errors
* **bedrock:** send betas, including those set for the whole client, in the request body
* **client:** raise when middleware sets a header to `None`
* **deps:** require truststore 0.10.5 for TLS fixes on macOS and Windows

  With truststore 0.10.5, threads that share a client do TLS handshakes one at a time.

* **foundry:** don't print the token when the token provider returns the wrong type
* **tools:** keep the agent toolset's file tools in their directories while symlinks change

  `read`, `write`, `edit`, `glob` and `grep` now refuse a path through an absolute symlink, or with control or text-direction characters. Relative symlinks that stay inside `workdir`, or inside one of `allowed_roots`, still work. `write` and `edit` replace a file instead of changing it in place, so it then belongs to the process's user, and the files and directories that `write` creates are private to the user. `resolve_path` is deprecated. The shell of `bash` starts with `PWD` set to `workdir`, and the environment worker no longer lists memory folders inside `workdir` in `allowed_roots`.

* **tools:** keep the installation of skills inside the working directory

  A skill must be a zip archive that unpacks to at most 1 GiB and 10,000 files and directories, and its name must be one file name. The installed files are now readable only by their owner. A `skills` directory that is an absolute symlink, or leads out of the working directory, is refused.

* **tools:** keep the memory tool and the memory sync inside their folders

  Both now refuse absolute symlinks and names with control or text-direction characters, and the errors of the memory tool for existing files and paths outside `/memories` have a new text. The memory tool also raises `ToolError` if its directory cannot be created. Memory files with a backslash in their name now sync.

* **tools:** run ripgrep in the grep tool with a time limit and without the process's environment

  `rg` is stopped after 60 seconds. It gets only the locale, `TZ` and `TMPDIR` from the environment. On Windows, `grep` always uses its built-in search.

* **tools:** run the `bash` tool's shell through the internal process module

  A timeout, a cancellation or a close also stops jobs in a process group of their own. The output loses control characters such as `\r`, and stdout and stderr are capped at 8 MiB each. Relative entries of `PATH` and the loader's variables are dropped. A shell that can't start raises `AnthropicError`. `BashSession.exec` raises `RuntimeError` if `close` is called meanwhile and `ValueError` for a timeout of 0, less or more than 24 days, and its `exit_code` is -1 for a shell that a signal ended. A long output is saved in `TMPDIR` or `/tmp`. `BashSession()` takes other arguments, so use `BashSession.start()`.

* **tools:** use the internal file system module in the glob tool and the browser file policy

  `glob` no longer enters a symlinked directory that a wildcard matches (name it in the pattern or in `path` instead), and leaves out absolute symlinks. A pattern that ends in `**` lists files too on every Python version. `BetaLocalFilePolicy` and `beta_check_upload_path` refuse a path through an absolute symlink, through a symlink from one root into another, or with control or text-direction characters. An upload root must be a directory, and an uploaded file must exist. With `strict_roots=False`, `beta_check_upload_path` now also refuses `..` and a path that reaches a root through a symlink outside it. `BetaLocalFilePolicy` raises `ToolsetConfigError` if `download_dir` is set and it or an upload root can't be resolved, as in a symlink loop.


### Chores

* **api:** remove deprecated beta header values

  Delete `message-batches-2024-09-24`, `prompt-caching-2024-07-31`, `pdfs-2024-09-25`, `token-counting-2024-11-01`, `token-efficient-tools-2025-02-19`, `extended-cache-ttl-2025-04-11`, `cache-diagnosis-2026-04-07` and `ce-user-management-2026-07-13` from your requests. `files-api-2025-04-14` and `skills-2025-10-02` select the beta response shapes, so pass them as strings until you have followed the [Files API](https://platform.claude.com/docs/en/build-with-claude/files#migrate-from-files-api-2025-04-14) and [Skills](https://platform.claude.com/docs/en/build-with-claude/skills-guide#migrate-from-skills-2025-10-02) migration guides.

* **docs:** clarify sandbox, skill and S3 descriptions on Amazon Bedrock
* **docs:** reword the transcripts_storage_required error description
* **internal:** add file system and process modules
* **internal:** remove unreleased code
* **internal:** update the generator's config
* **internal:** use newer TLS and SSH settings in the dev container


### Documentation

* **api:** attaching safeguards storage turns retention on with zero data retention
* improve the documentation of the messages helper methods


### Refactors

* **credentials:** read credential and config files through the internal file system module

  A profile name may now contain any character that a file name may, such as a leading dot, and a credentials or config file may be a symlink to any place. A credentials or config file is now refused if it belongs to another user who is not root, and so is an `active_config` that other users can change. A credentials file that cannot be written raises `CredentialsError`. The errors for a file that cannot be read no longer have an `OSError` as their cause.

## 笔记


