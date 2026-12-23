---
slug: mistralai-client-python-python-v3140-2026-12-22-121608
name: 'mistralai/client-python: python - v3.14.0 - 2026-12-22 12:16:08'
builder: mistralai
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
url: https://github.com/mistralai/client-python/releases/tag/v3.14.0
canonical_url: https://github.com/mistralai/client-python/releases/tag/v3.14.0
summary: '### API changes

  #### Beta API changes


  - Removed beta operations: `sdk.beta.observability.evaluations.runs.compare()`.

  - Changed field `request` in `sdk.beta.observability.evaluations.runs.compute_statistics()` and `sdk.beta.observability.evaluations.records.search()`.

  - Changed field `error` in `sdk.beta.context.search_indexes.create()`.


  #### Added operations


  Stable:


  - `sdk.audio.sessions.delete()`

  - `sdk.workflows.runs.stream_run_history()`


  Beta:


  - `sdk.beta.context.search_indexes.delete_documents_by_filter()`

  - `sdk.beta.context.search_indexes.update_document()`

  - `sdk.beta.billing.get_my_spending_limits()`

  - `sdk.beta.api_keys.self_revoke()`


  #### Schema changes


  - Added request enum value `app` in `sdk.beta.service_accounts.list()`.

  - Added response enum value `app` across beta service accounts (6 operations).

  - Added response enum value `deactivated_by_mistral` across beta triggers (5 operations).

  - Changed request field `request` in `sdk.beta.triggers.create()` and `sdk.beta.observability.evaluations.runs.search()`.

  - Added response field `histogram` in `sdk.beta.observability.evaluations.runs.compute_statistics()`,
  `sdk.beta.observability.evaluations.records.search()`, `sdk.beta.observability.evaluations.runs.get_statistics()`,
  and `sdk.beta.observability.evaluations.records.get()`.

  - Changed field `error` across workflows executions, workflows events, events, beta libraries accesses,
  beta context search indexes, workflows, workflows runs, workflows deployments (21 operations).

  - Added request enum value `group` in `sdk.beta.libraries.accesses.update_or_create()` and `sdk.beta.libraries.accesses.delete()`.

  - Changed response field `results[]` in `sdk.beta.observability.evaluations.runs.search()` and `sdk.beta.observability.evaluations.runs.search_all()`.

  - Changed request field `evaluation_run_filter_input` in `sdk.beta.observability.evaluations.runs.search_all()`.

  - Changed response field `response` in `sdk.beta.observability.evaluations.runs.get()`, `sdk.beta.billing.get_budget()`,
  `sdk.workflows.deployments.create_deployment()`, and `sdk.workflows.deployments.update_deployment()`.

  - Changed response field `run` in `sdk.beta.observability.evaluations.optimizations.list_trials()`.

  - Changed response variant `http` in `sdk.beta.connectors.update()`.

  - Changed request field `matches[]` in `sdk.beta.context.search_indexes.search()`.

  - Changed response field `provider` in `sdk.beta.webhooks.list()`, `sdk.beta.webhooks.create()`, and
  `sdk.beta.webhooks.get()`.

  - Changed request field `provider` in `sdk.beta.webhooks.create()`.

  - Changed request field `tools[]` in `sdk.audio.sessions.update()`.

  - Changed request field `spec` in `sdk.workflows.deployments.create_deployment()` and `sdk.workflows.deployments.update_deployment()`.


  ### Changes

  Based on:

  - OpenAPI Doc

  - Speakeasy CLI 1.807.0 (2.956.1) https://github.com/speakeasy-api/speakeasy

  ### Generated

  - [python v3.14.0] .

  ### Releases

  - [PyPI v3.14.0] https://pypi.org/project/mistralai/3.14.0 - .'
first_seen: '2026-12-23T02:21:15Z'
last_seen: '2026-12-23T02:21:15Z'
status: pending_filter
sources:
- github
sightings:
- source: github
  url: https://github.com/mistralai/client-python/releases/tag/v3.14.0
  seen_at: '2026-12-23T02:21:15Z'
  metrics:
    reactions: 0
  kind: news
---

# mistralai/client-python: python - v3.14.0 - 2026-12-22 12:16:08

### API changes
#### Beta API changes

- Removed beta operations: `sdk.beta.observability.evaluations.runs.compare()`.
- Changed field `request` in `sdk.beta.observability.evaluations.runs.compute_statistics()` and `sdk.beta.observability.evaluations.records.search()`.
- Changed field `error` in `sdk.beta.context.search_indexes.create()`.

#### Added operations

Stable:

- `sdk.audio.sessions.delete()`
- `sdk.workflows.runs.stream_run_history()`

Beta:

- `sdk.beta.context.search_indexes.delete_documents_by_filter()`
- `sdk.beta.context.search_indexes.update_document()`
- `sdk.beta.billing.get_my_spending_limits()`
- `sdk.beta.api_keys.self_revoke()`

#### Schema changes

- Added request enum value `app` in `sdk.beta.service_accounts.list()`.
- Added response enum value `app` across beta service accounts (6 operations).
- Added response enum value `deactivated_by_mistral` across beta triggers (5 operations).
- Changed request field `request` in `sdk.beta.triggers.create()` and `sdk.beta.observability.evaluations.runs.search()`.
- Added response field `histogram` in `sdk.beta.observability.evaluations.runs.compute_statistics()`, `sdk.beta.observability.evaluations.records.search()`, `sdk.beta.observability.evaluations.runs.get_statistics()`, and `sdk.beta.observability.evaluations.records.get()`.
- Changed field `error` across workflows executions, workflows events, events, beta libraries accesses, beta context search indexes, workflows, workflows runs, workflows deployments (21 operations).
- Added request enum value `group` in `sdk.beta.libraries.accesses.update_or_create()` and `sdk.beta.libraries.accesses.delete()`.
- Changed response field `results[]` in `sdk.beta.observability.evaluations.runs.search()` and `sdk.beta.observability.evaluations.runs.search_all()`.
- Changed request field `evaluation_run_filter_input` in `sdk.beta.observability.evaluations.runs.search_all()`.
- Changed response field `response` in `sdk.beta.observability.evaluations.runs.get()`, `sdk.beta.billing.get_budget()`, `sdk.workflows.deployments.create_deployment()`, and `sdk.workflows.deployments.update_deployment()`.
- Changed response field `run` in `sdk.beta.observability.evaluations.optimizations.list_trials()`.
- Changed response variant `http` in `sdk.beta.connectors.update()`.
- Changed request field `matches[]` in `sdk.beta.context.search_indexes.search()`.
- Changed response field `provider` in `sdk.beta.webhooks.list()`, `sdk.beta.webhooks.create()`, and `sdk.beta.webhooks.get()`.
- Changed request field `provider` in `sdk.beta.webhooks.create()`.
- Changed request field `tools[]` in `sdk.audio.sessions.update()`.
- Changed request field `spec` in `sdk.workflows.deployments.create_deployment()` and `sdk.workflows.deployments.update_deployment()`.

### Changes
Based on:
- OpenAPI Doc
- Speakeasy CLI 1.807.0 (2.956.1) https://github.com/speakeasy-api/speakeasy
### Generated
- [python v3.14.0] .
### Releases
- [PyPI v3.14.0] https://pypi.org/project/mistralai/3.14.0 - .

## 笔记


