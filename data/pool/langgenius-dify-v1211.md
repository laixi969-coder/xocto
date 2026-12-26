---
slug: langgenius-dify-v1211
name: Dify
builder: langgenius
category: AI + 开发
summary_zh: 企业应用开发者在搭建内部 AI 应用时打开 Dify，用语音或文字描述需求，由 Point and Talk 直接改工作流画布，也可从 Claude Code 或 Codex 构建并测试应用，并为每个接入的
  MCP agent 限定可访问范围；最终拿到可运行的工作流，部署时仍需人工确认 worker 升级顺序。
inspiration: 趋势：AI 应用搭建正从拖拽画布转向用自然语言或编码代理直接改工作流，并把 agent 权限收进平台治理。切入：面向有内部系统集成需求的中型企业，从“需求描述到可运行工作流”的交付环节进入，卖部署与权限治理服务，而非再做一个通用搭建器。
summary_en: 'Enterprise app developers open Dify to build internal AI apps: Point and Talk turns spoken
  or typed requests into workflow-canvas edits, apps can also be built and tested from Claude Code or
  Codex, and each connected MCP agent''s access can be scoped. The deliverable is a runnable workflow;
  operators still confirm worker upgrade order during deployment.'
inspiration_en: 'Trend: building AI apps is shifting from drag-and-drop canvases to natural-language or
  coding-agent edits, with agent permissions folded into platform governance. Entry: target mid-size firms
  integrating internal systems, starting at the requirement-to-runnable-workflow handoff and selling deployment
  and permission governance rather than another generic builder.'
priority_review: false
project_type: open_source
industries:
- 软件与信息技术服务
industries_en:
- Software and IT services
jobs:
- 企业应用开发者在搭建内部 AI 应用时，把语音或文字需求转成工作流画布修改并测试交付
- 平台运维人员在滚动部署时按升级顺序处理 Celery worker 与 Redis 内存问题
jobs_en:
- Enterprise app developers turn spoken or typed requirements into workflow-canvas edits and test the
  resulting AI app
- Platform operators follow the worker upgrade order during rolling deployments to handle Celery and Redis
  memory issues
