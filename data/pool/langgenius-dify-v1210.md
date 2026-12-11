---
slug: langgenius-dify-v1210
name: 'langgenius/dify: v1.21.0'
builder: langgenius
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
url: https://github.com/langgenius/dify/releases/tag/1.21.0
canonical_url: https://github.com/langgenius/dify/releases/tag/1.21.0
summary: '**Dify 1.21.0 opens your workspace to personal agents, external A2A agents, and tighter Agent
  guardrails.** Connect MCP hosts directly to Dify''s OpenAPI endpoints, export app and Agent logs as
  CSV, and control Chatflow Agent sessions and per-tool call limits. Opt-in deployments can also try **External
  Agents (BYOA)** to orchestrate A2A agents inside workflows.



  [Breaking Changes](#user-content-breaking-changes) · [New Features](#user-content-new-features) · [Improvements](#user-content-improvements)
  · [Security Enhancements & Bug Fixes](#user-content-security-enhancements--bug-fixes) · [Configuration
  and Integration Changes](#user-content-configuration-and-integration-changes) · [Database Migrations](#user-content-database-migrations)
  · [Upgrade Guide](#user-content-upgrade-guide)


  <h2 id="breaking-changes">Breaking Changes</h2>


  > [!WARNING]

  > Review these breaking changes before upgrading to **1.21.0**.

  >

  > * **Fail-closed Agent control-plane authentication (`DIFY_AGENT_API_TOKEN`):** Protected `dify-agent`
  routes (`/runs*`, `/execution-bindings*`, `/home-snapshots*`, `/execution-bindings/files/*`, `/internal/e2b/usage/collect`)
  now reject requests with HTTP `503` when `DIFY_AGENT_API_TOKEN` is unset or blank instead of failing
  open. Configure a matching nonempty secret in both `DIFY_AGENT_API_TOKEN` (`agent_backend`) and `AGENT_BACKEND_API_TOKEN`
  (`api` / `worker`), and override the Docker Compose dev fallback in production. (#48005)

  > * **`flask export-app-messages` removed:** The legacy JSONL.GZ export command is removed and replaced
  by `flask export-app-logs` (Console CSV format, supporting `--app-id` and `--agent-id`). Update any
  operator scripts or runbooks accordingly, and configure 7-day S3 lifecycle rules for `conversation-log-exports/`,
  `workflow-log-exports/`, and `agent-log-exports/`. (#46799)

  > * **MySQL isolation level pinned to `READ COMMITTED`:** When `DB_TYPE=mysql`, SQLAlchemy now enforces
  `isolation_level="READ COMMITTED"` instead of MySQL''s default `REPEATABLE READ` (PostgreSQL, OceanBase,
  and SeekDB are unaffected). Ensure MySQL uses `binlog_format=ROW` (default in MySQL 8.0/8.4) or `MIXED`;
  write transactions fail under `binlog_format=STATEMENT`. (#47817)

  > * **`NEXT_PUBLIC_ENABLE_AGENT_V2_IN_CHATFLOW` removed:** Chatflow now shares `NEXT_PUBLIC_ENABLE_AGENT_V2`
  (`true` by default) with Workflow. Deployments that previously set `NEXT_PUBLIC_ENABLE_AGENT_V2_IN_CHATFLOW=false`
  to disable New Agent only in Chatflow will now have it enabled unless `NEXT_PUBLIC_ENABLE_AGENT_V2`
  is disabled. (#47929)

  > * **Local dev script (`dev/start-worker --env-file`):** `--env-file` is now parsed as dotenv data
  and preserves explicit worker flags instead of sourcing the file as shell syntax. (#47170)


  <h2 id="new-features">New Features</h2>


  ### Open API and MCP


  #### Dify MCP server

  Bring your Dify workspace straight into the personal agents you already use—such as Claude Code, Codex,
  or WorkBuddy. With built-in MCP support enabled out of the box, your agent can discover what your workspace
  offers and operate Dify end to end without custom glue code or manual setup.


  * **Run any app—even slow ones—without dropping connections.** Trigger workflows, chatflows, and agents
  directly from an MCP client, get fast answers immediately, and safely poll or cancel long-running executions
  in the background.

  * **Send local files and pull back generated outputs.** Pass local documents or images into Dify operations
  and download the resulting files directly from JSON-only agent environments.


  #### More management APIs

  Now you can use personal access tokens to manage the full lifecycle of apps, credentials, plugins, datasets,
  and text documents.


  ### Bring your own agent (Opt-in)


  When enabled, your team can connect external **A2A 1.0** agents, verify their capabilities and credentials
  safely, refresh their Agent Cards as remote capabilities evolve, run on-demand tests with full trace
  inspection, and orchestrate them as reliable asynchronous steps inside Workflows and Chatflows.


  Requires the dedicated `worker_external_agents` service; see [Configuration and Integration Changes](#user-content-configuration-and-integration-changes)
  to opt in.


  ### End-User authentication, unified invitations, and workspace polish


  * **Dedicated sign-in and personal tool connections for WebApp users.** Let WebApp end users sign in,
  manage their personal app portal, and authorize their own tool credentials without granting Console
  workspace access (opt-in on Community Edition).

  * **Clearer member invitations and seat tracking.** See pending invitations directly as **Invited**
  rows in the Members table—with expiry, resend, and revoke controls—and reserve seats cleanly until invitees
  accept.

  * **Spot unpublished apps at a glance.** Workflow and Chatflow cards highlight unpublished apps in Studio
  and let you filter by publish status so drafts never get lost.

  * **Native-language emails and actionable errors.** All 19 built-in email types now render in 25 interface
  locales (including right-to-left layouts for Arabic and Persian), and Console error messages translate
  backend error codes into clear, localized guidance.


  ### Tighter Agent controls in Studio and Chatflow


  Build more predictable, maintainable Agents across both standalone apps and Chatflows.


  * **New Agent in Chatflow out of the box.** Add New Agent nodes directly inside Chatflows without enabling
  a separate Chatflow-only feature flag.

  * **Control memory per Chatflow turn.** Use **Continue agent session** on each Chatflow Agent node to
  decide whether the Agent carries conversation history and working files across turns—or starts clean
  on every user message for isolated, repeatable tasks.

  * **Prevent runaway tool loops.** Set a per-run call cap on individual tool operations so a single tool
  can never burn through budget or stall execution. When a tool reaches its limit, the Agent receives
  structured feedback and continues completing the user''s request with its remaining tools.

  * **Organize and find Agents faster.** Group Agents with dedicated workspace tags and filter by tag
  in both the Agents roster and the Workflow Agent picker.

  * **Inspect reasoning and manage knowledge cleanly.** Review persisted model thinking steps alongside
  tool activity in standalone Agent logs, and add or edit Agent knowledge bindings in a cleaner, decoupled
  flow.


  ### Export app and Agent logs as CSV


  Turn production conversations and workflow runs into audit-ready, spreadsheet-safe CSV exports directly
  from Console Logs across **Chatflow, Chatbot, Completion, Workflow, legacy Agent, and New Agent** apps.


  * **Export exactly what you need.** Narrow logs by custom date ranges, status or source, and specific
  end users or accounts, and preview matching counts before starting the export.

  * **Never block your browser.** Large exports run asynchronously in the background with live progress,
  optional email notifications when ready, and 7-day download availability.

  * **Automate exports from the command line.** Operators can generate the same CSV output for any app
  or Agent using `flask export-app-logs`.


  ### Generate editable workflows with Dify App Builder (Alpha, Opt-in)


  Go from a plain-language goal to a working Workflow or Chatflow draft in minutes. Describe what you
  want to automate in Studio, review and approve the proposed plan before anything is generated, watch
  **Dify App Builder** stream an editable draft onto the canvas, and refine or test it directly in place.
  **Dify App Builder is currently in Alpha** and disabled by default (`DIFY_BUILDER_ENABLED=false`).



  <h2 id="improvements">Improvements</h2>


  * **Faster navigation, smoother streaming, and lighter bundles.** Lazy-load Monaco `CodeEditor` out
  of initial public bundles, prefetch navigation hotspots on intent, keep previous list data across pagination
  and filter changes, add optimistic UI updates for high-frequency actions, hydrate app and dataset detail
  layouts on the server, and make workflow graph traversals linear with narrower chat streaming selectors.
  (#47589, #47598, #47601, #47594, #47597, #47599, #47588, #48034)

  * **Faster keyword search and moderation observability.** Avoid unnecessary posting-set conversions
  during keyword search, parallelize hosted moderation batches within a shared deadline, and emit OpenTelemetry
  `dify.moderation` spans when moderation evaluates or rejects requests. (#46887, #47368, #47591, #47821)

  * **Hardened Agent Stub transport.** `dify-agent` introduces a reverse HTTP/2-over-WebSocket + Unix
  domain socket tunnel (`DIFY_AGENT_STUB_CHANNEL_MODE=auto`) between the host control plane and `shellctl`,
  avoiding JWE credential exposure inside sandbox process environments while preserving automatic fallback
  to direct HTTP(S). (#47515)

  * **Consistent self-hosted quota reporting and database compatibility.** Non-Cloud deployments now report
  plan quotas as unlimited directly from `/features`, and PostgreSQL (`15`–`18`) and MySQL (`8.0`, `8.4`
  with `READ COMMITTED`) compatibility is backed by an automated integration test matrix. (#46676, #47817)


  <h2 id="security-enhancements--bug-fixes">Security Enhancements &amp; Bug Fixes</h2>


  * **Fail-closed Agent control-plane authentication (Breaking).** Protected `dify-agent` control-plane
  routes now reject requests with HTTP `503` when `DIFY_AGENT_API_TOKEN` is unset or blank instead of
  failing open. Configure a matching nonempty token on both `agent_backend` and `api`/`worker`. (#48005)

  * **Secret and permission hardening.** Prevent restoring masked secret outputs from workflow logs, redact
  shell environment values from logged Agent backend requests, keep third-party secret fields out of browser
  password autofill, enforce webhook body limits and trigger OAuth permissions, and guard model configuration
  with the `configure-models` permission. (#47770, #47394, #47884, #47806, #47210)

  * **Security dependency updates.** Upgrade `transformers` to `>=5.17.0` (GHSA-x9r9-c232-4q39 / CVE-2026-80047),
  `pyarrow` to `>=26.0.1` (bundled Brotli fix), `dompurify` to `3.5.0`, and Ragas to `0.4.4` (LangChain
  1.x) while excluding the unused vulnerable `diskcache` dependency. (#47801, #48041, #46963)

  * **Workflows and triggers.** Block Chatflow preview when the checklist has errors, preserve Code node
  outputs on colliding renames, serialize concurrent draft initialization, replace stale collaboration
  sessions on reconnect, preserve workflow traces across execution rounds, and prevent canvas crashes
  when importing legacy DSLs. (#48008, #47812, #47178, #47177, #47749, #46761)

  * **Agents, tools, and CLI.** Upgrade Pydantic AI to handle late tool call names, keep exhausted tools
  visible across model turns, preserve multiple-select plugin parameter arrays, reject FIFO file previews
  without blocking, import Swagger 2.0 custom tools without `servers`, and improve `difyctl` SSE backpressure,
  JSON-line output, and UTF-8 download filenames. (#47767, #47476, #46841, #46787, #47552, #47077, #47482,
  #44313)

  * **Workers, tracing, HITL, and knowledge.** Add opt-in `CELERY_BROKER_SOCKET_TIMEOUT` to prevent silent
  Redis publish hangs, register lazily imported dataset tasks in workers, accept empty OTLP success acknowledgments
  for Aliyun tracing verification, honor `ENTERPRISE_INCLUDE_CONTENT` in OTel node parsers, preserve Human
  Input approval links in Markdown emails, and allow anonymous Jina Reader website imports. (#47509, #47585,
  #47027, #47992, #46722, #47837)


  <h2 id="configuration-and-integration-changes">Configuration and Integration Changes</h2>


  ### New, changed, and removed settings


  | Setting | Default / change | Purpose |

  | --- | --- | --- |

  | `DIFY_AGENT_API_TOKEN` / `AGENT_BACKEND_API_TOKEN` | **Required (Breaking)** | Must be set to a matching
  nonempty secret on `agent_backend` and `api`/`worker`; unset or blank tokens now fail closed with HTTP
  `503`. Override the Docker Compose dev fallback in production. (#48005) |

  | `OPENAPI_MCP_ENABLED` | `true` | Serve `POST /openapi/v1/mcp` and file transfers. Related limits:
  `OPENAPI_MCP_RESULT_MAX_CHARS` (`40000`), `RUN_JOB_TTL_SECONDS` (`86400`), and `FILE_TRANSFER_*` (32
  MiB/file, 30 min TTL, 20 live transfers/owner). (#46553, #46847, #46551) |

  | `OPENAPI_RATE_LIMIT_PER_TOKEN` | `500` (was `60`) | Requests per minute allowed per OpenAPI personal
  access token. |

  | `KNOWLEDGE_AGENT_ACCESS_ENABLED` | `true` | Allow personal agents to access Agent Knowledge Bases
  over MCP at `/mcp/knowledge`. Workspace admins can disable per workspace. (#45514) |

  | `NEXT_PUBLIC_ENABLE_AGENT_V2_IN_CHATFLOW` | **Removed** | Chatflow now follows `NEXT_PUBLIC_ENABLE_AGENT_V2`
  (`true` by default). (#47929) |

  | `NEXT_PUBLIC_APP_WEB_URL` | Empty | Public WebApp frontend base URL; empty uses the current frontend
  origin/base path. |

  | `DIFY_AGENT_STUB_CHANNEL_MODE` | `auto` | Agent Stub transport mode: `auto` (prefer `shellctl` reverse
  tunnel with direct HTTP(S) fallback), `tunnel`, or `direct`. (#47515) |

  | `CELERY_BROKER_SOCKET_TIMEOUT` | Unset (example `5`) | Optional socket timeout in seconds for Celery
  Redis broker publishes to avoid multi-minute hangs on dropped connections. (#47509) |

  | `EXTERNAL_AGENTS_ENABLED` / `EXTERNAL_AGENTS_QUEUE` | `false` / `external_agents` | Opt-in External
  Agents (A2A) switch and dedicated Celery queue; enable identically on API, worker, and Beat alongside
  `EXTERNAL_AGENTS_*` timeout/concurrency/file-size settings. (#45918) |

  | `DIFY_BUILDER_ENABLED` / `ENABLE_DIFY_BUILDER_RECONCILER` | `false` | Opt-in Dify App Builder (Alpha)
  switch and periodic reconciler (`DIFY_BUILDER_MAX_ADVANCE_SECONDS=600`, `DIFY_BUILDER_RECONCILE_INTERVAL=5`).
  (#47022) |

  | `CONSOLE_END_USER_AUTH_ENABLED` / `WEBAPP_ACCOUNT_PASSPORT_ENABLED` / `END_USER_AUTH_ALLOW_ANONYMOUS`
  | Edition-dependent | End-user auth, account passport, and guest connection cleanup (`ENABLE_GUEST_CONNECTION_CLEANUP_TASK=false`).
  See `docker/envs/core-services/api-worker.defaults` for per-edition defaults. (#47362) |

  | `ENABLE_EVALUATION` / `EVALUATION_APP_CONCURRENCY_WAIT_TIMEOUT` | `false` / `300` | Opt-in Evaluation
  deployment feature flag and app concurrency wait timeout (seconds). Enterprise / Cloud only. (#47188)
  |


  Three internal settings were removed from `api/configs`: `ASYNC_WORKFLOW_SCHEDULER_GRANULARITY`, `HOSTED_MODERATION_PLUGIN_UNIQUE_IDENTIFIER`,
  and `HOSTED_POOL_CREDITS`.


  For Docker Compose, place shared backend overrides in `envs/core-services/api-worker.env` and Web overrides
  in `envs/core-services/web.env`. Root `docker/.env` takes precedence. Apply changes with `docker compose
  up -d`; a plain restart does not reload environment files.


  ### Reverse proxy, worker queues, and object storage


  * **New OAuth discovery routes:** Forward `/.well-known/oauth-protected-resource` and `/.well-known/oauth-authorization-server`
  to the API service (`api:5001` in Docker Compose) for MCP clients connecting to `/mcp/knowledge`. The
  bundled nginx template already includes these routes; add equivalents to custom nginx, Ingress, or reverse
  proxy configurations. (#45514)

  * **Celery queues and External Agents worker:** Generic default workers now also consume `dify_builder`
  (for Dify App Builder). External Agents are isolated on the new `worker_external_agents` Compose service
  (`--profile external-agents`, `MODE=external_agent_worker`, `prefork` pool, `external_agents` queue)
  and are **not** consumed by the generic worker. Custom `CELERY_QUEUES` / `CELERY_WORKER_QUEUES` lists
  must include `dify_builder` when enabling App Builder. (#47022, #45918)

  * **Log export CLI and S3 lifecycle rules:** `flask export-app-messages` (JSONL.GZ) is removed and replaced
  by `flask export-app-logs` (CSV). For S3-backed deployments, configure 7-day lifecycle expiration rules
  for `conversation-log-exports/`, `workflow-log-exports/`, and `agent-log-exports/` so exported CSV objects
  expire alongside Redis metadata. (#46799)


  <h2 id="database-migrations">Database Migrations</h2>


  Upgrading from **1.20.0** adds **eight migration revisions** (five schema migrations and three merge
  revisions), moving the Alembic head from `f8b6e2c4a901` to `3cf8b601ae72`. Apply the full chain through
  the normal migration runner.


  | Revision | Change |

  | --- | --- |

  | `6b1d2f4e8a90` | Add Knowledge Agent MCP OAuth/personal-token grant tables (`knowledge_agent_*`) and
  `personal_agent_enabled` / `knowledge_agent_grant_id` columns. |

  | `430a56d97885` | Add Dify App Builder tables (`dify_builder_*`) for sessions, commits, snapshots,
  checkpoints, runs, conversation items, materials, writers, and policies. |

  | `998595ace7d2` | Merge App Builder and Knowledge Agent migration branches (merge-only). |

  | `6ef794ace1e2` | Add End User Auth, personal/app/session Connections, and personal WebApp tables,
  plus `accounts.be_end_user_at`, `accounts.first_workspace_created_at`, and `workflow_runs.connection_context`
  (restartable online-aware PostgreSQL migration with initial Builder-origin backfill). |

  | `c3025byoa1124` | Add External Agents (BYOA) tables (`external_agent_*`, `external_workflow_budgets`)
  and normalize null `workflow_agent_node_bindings.external_job_config`. |

  | `3d9a6f1c2b84` | Add `file_transfers` table for OpenAPI MCP file uploads and results. |

  | `7a813c6b9df0` | Merge App Builder and End User Auth migration branches (merge-only). |

  | `3cf8b601ae72` | Merge App Builder and file transfer migration heads (merge-only). |


  Single-stack upgrades require no separate manual backfill command; `6ef794ace1e2` performs the initial
  backfill during the migration. For **rolling upgrades** where legacy writers remain active while the
  schema upgrade runs, execute `flask finalize-builder-origin-backfill --confirm-before-cutover` between
  writer versions after the schema upgrade completes.


  <h2 id="upgrade-guide">Upgrade Guide</h2>


  > [!IMPORTANT]

  > Review [Breaking Changes](#user-content-breaking-changes) before upgrading: configure a matching nonempty
  `DIFY_AGENT_API_TOKEN` (`agent_backend`) and `AGENT_BACKEND_API_TOKEN` (`api` / `worker`), verify MySQL
  uses `binlog_format=ROW` or `MIXED` if `DB_TYPE=mysql`, replace `flask export-app-messages` with `flask
  export-app-logs`, and add the new reverse-proxy OAuth discovery routes and S3 lifecycle prefixes. The
  bundled plugin daemon is updated to **0.6.17-local**.


  ### Prepare the deployment


  1. **Back up data and configuration.** Back up your database, vector-store data, uploaded files, plugin
  daemon storage, Agent workspace storage, deployment secrets, and environment files. Schedule a maintenance
  window for a single-stack upgrade.

  2. **Upgrade the Dify components together.** Use matching `1.21.0` API, worker, Web, Agent Backend,
  and Local sandbox images alongside plugin daemon `0.6.17-local`. Keep `SECRET_KEY`, any configured `PASSWORD_PEPPER`,
  and the Local sandbox authentication token unchanged. If upgrading from a version earlier than 1.20.0,
  also follow the [1.20.0 upgrade guide](https://github.com/langgenius/dify/releases/tag/1.20.0).

  3. **Verify `DIFY_AGENT_API_TOKEN` and `AGENT_BACKEND_API_TOKEN`.** Ensure both variables are set to
  the same nonempty secret. Custom Kubernetes, Helm, or standalone `uvicorn` deployments that previously
  left them unset will fail closed with HTTP `503`. Production Docker Compose deployments should also
  override the dev-only fallback token. (#48005)

  4. **Apply proxy, queue, CLI, and storage updates.** Follow [Configuration and Integration Changes](#user-content-configuration-and-integration-changes)
  to add the `/.well-known/oauth-*` proxy routes, update custom Celery queue lists (`dify_builder` / `external-agents`
  profile if enabled), migrate scripts from `flask export-app-messages` to `flask export-app-logs`, and
  configure S3 lifecycle rules for log-export prefixes.


  ### Docker Compose


  Once the `1.21.0` tag and images are published, stop the deployment gracefully, switch to the release,
  apply configuration updates, and pull and start the updated services:


  ```bash

  cd dify/docker

  docker compose stop -t -1

  git fetch --tags

  git checkout 1.21.0

  # Review DIFY_AGENT_API_TOKEN / AGENT_BACKEND_API_TOKEN and any custom proxy/worker overrides.

  docker compose pull

  docker compose up -d

  ```


  Keep API startup migrations enabled (`MIGRATION_ENABLED=true`), or apply the full migration chain through
  your managed migration process before starting new workers. Use `docker compose up -d` after changing
  environment files; a plain restart does not reload them.


  ### Source deployments


  Use **Python 3.13**, **Node.js 24.24.0 or later in the 24.x line**, and **pnpm 12.25.1**. After stopping
  the services and switching to the release, run the following commands from the repository root:


  ```bash

  uv sync --project api --frozen

  uv run --directory api flask db upgrade

  pnpm install --frozen-lockfile

  ```


  Rebuild Web and restart the API, workers, scheduler, and Agent services from the same release. Update
  the standalone Agent Backend''s locked dependencies if deploying it separately (`uv sync --project dify-agent
  --frozen`). Preserve existing worker subscriptions, add `dify_builder` if enabling Dify App Builder,
  and run a dedicated `external_agent_worker` if enabling External Agents.


  **Full Changelog:** [1.20.0 → 1.21.0](https://github.com/langgenius/dify/compare/1.20.0...1.21.0)'
first_seen: '2026-12-11T11:34:52Z'
last_seen: '2026-12-11T11:34:52Z'
status: pending_filter
sources:
- github
sightings:
- source: github
  url: https://github.com/langgenius/dify/releases/tag/1.21.0
  seen_at: '2026-12-11T11:34:52Z'
  metrics:
    reactions: 0
  kind: news
---

# langgenius/dify: v1.21.0

**Dify 1.21.0 opens your workspace to personal agents, external A2A agents, and tighter Agent guardrails.** Connect MCP hosts directly to Dify's OpenAPI endpoints, export app and Agent logs as CSV, and control Chatflow Agent sessions and per-tool call limits. Opt-in deployments can also try **External Agents (BYOA)** to orchestrate A2A agents inside workflows.


[Breaking Changes](#user-content-breaking-changes) · [New Features](#user-content-new-features) · [Improvements](#user-content-improvements) · [Security Enhancements & Bug Fixes](#user-content-security-enhancements--bug-fixes) · [Configuration and Integration Changes](#user-content-configuration-and-integration-changes) · [Database Migrations](#user-content-database-migrations) · [Upgrade Guide](#user-content-upgrade-guide)

<h2 id="breaking-changes">Breaking Changes</h2>

> [!WARNING]
> Review these breaking changes before upgrading to **1.21.0**.
>
> * **Fail-closed Agent control-plane authentication (`DIFY_AGENT_API_TOKEN`):** Protected `dify-agent` routes (`/runs*`, `/execution-bindings*`, `/home-snapshots*`, `/execution-bindings/files/*`, `/internal/e2b/usage/collect`) now reject requests with HTTP `503` when `DIFY_AGENT_API_TOKEN` is unset or blank instead of failing open. Configure a matching nonempty secret in both `DIFY_AGENT_API_TOKEN` (`agent_backend`) and `AGENT_BACKEND_API_TOKEN` (`api` / `worker`), and override the Docker Compose dev fallback in production. (#48005)
> * **`flask export-app-messages` removed:** The legacy JSONL.GZ export command is removed and replaced by `flask export-app-logs` (Console CSV format, supporting `--app-id` and `--agent-id`). Update any operator scripts or runbooks accordingly, and configure 7-day S3 lifecycle rules for `conversation-log-exports/`, `workflow-log-exports/`, and `agent-log-exports/`. (#46799)
> * **MySQL isolation level pinned to `READ COMMITTED`:** When `DB_TYPE=mysql`, SQLAlchemy now enforces `isolation_level="READ COMMITTED"` instead of MySQL's default `REPEATABLE READ` (PostgreSQL, OceanBase, and SeekDB are unaffected). Ensure MySQL uses `binlog_format=ROW` (default in MySQL 8.0/8.4) or `MIXED`; write transactions fail under `binlog_format=STATEMENT`. (#47817)
> * **`NEXT_PUBLIC_ENABLE_AGENT_V2_IN_CHATFLOW` removed:** Chatflow now shares `NEXT_PUBLIC_ENABLE_AGENT_V2` (`true` by default) with Workflow. Deployments that previously set `NEXT_PUBLIC_ENABLE_AGENT_V2_IN_CHATFLOW=false` to disable New Agent only in Chatflow will now have it enabled unless `NEXT_PUBLIC_ENABLE_AGENT_V2` is disabled. (#47929)
> * **Local dev script (`dev/start-worker --env-file`):** `--env-file` is now parsed as dotenv data and preserves explicit worker flags instead of sourcing the file as shell syntax. (#47170)

<h2 id="new-features">New Features</h2>

### Open API and MCP

#### Dify MCP server
Bring your Dify workspace straight into the personal agents you already use—such as Claude Code, Codex, or WorkBuddy. With built-in MCP support enabled out of the box, your agent can discover what your workspace offers and operate Dify end to end without custom glue code or manual setup.

* **Run any app—even slow ones—without dropping connections.** Trigger workflows, chatflows, and agents directly from an MCP client, get fast answers immediately, and safely poll or cancel long-running executions in the background.
* **Send local files and pull back generated outputs.** Pass local documents or images into Dify operations and download the resulting files directly from JSON-only agent environments.

#### More management APIs
Now you can use personal access tokens to manage the full lifecycle of apps, credentials, plugins, datasets, and text documents.

### Bring your own agent (Opt-in)

When enabled, your team can connect external **A2A 1.0** agents, verify their capabilities and credentials safely, refresh their Agent Cards as remote capabilities evolve, run on-demand tests with full trace inspection, and orchestrate them as reliable asynchronous steps inside Workflows and Chatflows.

Requires the dedicated `worker_external_agents` service; see [Configuration and Integration Changes](#user-content-configuration-and-integration-changes) to opt in.

### End-User authentication, unified invitations, and workspace polish

* **Dedicated sign-in and personal tool connections for WebApp users.** Let WebApp end users sign in, manage their personal app portal, and authorize their own tool credentials without granting Console workspace access (opt-in on Community Edition).
* **Clearer member invitations and seat tracking.** See pending invitations directly as **Invited** rows in the Members table—with expiry, resend, and revoke controls—and reserve seats cleanly until invitees accept.
* **Spot unpublished apps at a glance.** Workflow and Chatflow cards highlight unpublished apps in Studio and let you filter by publish status so drafts never get lost.
* **Native-language emails and actionable errors.** All 19 built-in email types now render in 25 interface locales (including right-to-left layouts for Arabic and Persian), and Console error messages translate backend error codes into clear, localized guidance.

### Tighter Agent controls in Studio and Chatflow

Build more predictable, maintainable Agents across both standalone apps and Chatflows.

* **New Agent in Chatflow out of the box.** Add New Agent nodes directly inside Chatflows without enabling a separate Chatflow-only feature flag.
* **Control memory per Chatflow turn.** Use **Continue agent session** on each Chatflow Agent node to decide whether the Agent carries conversation history and working files across turns—or starts clean on every user message for isolated, repeatable tasks.
* **Prevent runaway tool loops.** Set a per-run call cap on individual tool operations so a single tool can never burn through budget or stall execution. When a tool reaches its limit, the Agent receives structured feedback and continues completing the user's request with its remaining tools.
* **Organize and find Agents faster.** Group Agents with dedicated workspace tags and filter by tag in both the Agents roster and the Workflow Agent picker.
* **Inspect reasoning and manage knowledge cleanly.** Review persisted model thinking steps alongside tool activity in standalone Agent logs, and add or edit Agent knowledge bindings in a cleaner, decoupled flow.

### Export app and Agent logs as CSV

Turn production conversations and workflow runs into audit-ready, spreadsheet-safe CSV exports directly from Console Logs across **Chatflow, Chatbot, Completion, Workflow, legacy Agent, and New Agent** apps.

* **Export exactly what you need.** Narrow logs by custom date ranges, status or source, and specific end users or accounts, and preview matching counts before starting the export.
* **Never block your browser.** Large exports run asynchronously in the background with live progress, optional email notifications when ready, and 7-day download availability.
* **Automate exports from the command line.** Operators can generate the same CSV output for any app or Agent using `flask export-app-logs`.

### Generate editable workflows with Dify App Builder (Alpha, Opt-in)

Go from a plain-language goal to a working Workflow or Chatflow draft in minutes. Describe what you want to automate in Studio, review and approve the proposed plan before anything is generated, watch **Dify App Builder** stream an editable draft onto the canvas, and refine or test it directly in place. **Dify App Builder is currently in Alpha** and disabled by default (`DIFY_BUILDER_ENABLED=false`).


<h2 id="improvements">Improvements</h2>

* **Faster navigation, smoother streaming, and lighter bundles.** Lazy-load Monaco `CodeEditor` out of initial public bundles, prefetch navigation hotspots on intent, keep previous list data across pagination and filter changes, add optimistic UI updates for high-frequency actions, hydrate app and dataset detail layouts on the server, and make workflow graph traversals linear with narrower chat streaming selectors. (#47589, #47598, #47601, #47594, #47597, #47599, #47588, #48034)
* **Faster keyword search and moderation observability.** Avoid unnecessary posting-set conversions during keyword search, parallelize hosted moderation batches within a shared deadline, and emit OpenTelemetry `dify.moderation` spans when moderation evaluates or rejects requests. (#46887, #47368, #47591, #47821)
* **Hardened Agent Stub transport.** `dify-agent` introduces a reverse HTTP/2-over-WebSocket + Unix domain socket tunnel (`DIFY_AGENT_STUB_CHANNEL_MODE=auto`) between the host control plane and `shellctl`, avoiding JWE credential exposure inside sandbox process environments while preserving automatic fallback to direct HTTP(S). (#47515)
* **Consistent self-hosted quota reporting and database compatibility.** Non-Cloud deployments now report plan quotas as unlimited directly from `/features`, and PostgreSQL (`15`–`18`) and MySQL (`8.0`, `8.4` with `READ COMMITTED`) compatibility is backed by an automated integration test matrix. (#46676, #47817)

<h2 id="security-enhancements--bug-fixes">Security Enhancements &amp; Bug Fixes</h2>

* **Fail-closed Agent control-plane authentication (Breaking).** Protected `dify-agent` control-plane routes now reject requests with HTTP `503` when `DIFY_AGENT_API_TOKEN` is unset or blank instead of failing open. Configure a matching nonempty token on both `agent_backend` and `api`/`worker`. (#48005)
* **Secret and permission hardening.** Prevent restoring masked secret outputs from workflow logs, redact shell environment values from logged Agent backend requests, keep third-party secret fields out of browser password autofill, enforce webhook body limits and trigger OAuth permissions, and guard model configuration with the `configure-models` permission. (#47770, #47394, #47884, #47806, #47210)
* **Security dependency updates.** Upgrade `transformers` to `>=5.17.0` (GHSA-x9r9-c232-4q39 / CVE-2026-80047), `pyarrow` to `>=26.0.1` (bundled Brotli fix), `dompurify` to `3.5.0`, and Ragas to `0.4.4` (LangChain 1.x) while excluding the unused vulnerable `diskcache` dependency. (#47801, #48041, #46963)
* **Workflows and triggers.** Block Chatflow preview when the checklist has errors, preserve Code node outputs on colliding renames, serialize concurrent draft initialization, replace stale collaboration sessions on reconnect, preserve workflow traces across execution rounds, and prevent canvas crashes when importing legacy DSLs. (#48008, #47812, #47178, #47177, #47749, #46761)
* **Agents, tools, and CLI.** Upgrade Pydantic AI to handle late tool call names, keep exhausted tools visible across model turns, preserve multiple-select plugin parameter arrays, reject FIFO file previews without blocking, import Swagger 2.0 custom tools without `servers`, and improve `difyctl` SSE backpressure, JSON-line output, and UTF-8 download filenames. (#47767, #47476, #46841, #46787, #47552, #47077, #47482, #44313)
* **Workers, tracing, HITL, and knowledge.** Add opt-in `CELERY_BROKER_SOCKET_TIMEOUT` to prevent silent Redis publish hangs, register lazily imported dataset tasks in workers, accept empty OTLP success acknowledgments for Aliyun tracing verification, honor `ENTERPRISE_INCLUDE_CONTENT` in OTel node parsers, preserve Human Input approval links in Markdown emails, and allow anonymous Jina Reader website imports. (#47509, #47585, #47027, #47992, #46722, #47837)

<h2 id="configuration-and-integration-changes">Configuration and Integration Changes</h2>

### New, changed, and removed settings

| Setting | Default / change | Purpose |
| --- | --- | --- |
| `DIFY_AGENT_API_TOKEN` / `AGENT_BACKEND_API_TOKEN` | **Required (Breaking)** | Must be set to a matching nonempty secret on `agent_backend` and `api`/`worker`; unset or blank tokens now fail closed with HTTP `503`. Override the Docker Compose dev fallback in production. (#48005) |
| `OPENAPI_MCP_ENABLED` | `true` | Serve `POST /openapi/v1/mcp` and file transfers. Related limits: `OPENAPI_MCP_RESULT_MAX_CHARS` (`40000`), `RUN_JOB_TTL_SECONDS` (`86400`), and `FILE_TRANSFER_*` (32 MiB/file, 30 min TTL, 20 live transfers/owner). (#46553, #46847, #46551) |
| `OPENAPI_RATE_LIMIT_PER_TOKEN` | `500` (was `60`) | Requests per minute allowed per OpenAPI personal access token. |
| `KNOWLEDGE_AGENT_ACCESS_ENABLED` | `true` | Allow personal agents to access Agent Knowledge Bases over MCP at `/mcp/knowledge`. Workspace admins can disable per workspace. (#45514) |
| `NEXT_PUBLIC_ENABLE_AGENT_V2_IN_CHATFLOW` | **Removed** | Chatflow now follows `NEXT_PUBLIC_ENABLE_AGENT_V2` (`true` by default). (#47929) |
| `NEXT_PUBLIC_APP_WEB_URL` | Empty | Public WebApp frontend base URL; empty uses the current frontend origin/base path. |
| `DIFY_AGENT_STUB_CHANNEL_MODE` | `auto` | Agent Stub transport mode: `auto` (prefer `shellctl` reverse tunnel with direct HTTP(S) fallback), `tunnel`, or `direct`. (#47515) |
| `CELERY_BROKER_SOCKET_TIMEOUT` | Unset (example `5`) | Optional socket timeout in seconds for Celery Redis broker publishes to avoid multi-minute hangs on dropped connections. (#47509) |
| `EXTERNAL_AGENTS_ENABLED` / `EXTERNAL_AGENTS_QUEUE` | `false` / `external_agents` | Opt-in External Agents (A2A) switch and dedicated Celery queue; enable identically on API, worker, and Beat alongside `EXTERNAL_AGENTS_*` timeout/concurrency/file-size settings. (#45918) |
| `DIFY_BUILDER_ENABLED` / `ENABLE_DIFY_BUILDER_RECONCILER` | `false` | Opt-in Dify App Builder (Alpha) switch and periodic reconciler (`DIFY_BUILDER_MAX_ADVANCE_SECONDS=600`, `DIFY_BUILDER_RECONCILE_INTERVAL=5`). (#47022) |
| `CONSOLE_END_USER_AUTH_ENABLED` / `WEBAPP_ACCOUNT_PASSPORT_ENABLED` / `END_USER_AUTH_ALLOW_ANONYMOUS` | Edition-dependent | End-user auth, account passport, and guest connection cleanup (`ENABLE_GUEST_CONNECTION_CLEANUP_TASK=false`). See `docker/envs/core-services/api-worker.defaults` for per-edition defaults. (#47362) |
| `ENABLE_EVALUATION` / `EVALUATION_APP_CONCURRENCY_WAIT_TIMEOUT` | `false` / `300` | Opt-in Evaluation deployment feature flag and app concurrency wait timeout (seconds). Enterprise / Cloud only. (#47188) |

Three internal settings were removed from `api/configs`: `ASYNC_WORKFLOW_SCHEDULER_GRANULARITY`, `HOSTED_MODERATION_PLUGIN_UNIQUE_IDENTIFIER`, and `HOSTED_POOL_CREDITS`.

For Docker Compose, place shared backend overrides in `envs/core-services/api-worker.env` and Web overrides in `envs/core-services/web.env`. Root `docker/.env` takes precedence. Apply changes with `docker compose up -d`; a plain restart does not reload environment files.

### Reverse proxy, worker queues, and object storage

* **New OAuth discovery routes:** Forward `/.well-known/oauth-protected-resource` and `/.well-known/oauth-authorization-server` to the API service (`api:5001` in Docker Compose) for MCP clients connecting to `/mcp/knowledge`. The bundled nginx template already includes these routes; add equivalents to custom nginx, Ingress, or reverse proxy configurations. (#45514)
* **Celery queues and External Agents worker:** Generic default workers now also consume `dify_builder` (for Dify App Builder). External Agents are isolated on the new `worker_external_agents` Compose service (`--profile external-agents`, `MODE=external_agent_worker`, `prefork` pool, `external_agents` queue) and are **not** consumed by the generic worker. Custom `CELERY_QUEUES` / `CELERY_WORKER_QUEUES` lists must include `dify_builder` when enabling App Builder. (#47022, #45918)
* **Log export CLI and S3 lifecycle rules:** `flask export-app-messages` (JSONL.GZ) is removed and replaced by `flask export-app-logs` (CSV). For S3-backed deployments, configure 7-day lifecycle expiration rules for `conversation-log-exports/`, `workflow-log-exports/`, and `agent-log-exports/` so exported CSV objects expire alongside Redis metadata. (#46799)

<h2 id="database-migrations">Database Migrations</h2>

Upgrading from **1.20.0** adds **eight migration revisions** (five schema migrations and three merge revisions), moving the Alembic head from `f8b6e2c4a901` to `3cf8b601ae72`. Apply the full chain through the normal migration runner.

| Revision | Change |
| --- | --- |
| `6b1d2f4e8a90` | Add Knowledge Agent MCP OAuth/personal-token grant tables (`knowledge_agent_*`) and `personal_agent_enabled` / `knowledge_agent_grant_id` columns. |
| `430a56d97885` | Add Dify App Builder tables (`dify_builder_*`) for sessions, commits, snapshots, checkpoints, runs, conversation items, materials, writers, and policies. |
| `998595ace7d2` | Merge App Builder and Knowledge Agent migration branches (merge-only). |
| `6ef794ace1e2` | Add End User Auth, personal/app/session Connections, and personal WebApp tables, plus `accounts.be_end_user_at`, `accounts.first_workspace_created_at`, and `workflow_runs.connection_context` (restartable online-aware PostgreSQL migration with initial Builder-origin backfill). |
| `c3025byoa1124` | Add External Agents (BYOA) tables (`external_agent_*`, `external_workflow_budgets`) and normalize null `workflow_agent_node_bindings.external_job_config`. |
| `3d9a6f1c2b84` | Add `file_transfers` table for OpenAPI MCP file uploads and results. |
| `7a813c6b9df0` | Merge App Builder and End User Auth migration branches (merge-only). |
| `3cf8b601ae72` | Merge App Builder and file transfer migration heads (merge-only). |

Single-stack upgrades require no separate manual backfill command; `6ef794ace1e2` performs the initial backfill during the migration. For **rolling upgrades** where legacy writers remain active while the schema upgrade runs, execute `flask finalize-builder-origin-backfill --confirm-before-cutover` between writer versions after the schema upgrade completes.

<h2 id="upgrade-guide">Upgrade Guide</h2>

> [!IMPORTANT]
> Review [Breaking Changes](#user-content-breaking-changes) before upgrading: configure a matching nonempty `DIFY_AGENT_API_TOKEN` (`agent_backend`) and `AGENT_BACKEND_API_TOKEN` (`api` / `worker`), verify MySQL uses `binlog_format=ROW` or `MIXED` if `DB_TYPE=mysql`, replace `flask export-app-messages` with `flask export-app-logs`, and add the new reverse-proxy OAuth discovery routes and S3 lifecycle prefixes. The bundled plugin daemon is updated to **0.6.17-local**.

### Prepare the deployment

1. **Back up data and configuration.** Back up your database, vector-store data, uploaded files, plugin daemon storage, Agent workspace storage, deployment secrets, and environment files. Schedule a maintenance window for a single-stack upgrade.
2. **Upgrade the Dify components together.** Use matching `1.21.0` API, worker, Web, Agent Backend, and Local sandbox images alongside plugin daemon `0.6.17-local`. Keep `SECRET_KEY`, any configured `PASSWORD_PEPPER`, and the Local sandbox authentication token unchanged. If upgrading from a version earlier than 1.20.0, also follow the [1.20.0 upgrade guide](https://github.com/langgenius/dify/releases/tag/1.20.0).
3. **Verify `DIFY_AGENT_API_TOKEN` and `AGENT_BACKEND_API_TOKEN`.** Ensure both variables are set to the same nonempty secret. Custom Kubernetes, Helm, or standalone `uvicorn` deployments that previously left them unset will fail closed with HTTP `503`. Production Docker Compose deployments should also override the dev-only fallback token. (#48005)
4. **Apply proxy, queue, CLI, and storage updates.** Follow [Configuration and Integration Changes](#user-content-configuration-and-integration-changes) to add the `/.well-known/oauth-*` proxy routes, update custom Celery queue lists (`dify_builder` / `external-agents` profile if enabled), migrate scripts from `flask export-app-messages` to `flask export-app-logs`, and configure S3 lifecycle rules for log-export prefixes.

### Docker Compose

Once the `1.21.0` tag and images are published, stop the deployment gracefully, switch to the release, apply configuration updates, and pull and start the updated services:

```bash
cd dify/docker
docker compose stop -t -1
git fetch --tags
git checkout 1.21.0
# Review DIFY_AGENT_API_TOKEN / AGENT_BACKEND_API_TOKEN and any custom proxy/worker overrides.
docker compose pull
docker compose up -d
```

Keep API startup migrations enabled (`MIGRATION_ENABLED=true`), or apply the full migration chain through your managed migration process before starting new workers. Use `docker compose up -d` after changing environment files; a plain restart does not reload them.

### Source deployments

Use **Python 3.13**, **Node.js 24.24.0 or later in the 24.x line**, and **pnpm 12.25.1**. After stopping the services and switching to the release, run the following commands from the repository root:

```bash
uv sync --project api --frozen
uv run --directory api flask db upgrade
pnpm install --frozen-lockfile
```

Rebuild Web and restart the API, workers, scheduler, and Agent services from the same release. Update the standalone Agent Backend's locked dependencies if deploying it separately (`uv sync --project dify-agent --frozen`). Preserve existing worker subscriptions, add `dify_builder` if enabling Dify App Builder, and run a dedicated `external_agent_worker` if enabling External Agents.

**Full Changelog:** [1.20.0 → 1.21.0](https://github.com/langgenius/dify/compare/1.20.0...1.21.0)

## 笔记