regions: []
regions_en: []
open_source: true
url: https://github.com/langgenius/dify/releases/tag/1.21.1
canonical_url: https://github.com/langgenius/dify/releases/tag/1.21.1
summary: "**Dify 1.21.1 lets you build and test apps from Claude Code or Codex and choose what each connected\
  \ MCP agent can access.** Point and Talk turns a spoken or typed request into edits on your workflow\
  \ canvas. Studio opens faster, and long-running Celery workers get a fix for a Redis memory leak. If\
  \ you run a rolling deployment, review the worker upgrade order before you start.\r\n\r\n[Breaking Changes](#user-content-breaking-changes)\
  \ · [New Features](#user-content-new-features) · [Improvements](#user-content-improvements) · [Security\
  \ Enhancements & Bug Fixes](#user-content-security-enhancements--bug-fixes) · [Configuration & Deployment\
  \ Changes](#user-content-configuration--deployment-changes) · [Database Migrations](#user-content-database-migrations)\
  \ · [Upgrade Guide](#user-content-upgrade-guide)\r\n\r\n<h2 id=\"breaking-changes\">Breaking Changes</h2>\r\
  \n\r\n> [!WARNING]\r\n> **Upgrade workflow resume workers first and roll them back last.** Graphon 0.10.0\
  \ reads older reply checkpoints and writes v4 when a run pauses. Workers on 1.21.0 cannot read v4. Drain\
  \ old consumers before any upgraded component can save a pause. See the [rollout and rollback steps](#user-content-upgrade-guide).\
  \ (#48066)\r\n\r\n* **Custom Web deployments need a new build and start command.** Dify Web now runs\
  \ as a Vite single-page app with React Router v8 and a Hono server. Replace Next.js or vinext launch\
  \ scripts with `pnpm -C web run build` and `pnpm -C web run start`. Keep your `NEXT_PUBLIC_*` settings,\
  \ including `NEXT_PUBLIC_BASE_PATH`. The production server reads `.env*` values literally, so resolve\
  \ `${VAR}` references before deployment. The official Web image handles the new entry point. (#49098)\r\
  \n* **Check clients that consume published runs.** OpenAPI streams for published apps omit node, loop\
  \ and iteration inputs, outputs and token usage, along with annotation replies. `stop.task` returns\
  \ `404` for a missing reply or one owned by another caller. When a workspace invitation grants immediate\
  \ access, `invite_url` can be `null`. (#49074)\r\n* **Review automated imports and node tests.** Serve\
  \ DSL downloads without HTTP content encoding. OpenAPI limits linked DSLs to 10 MiB. For non-Start nodes,\
  \ OpenAPI now rejects unused inputs and `#env.*#` overrides with `400`. Send the user query in `query`.\
  \ Running an unpublished Workflow or Chatflow returns `409 app_not_published`. (#49074, #48160)\r\n\
  * **Remove legacy KnowledgeFS Compose profiles.** Community Edition no longer bundles the unsupported\
  \ KnowledgeFS server, dedicated parser or six workers. Remove `knowledge-fs`, `knowledge-fs-celery`\
  \ and `knowledge-fs-unstructured` from `COMPOSE_PROFILES` and drop `knowledge-fs-unstructured-sandbox.compose.yaml`\
  \ from custom Compose commands. Back up any existing services and plan their transition separately.\
  \ The upgrade leaves their data in place. Standard Knowledge Bases, vector stores and the regular Unstructured\
  \ service remain available. (#49291)\r\n\r\n<h2 id=\"new-features\">New Features</h2>\r\n\r\n### Edit\
  \ your canvas with Point and Talk\r\n\r\nSelect the sparkles icon in a Workflow or Chatflow. Click a\
  \ node or an empty spot to type a request, or hold to speak with a default speech-to-text model configured.\
  \ Ask Dify to rewrite a prompt or connect two steps. Edits appear directly in the draft and support\
  \ Undo. (#48891)\r\n\r\n### Build apps from Claude Code or Codex\r\n\r\nThe [Dify plugin](https://github.com/langgenius/dify/tree/1.21.1/connectors/agent-plugin#install)\
  \ (beta) connects a local Claude Code or Codex session to your self-hosted workspace. Describe a Workflow\
  \ or Chatflow, review the proposed app, test the draft and approve publication when you're ready. Setup\
  \ installs the matching `difyctl` and signs you in through your browser. (#48564, #49134)\r\n\r\n###\
  \ Choose what an MCP client can do\r\n\r\nDify MCP servers now share an OAuth sign-in flow. Open **Account\
  \ → Agent access via MCP** to connect a client to `/openapi/v1/mcp`, review signed-in agents or disconnect\
  \ one. Grant read-only or read-write access to the current workspace or all workspaces you belong to.\
  \ Your own permissions still apply. Operations that can reveal secrets, such as exporting a DSL, require\
  \ read-write access. (#48269)\r\n\r\n### Automate triggers and simplify app setup\r\n\r\n* **Manage\
  \ trigger subscriptions from scripts.** Inspect trigger providers and create, update or delete subscriptions\
  \ through `/openapi/v1`. Manual and API-key subscriptions return an endpoint URL on creation. Complete\
  \ OAuth setup in the Console. (#48684)\r\n* **Show only relevant tool settings.** Tool authors can use\
  \ `show_on` rules to reveal parameters and select options as users make choices in the form. (#43048)\r\
  \n* **Generate an avatar as you type.** New apps and Agents can preview locally generated avatars in\
  \ the browser. Try another variation or choose your own icon to keep it through later edits. (#48685)\r\
  \n\r\n<h2 id=\"improvements\">Improvements</h2>\r\n\r\n* **Open Studio, Agents and published chats sooner.**\
  \ Navigation starts loading page data alongside route code. Studio and Agents can show cached lists\
  \ immediately, and public chats load workflow editor code only when needed. The main stylesheet shrank\
  \ from 315 KB to 192 KB gzipped, and the Docker image ships precompressed assets. (#49201, #49336, #49250,\
  \ #49246, #49238)\r\n* **Keep your place while working.** Forms stay open during refreshes, loading\
  \ placeholders reduce layout shifts, and Logs share filters and export controls across app types. You\
  \ can retry failed loads on model provider, data source and MCP pages. (#49260, #49252, #48538, #49455,\
  \ #49463, #49467)\r\n* **Explore images without leaving the page.** Zoom, copy or download an image\
  \ in the new full-screen viewer. Browse chat attachments and log images with the arrow keys. (#49471)\r\
  \n* **Catch configuration issues before a test run.** Studio points you to the tool missing a connection,\
  \ asks for inputs when testing a single Agent node, and avoids model-switch warnings for untouched settings.\
  \ Agent nodes now accept up to 4,000 characters per referenced text variable and report truncation in\
  \ Console debugging. (#48663, #48399, #47066, #47582)\r\n* **Follow Chatflow answers as they arrive.**\
  \ Loop and Iteration answers stream as they are generated, including after Human Input. Workflows with\
  \ multiple triggers resume from the entry that started the run. (#48066)\r\n* **Connect and test External\
  \ Agents more easily.** A quick guide walks through connection, testing and use in a workflow. Dedicated\
  \ workers use less memory, and busy endpoints can defer polling or cancellation for a short retry without\
  \ waiting through the full scheduling window. (#48266, #48517, #48365, #48400)\r\n\r\n<h2 id=\"security-enhancements--bug-fixes\"\
  >Security Enhancements &amp; Bug Fixes</h2>\r\n\r\n* **Protect saved credentials.** Draft variable lists\
  \ mask secrets across apps, pipelines and snippets. Saving a draft or editing an API key, OAuth client,\
  \ model credential or trigger subscription preserves untouched secrets, even after a refresh. Changing\
  \ an MCP provider URL requires entering its headers again, and device login and MCP consent require\
  \ a browser session. (#48657, #48671, #49481, #49074)\r\n* **Catch Agent tool errors earlier.** The\
  \ editor flags missing actions, required fields and invalid options before preview or publication. Agents\
  \ can correct malformed tool file references within the same run. (#49313, #48415)\r\n* **Manage Human\
  \ Input channels with built-in roles.** Workspace owners and admins can manage contacts and notification\
  \ channels again when external RBAC is disabled and the Human Input interface is enabled. (#47511)\r\
  \n* **Update vulnerable dependencies.** The API now requires `transformers>=5.25.0` and locks 5.27.1\
  \ for CVE-2026-145808 and CVE-2026-80047 (`GHSA-x9r9-c232-4q39`) (#49184). The Agent lock moves to 5.25.0.\
  \ JavaScript updates address advisories in `minimatch`, `cross-spawn`, `ws`, `css-what` and `semver`.\
  \ (#49184, #49155, #48496, #48504, #49034)\r\n* **Keep workers stable.** `hiredis` 3.5.0 fixes a Redis\
  \ RESP3 push notification memory leak affecting Celery workers. A broken Redis pipe while publishing\
  \ an intermediate event no longer prevents a Chatflow from finishing. (#49150, #48481)\r\n* **Preserve\
  \ workflow edits and replies.** Reconnecting no longer loses prompt edits, collaborators can save while\
  \ a preview is running, and late events from a previous run no longer overwrite a newer one. Reopening\
  \ a conversation keeps its latest reply. (#48581, #49067, #49194, #48664)\r\n* **Keep images and files\
  \ attached to results.** Text queries retain images through multimodal reranking, summary-only matches\
  \ can return their bound images, and legacy Agent responses retain tool attachments. Knowledge pipelines\
  \ accept local uploads again. (#45229, #49095, #48729, #48442)\r\n* **Avoid accidental integration changes.**\
  \ Before you delete a trigger subscription, Dify checks how many workflows use it. API key and OAuth\
  \ dialogs discard cancelled edits, plugin installation actions respect workspace policy, and installing\
  \ a plugin from a Marketplace link or GitHub now detects existing installations and updates them instead\
  \ of reinstalling. (#49479, #49469, #49461, #49491)\r\n* **Make integrations more predictable.** Separate\
  \ `difyctl` configuration directories can stay signed in independently. MCP accepts provider IDs containing\
  \ slashes. Older or unversioned DSL imports now explain the version warning. The Service API returns\
  \ `429` on completion rate limits and includes the upload limit in `413` errors. (#48556, #48160, #48480)\r\
  \n\r\n<h2 id=\"configuration--deployment-changes\">Configuration &amp; Deployment Changes</h2>\r\n\r\
  \n### Settings for self-hosted deployments\r\n\r\n| Setting | Default | What to check |\r\n| --- | ---\
  \ | --- |\r\n| `WORKFLOW_POINT_AND_TALK_ENABLED` | `true` | Set to `false` to hide Point and Talk in\
  \ Workflow and Chatflow and disable its dictation and editing endpoints. (#48891) |\r\n| `OAUTH_REFRESH_TOKEN_IDLE_DAYS`\
  \ | `30` | MCP sign-ins expire after this many idle days (1–365). Refreshing a token extends the grant.\
  \ (#48269) |\r\n| `ENABLE_CLEAN_OAUTH_ACCESS_TOKENS_TASK` / `OAUTH_ACCESS_TOKEN_RETENTION_DAYS` | `true`\
  \ / `30` | Periodic cleanup of expired OAuth access tokens and how many days to retain expired records\
  \ before deletion. (#48269) |\r\n| `OAUTH_DYNAMIC_CLIENT_REGISTRATION_ENABLED` | `true` | Turning this\
  \ off also blocks new sign-ins by previously registered dynamic clients. Existing connections continue\
  \ to work. (#48269) |\r\n| `OAUTH_CLIENT_METADATA_ALLOWED_HOSTS` | Empty | Limit client metadata documents\
  \ to a comma-separated list of hosts. Empty allows any HTTPS host. (#48269) |\r\n| `OAUTH_CLIENT_REGISTRATION_RATE_LIMIT_PER_IP_PER_HOUR`\
  \ / `OAUTH_CLIENT_REGISTRATION_RATE_LIMIT_PER_HOUR` | `20` / `400` | Hourly client registration limits\
  \ per IP and across the deployment. (#48269) |\r\n| `DEVICE_FLOW_RATE_LIMIT_PER_IP_PER_HOUR` | `60`\
  \ | The per-IP device login limit is now configurable. (#48269) |\r\n| `EXTERNAL_AGENTS_CONTROL_QUEUE`\
  \ / `EXTERNAL_AGENTS_QUERY_DEFER_SECONDS` | Empty / `2` | Scheduling and maintenance share the execution\
  \ queue unless a separate queue is set. Deferred queries retry after 1–30 seconds. (#48400) |\r\n| `EXTERNAL_AGENTS_MAX_TASKS_PER_CHILD`\
  \ / `EXTERNAL_AGENTS_MAX_MEMORY_PER_CHILD` | `2000` tasks / `1048576` KiB | Dedicated Docker worker\
  \ recycling limits. An existing `MAX_TASKS_PER_CHILD` overrides the task default. Set the memory limit\
  \ to `0` to disable memory-based recycling. (#48365) |\r\n| `S3_CONNECT_TIMEOUT` / `S3_READ_TIMEOUT`\
  \ / `S3_TCP_KEEPALIVE` | `10` s / `15` s / `true` | Tune S3 connection and per-read timeouts for slower\
  \ storage. TCP keepalive is on by default. (#48365) |\r\n| `EMAIL_ENABLED_LOCALES` | Empty | Enable\
  \ all bundled email locales or list selected locales separated by commas. Others fall back to `en-US`.\
  \ (#49270) |\r\n| `WEAVIATE_ENABLE_TOKENIZER_GSE_CH` | `true` | Bundled Weaviate enables the Chinese\
  \ GSE tokenizer and uses `/go/pkg/mod` to locate its dictionaries. (#48680) |\r\n\r\n* **MCP and reverse\
  \ proxies.** OpenAPI MCP sign-in requires `OPENAPI_ENABLED`, `ENABLE_OAUTH_BEARER` and `OPENAPI_MCP_ENABLED`,\
  \ all enabled by default. Route `/openapi/` and the `/.well-known/oauth-protected-resource` and `/.well-known/oauth-authorization-server`\
  \ prefixes, including subpaths, to the API. Bundled nginx already does this. (#48269)\r\n* **Tencent\
  \ VectorDB.** The API lockfile now includes `ujson` 6.0.0 for the Tencent VectorDB client, with stricter\
  \ UTF-8 validation for JSON byte input. (#49393)\r\n* **Custom worker queues.** Community workers drop\
  \ `knowledge_fs_lifecycle` from the default list. Review explicit lists separately. For External Agents,\
  \ configure the same queue names on the API, Beat and dedicated workers. If splitting queues, keep consumers\
  \ on both. The dedicated entry point rejects unrelated or empty `CELERY_WORKER_QUEUES` entries. (#49291,\
  \ #48400)\r\n* **Compose overrides.** Use `docker/envs/core-services/api.env` for API settings, `api-worker.env`\
  \ for shared backend settings and `web.env` for Web settings. Root `docker/.env` takes precedence. Remove\
  \ unused `NEXT_TELEMETRY_DISABLED` overrides. (#49098)\r\n\r\n<h2 id=\"database-migrations\">Database\
  \ Migrations</h2>\r\n\r\nUpgrading from **1.21.0** advances the single Alembic head from `b7e4c9a21f58`\
  \ to `f4073687493a`. Apply all six revisions, including the merge revisions, on every Community Edition\
  \ installation.\r\n\r\n| Revision | Change |\r\n| --- | --- |\r\n| `a84d72e9c61f` | Adds a nullable\
  \ `dify_setups.deployment_credential_key_ref`. The migration stores no key material. (#47511) |\r\n\
  | `2cd40543c8bb` / `32c815abdc86` | Merge the credential branch with the App Builder and `difyctl` token\
  \ histories. (#47511) |\r\n| `e83cd0fb4f5c` | Allows `oauth_grants.tenant_id` to be null for grants\
  \ covering all of an account's workspaces. (#48269) |\r\n| `0e655babba65` | Fills missing expiry dates\
  \ for active OAuth grants from the latest refresh-token expiry, falling back to the access-token expiry\
  \ or the migration time if neither exists. (#48269) |\r\n| `f4073687493a` | Merges the credential and\
  \ OAuth branches into one head. (#47511) |\r\n\r\n**No separate CE backfill is required.** Community\
  \ workspaces use their own keys for notification channels. Only migrated installations using centrally\
  \ managed IM credentials need `flask provision-deployment-credential-key` after the schema upgrade.\
  \ OAuth expiry backfill runs inside the migration. Clients with expired grants may need to sign in again.\r\
  \n\r\n> [!WARNING]\r\n> Downgrading `e83cd0fb4f5c` deletes all-workspace grants and their access tokens.\
  \ Affected agents must sign in again. Downgrading `0e655babba65` clears OAuth grant expiry dates. (#48269)\r\
  \n\r\n<h2 id=\"upgrade-guide\">Upgrade Guide</h2>\r\n\r\n> [!IMPORTANT]\r\n> Back up the database, vector\
  \ data, uploaded files, plugin and Agent storage, keys and environment files. Preserve `SECRET_KEY`,\
  \ any `PASSWORD_PEPPER` and existing Agent and sandbox authentication tokens. Review [Breaking Changes](#user-content-breaking-changes)\
  \ before starting. Use matching **1.21.1** components with plugin daemon **0.6.17-local**. If upgrading\
  \ from a release before 1.21.0, follow the [1.21.0 upgrade guide](https://github.com/langgenius/dify/releases/tag/1.21.0)\
  \ first.\r\n\r\n### Plan the worker cutover\r\n\r\nFor a single stack, pause new traffic and scheduled\
  \ work, drain active and reserved jobs, and stop the old services before starting the new release. Keep\
  \ submissions paused until migrations finish and upgraded workers are ready.\r\n\r\nFor a **rolling\
  \ upgrade**, drain every old consumer of `workflow_based_app_execution` and any legacy `resume_workflow_execution`\
  \ tasks on the default queue. Bring up upgraded resume workers before the API, Builder (`dify_builder`)\
  \ and trigger workers (`workflow` or the split workflow queues) can write v4 checkpoints. A legacy pause\
  \ without a reply checkpoint can replay earlier text once. (#48066)\r\n\r\nFor **rollback**, keep upgraded\
  \ resume consumers running while reverting the API, Builder and trigger workers. Suspend new workflow\
  \ submissions, drain queued and active runs, and let every run using v4 finish, including runs that\
  \ pause again. Only then drain and revert the resume workers. Separate shared pools or suspend their\
  \ trigger and Builder work during the transition. (#48066)\r\n\r\n### Docker Compose\r\n\r\nFrom the\
  \ repository root, use Docker Compose v2.35.0 or later. Keep the same project and active profiles for\
  \ the stop step. After switching tags, apply the [configuration changes](#user-content-configuration--deployment-changes)\
  \ before pulling images.\r\n\r\n```bash\r\ncd docker\r\ndocker compose stop -t -1\r\ngit fetch origin\
  \ tag 1.21.1\r\ngit checkout 1.21.1\r\n# Update local environment files, profiles and proxy overrides\
  \ here.\r\ndocker compose config -q\r\ndocker compose pull\r\ndocker compose run --rm -e MODE=migration\
  \ -e MIGRATION_ENABLED=true api\r\n# Continue only after the migration succeeds.\r\ndocker compose up\
  \ -d\r\ndocker compose exec api flask db current\r\n```\r\n\r\nThe one-off migration uses the API image's\
  \ `flask upgrade-db` entry point. Keep `MIGRATION_ENABLED=true` for normal startup checks. If your deployment\
  \ runs migrations separately, use that process in place of the one-off command. Recreate services with\
  \ `docker compose up -d` so environment changes take effect.\r\n\r\n### Source Code\r\n\r\nUse **Python\
  \ 3.13**, **Node.js 24.24.0 or later in the 24.x line** and **pnpm 12.29.0**. With the old services\
  \ stopped and the database and Redis available, run these commands from the repository root.\r\n\r\n\
  ```bash\r\ngit fetch origin tag 1.21.1\r\ngit checkout 1.21.1\r\nuv sync --project api --frozen\r\n\
  uv run --directory api --frozen flask db upgrade\r\nuv run --directory api --frozen flask db current\r\
  \n# For a separately deployed Agent Backend\r\nuv sync --project dify-agent --frozen --extra server\r\
  \npnpm install --frozen-lockfile\r\npnpm -C web run build\r\n```\r\n\r\nStart the Web service with `pnpm\
  \ -C web run start`, which runs `web/dist/server/index.mjs`. Use the same release for the API, workers,\
  \ scheduler and Agent services, following the worker order above.\r\n\r\n**Verify the upgrade** before\
  \ reopening traffic. Confirm the database reports `f4073687493a`, open Studio and a published app, and\
  \ test a workflow that pauses and resumes. If you use MCP, check discovery and sign-in through your\
  \ public URL."
first_seen: '2026-12-26T02:21:08Z'
last_seen: '2026-12-26T02:21:08Z'
status: queued
sources:
- github
sightings:
- source: github
  url: https://github.com/langgenius/dify/releases/tag/1.21.1
  seen_at: '2026-12-26T02:21:08Z'
  metrics:
    reactions: 0
  kind: news
---

# Dify

**Dify 1.21.1 lets you build and test apps from Claude Code or Codex and choose what each connected MCP agent can access.** Point and Talk turns a spoken or typed request into edits on your workflow canvas. Studio opens faster, and long-running Celery workers get a fix for a Redis memory leak. If you run a rolling deployment, review the worker upgrade order before you start.

[Breaking Changes](#user-content-breaking-changes) · [New Features](#user-content-new-features) · [Improvements](#user-content-improvements) · [Security Enhancements & Bug Fixes](#user-content-security-enhancements--bug-fixes) · [Configuration & Deployment Changes](#user-content-configuration--deployment-changes) · [Database Migrations](#user-content-database-migrations) · [Upgrade Guide](#user-content-upgrade-guide)

<h2 id="breaking-changes">Breaking Changes</h2>

> [!WARNING]
> **Upgrade workflow resume workers first and roll them back last.** Graphon 0.10.0 reads older reply checkpoints and writes v4 when a run pauses. Workers on 1.21.0 cannot read v4. Drain old consumers before any upgraded component can save a pause. See the [rollout and rollback steps](#user-content-upgrade-guide). (#48066)

* **Custom Web deployments need a new build and start command.** Dify Web now runs as a Vite single-page app with React Router v8 and a Hono server. Replace Next.js or vinext launch scripts with `pnpm -C web run build` and `pnpm -C web run start`. Keep your `NEXT_PUBLIC_*` settings, including `NEXT_PUBLIC_BASE_PATH`. The production server reads `.env*` values literally, so resolve `${VAR}` references before deployment. The official Web image handles the new entry point. (#49098)
* **Check clients that consume published runs.** OpenAPI streams for published apps omit node, loop and iteration inputs, outputs and token usage, along with annotation replies. `stop.task` returns `404` for a missing reply or one owned by another caller. When a workspace invitation grants immediate access, `invite_url` can be `null`. (#49074)
* **Review automated imports and node tests.** Serve DSL downloads without HTTP content encoding. OpenAPI limits linked DSLs to 10 MiB. For non-Start nodes, OpenAPI now rejects unused inputs and `#env.*#` overrides with `400`. Send the user query in `query`. Running an unpublished Workflow or Chatflow returns `409 app_not_published`. (#49074, #48160)
* **Remove legacy KnowledgeFS Compose profiles.** Community Edition no longer bundles the unsupported KnowledgeFS server, dedicated parser or six workers. Remove `knowledge-fs`, `knowledge-fs-celery` and `knowledge-fs-unstructured` from `COMPOSE_PROFILES` and drop `knowledge-fs-unstructured-sandbox.compose.yaml` from custom Compose commands. Back up any existing services and plan their transition separately. The upgrade leaves their data in place. Standard Knowledge Bases, vector stores and the regular Unstructured service remain available. (#49291)

<h2 id="new-features">New Features</h2>

### Edit your canvas with Point and Talk

Select the sparkles icon in a Workflow or Chatflow. Click a node or an empty spot to type a request, or hold to speak with a default speech-to-text model configured. Ask Dify to rewrite a prompt or connect two steps. Edits appear directly in the draft and support Undo. (#48891)

### Build apps from Claude Code or Codex

The [Dify plugin](https://github.com/langgenius/dify/tree/1.21.1/connectors/agent-plugin#install) (beta) connects a local Claude Code or Codex session to your self-hosted workspace. Describe a Workflow or Chatflow, review the proposed app, test the draft and approve publication when you're ready. Setup installs the matching `difyctl` and signs you in through your browser. (#48564, #49134)

### Choose what an MCP client can do

Dify MCP servers now share an OAuth sign-in flow. Open **Account → Agent access via MCP** to connect a client to `/openapi/v1/mcp`, review signed-in agents or disconnect one. Grant read-only or read-write access to the current workspace or all workspaces you belong to. Your own permissions still apply. Operations that can reveal secrets, such as exporting a DSL, require read-write access. (#48269)

### Automate triggers and simplify app setup

* **Manage trigger subscriptions from scripts.** Inspect trigger providers and create, update or delete subscriptions through `/openapi/v1`. Manual and API-key subscriptions return an endpoint URL on creation. Complete OAuth setup in the Console. (#48684)
* **Show only relevant tool settings.** Tool authors can use `show_on` rules to reveal parameters and select options as users make choices in the form. (#43048)
* **Generate an avatar as you type.** New apps and Agents can preview locally generated avatars in the browser. Try another variation or choose your own icon to keep it through later edits. (#48685)

<h2 id="improvements">Improvements</h2>

* **Open Studio, Agents and published chats sooner.** Navigation starts loading page data alongside route code. Studio and Agents can show cached lists immediately, and public chats load workflow editor code only when needed. The main stylesheet shrank from 315 KB to 192 KB gzipped, and the Docker image ships precompressed assets. (#49201, #49336, #49250, #49246, #49238)
* **Keep your place while working.** Forms stay open during refreshes, loading placeholders reduce layout shifts, and Logs share filters and export controls across app types. You can retry failed loads on model provider, data source and MCP pages. (#49260, #49252, #48538, #49455, #49463, #49467)
* **Explore images without leaving the page.** Zoom, copy or download an image in the new full-screen viewer. Browse chat attachments and log images with the arrow keys. (#49471)
* **Catch configuration issues before a test run.** Studio points you to the tool missing a connection, asks for inputs when testing a single Agent node, and avoids model-switch warnings for untouched settings. Agent nodes now accept up to 4,000 characters per referenced text variable and report truncation in Console debugging. (#48663, #48399, #47066, #47582)
* **Follow Chatflow answers as they arrive.** Loop and Iteration answers stream as they are generated, including after Human Input. Workflows with multiple triggers resume from the entry that started the run. (#48066)
* **Connect and test External Agents more easily.** A quick guide walks through connection, testing and use in a workflow. Dedicated workers use less memory, and busy endpoints can defer polling or cancellation for a short retry without waiting through the full scheduling window. (#48266, #48517, #48365, #48400)

<h2 id="security-enhancements--bug-fixes">Security Enhancements &amp; Bug Fixes</h2>

* **Protect saved credentials.** Draft variable lists mask secrets across apps, pipelines and snippets. Saving a draft or editing an API key, OAuth client, model credential or trigger subscription preserves untouched secrets, even after a refresh. Changing an MCP provider URL requires entering its headers again, and device login and MCP consent require a browser session. (#48657, #48671, #49481, #49074)
* **Catch Agent tool errors earlier.** The editor flags missing actions, required fields and invalid options before preview or publication. Agents can correct malformed tool file references within the same run. (#49313, #48415)
* **Manage Human Input channels with built-in roles.** Workspace owners and admins can manage contacts and notification channels again when external RBAC is disabled and the Human Input interface is enabled. (#47511)
* **Update vulnerable dependencies.** The API now requires `transformers>=5.25.0` and locks 5.27.1 for CVE-2026-145808 and CVE-2026-80047 (`GHSA-x9r9-c232-4q39`) (#49184). The Agent lock moves to 5.25.0. JavaScript updates address advisories in `minimatch`, `cross-spawn`, `ws`, `css-what` and `semver`. (#49184, #49155, #48496, #48504, #49034)
* **Keep workers stable.** `hiredis` 3.5.0 fixes a Redis RESP3 push notification memory leak affecting Celery workers. A broken Redis pipe while publishing an intermediate event no longer prevents a Chatflow from finishing. (#49150, #48481)
* **Preserve workflow edits and replies.** Reconnecting no longer loses prompt edits, collaborators can save while a preview is running, and late events from a previous run no longer overwrite a newer one. Reopening a conversation keeps its latest reply. (#48581, #49067, #49194, #48664)
* **Keep images and files attached to results.** Text queries retain images through multimodal reranking, summary-only matches can return their bound images, and legacy Agent responses retain tool attachments. Knowledge pipelines accept local uploads again. (#45229, #49095, #48729, #48442)
* **Avoid accidental integration changes.** Before you delete a trigger subscription, Dify checks how many workflows use it. API key and OAuth dialogs discard cancelled edits, plugin installation actions respect workspace policy, and installing a plugin from a Marketplace link or GitHub now detects existing installations and updates them instead of reinstalling. (#49479, #49469, #49461, #49491)
* **Make integrations more predictable.** Separate `difyctl` configuration directories can stay signed in independently. MCP accepts provider IDs containing slashes. Older or unversioned DSL imports now explain the version warning. The Service API returns `429` on completion rate limits and includes the upload limit in `413` errors. (#48556, #48160, #48480)

<h2 id="configuration--deployment-changes">Configuration &amp; Deployment Changes</h2>

### Settings for self-hosted deployments

| Setting | Default | What to check |
| --- | --- | --- |
| `WORKFLOW_POINT_AND_TALK_ENABLED` | `true` | Set to `false` to hide Point and Talk in Workflow and Chatflow and disable its dictation and editing endpoints. (#48891) |
| `OAUTH_REFRESH_TOKEN_IDLE_DAYS` | `30` | MCP sign-ins expire after this many idle days (1–365). Refreshing a token extends the grant. (#48269) |
| `ENABLE_CLEAN_OAUTH_ACCESS_TOKENS_TASK` / `OAUTH_ACCESS_TOKEN_RETENTION_DAYS` | `true` / `30` | Periodic cleanup of expired OAuth access tokens and how many days to retain expired records before deletion. (#48269) |
| `OAUTH_DYNAMIC_CLIENT_REGISTRATION_ENABLED` | `true` | Turning this off also blocks new sign-ins by previously registered dynamic clients. Existing connections continue to work. (#48269) |
| `OAUTH_CLIENT_METADATA_ALLOWED_HOSTS` | Empty | Limit client metadata documents to a comma-separated list of hosts. Empty allows any HTTPS host. (#48269) |
| `OAUTH_CLIENT_REGISTRATION_RATE_LIMIT_PER_IP_PER_HOUR` / `OAUTH_CLIENT_REGISTRATION_RATE_LIMIT_PER_HOUR` | `20` / `400` | Hourly client registration limits per IP and across the deployment. (#48269) |
| `DEVICE_FLOW_RATE_LIMIT_PER_IP_PER_HOUR` | `60` | The per-IP device login limit is now configurable. (#48269) |
| `EXTERNAL_AGENTS_CONTROL_QUEUE` / `EXTERNAL_AGENTS_QUERY_DEFER_SECONDS` | Empty / `2` | Scheduling and maintenance share the execution queue unless a separate queue is set. Deferred queries retry after 1–30 seconds. (#48400) |
| `EXTERNAL_AGENTS_MAX_TASKS_PER_CHILD` / `EXTERNAL_AGENTS_MAX_MEMORY_PER_CHILD` | `2000` tasks / `1048576` KiB | Dedicated Docker worker recycling limits. An existing `MAX_TASKS_PER_CHILD` overrides the task default. Set the memory limit to `0` to disable memory-based recycling. (#48365) |
| `S3_CONNECT_TIMEOUT` / `S3_READ_TIMEOUT` / `S3_TCP_KEEPALIVE` | `10` s / `15` s / `true` | Tune S3 connection and per-read timeouts for slower storage. TCP keepalive is on by default. (#48365) |
| `EMAIL_ENABLED_LOCALES` | Empty | Enable all bundled email locales or list selected locales separated by commas. Others fall back to `en-US`. (#49270) |
| `WEAVIATE_ENABLE_TOKENIZER_GSE_CH` | `true` | Bundled Weaviate enables the Chinese GSE tokenizer and uses `/go/pkg/mod` to locate its dictionaries. (#48680) |

* **MCP and reverse proxies.** OpenAPI MCP sign-in requires `OPENAPI_ENABLED`, `ENABLE_OAUTH_BEARER` and `OPENAPI_MCP_ENABLED`, all enabled by default. Route `/openapi/` and the `/.well-known/oauth-protected-resource` and `/.well-known/oauth-authorization-server` prefixes, including subpaths, to the API. Bundled nginx already does this. (#48269)
* **Tencent VectorDB.** The API lockfile now includes `ujson` 6.0.0 for the Tencent VectorDB client, with stricter UTF-8 validation for JSON byte input. (#49393)
* **Custom worker queues.** Community workers drop `knowledge_fs_lifecycle` from the default list. Review explicit lists separately. For External Agents, configure the same queue names on the API, Beat and dedicated workers. If splitting queues, keep consumers on both. The dedicated entry point rejects unrelated or empty `CELERY_WORKER_QUEUES` entries. (#49291, #48400)
* **Compose overrides.** Use `docker/envs/core-services/api.env` for API settings, `api-worker.env` for shared backend settings and `web.env` for Web settings. Root `docker/.env` takes precedence. Remove unused `NEXT_TELEMETRY_DISABLED` overrides. (#49098)

<h2 id="database-migrations">Database Migrations</h2>

Upgrading from **1.21.0** advances the single Alembic head from `b7e4c9a21f58` to `f4073687493a`. Apply all six revisions, including the merge revisions, on every Community Edition installation.

| Revision | Change |
| --- | --- |
| `a84d72e9c61f` | Adds a nullable `dify_setups.deployment_credential_key_ref`. The migration stores no key material. (#47511) |
| `2cd40543c8bb` / `32c815abdc86` | Merge the credential branch with the App Builder and `difyctl` token histories. (#47511) |
| `e83cd0fb4f5c` | Allows `oauth_grants.tenant_id` to be null for grants covering all of an account's workspaces. (#48269) |
| `0e655babba65` | Fills missing expiry dates for active OAuth grants from the latest refresh-token expiry, falling back to the access-token expiry or the migration time if neither exists. (#48269) |
| `f4073687493a` | Merges the credential and OAuth branches into one head. (#47511) |

**No separate CE backfill is required.** Community workspaces use their own keys for notification channels. Only migrated installations using centrally managed IM credentials need `flask provision-deployment-credential-key` after the schema upgrade. OAuth expiry backfill runs inside the migration. Clients with expired grants may need to sign in again.

> [!WARNING]
> Downgrading `e83cd0fb4f5c` deletes all-workspace grants and their access tokens. Affected agents must sign in again. Downgrading `0e655babba65` clears OAuth grant expiry dates. (#48269)

<h2 id="upgrade-guide">Upgrade Guide</h2>

> [!IMPORTANT]
> Back up the database, vector data, uploaded files, plugin and Agent storage, keys and environment files. Preserve `SECRET_KEY`, any `PASSWORD_PEPPER` and existing Agent and sandbox authentication tokens. Review [Breaking Changes](#user-content-breaking-changes) before starting. Use matching **1.21.1** components with plugin daemon **0.6.17-local**. If upgrading from a release before 1.21.0, follow the [1.21.0 upgrade guide](https://github.com/langgenius/dify/releases/tag/1.21.0) first.

### Plan the worker cutover

For a single stack, pause new traffic and scheduled work, drain active and reserved jobs, and stop the old services before starting the new release. Keep submissions paused until migrations finish and upgraded workers are ready.

For a **rolling upgrade**, drain every old consumer of `workflow_based_app_execution` and any legacy `resume_workflow_execution` tasks on the default queue. Bring up upgraded resume workers before the API, Builder (`dify_builder`) and trigger workers (`workflow` or the split workflow queues) can write v4 checkpoints. A legacy pause without a reply checkpoint can replay earlier text once. (#48066)

For **rollback**, keep upgraded resume consumers running while reverting the API, Builder and trigger workers. Suspend new workflow submissions, drain queued and active runs, and let every run using v4 finish, including runs that pause again. Only then drain and revert the resume workers. Separate shared pools or suspend their trigger and Builder work during the transition. (#48066)

### Docker Compose

From the repository root, use Docker Compose v2.35.0 or later. Keep the same project and active profiles for the stop step. After switching tags, apply the [configuration changes](#user-content-configuration--deployment-changes) before pulling images.

```bash
cd docker
docker compose stop -t -1
git fetch origin tag 1.21.1
git checkout 1.21.1
# Update local environment files, profiles and proxy overrides here.
docker compose config -q
docker compose pull
docker compose run --rm -e MODE=migration -e MIGRATION_ENABLED=true api
# Continue only after the migration succeeds.
docker compose up -d
docker compose exec api flask db current
```

The one-off migration uses the API image's `flask upgrade-db` entry point. Keep `MIGRATION_ENABLED=true` for normal startup checks. If your deployment runs migrations separately, use that process in place of the one-off command. Recreate services with `docker compose up -d` so environment changes take effect.

### Source Code

Use **Python 3.13**, **Node.js 24.24.0 or later in the 24.x line** and **pnpm 12.29.0**. With the old services stopped and the database and Redis available, run these commands from the repository root.

```bash
git fetch origin tag 1.21.1
git checkout 1.21.1
uv sync --project api --frozen
uv run --directory api --frozen flask db upgrade
uv run --directory api --frozen flask db current
# For a separately deployed Agent Backend
uv sync --project dify-agent --frozen --extra server
pnpm install --frozen-lockfile
pnpm -C web run build
```

Start the Web service with `pnpm -C web run start`, which runs `web/dist/server/index.mjs`. Use the same release for the API, workers, scheduler and Agent services, following the worker order above.

**Verify the upgrade** before reopening traffic. Confirm the database reports `f4073687493a`, open Studio and a published app, and test a workflow that pauses and resumes. If you use MCP, check discovery and sign-in through your public URL.

## 笔记


