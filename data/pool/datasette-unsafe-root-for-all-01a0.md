---
slug: datasette-unsafe-root-for-all-01a0
name: datasette-unsafe-root-for-all 0.1a0
builder: ''
category: ''
summary_zh: ''
inspiration: ''
summary_en: ''
inspiration_en: ''
priority_review: false
project_type: new_application
industries: []
industries_en: []
jobs: []
jobs_en: []
regions: []
regions_en: []
open_source: false
url: https://simonwillison.net/2026/Dec/18/datasette-unsafe-root-for-all/
canonical_url: https://simonwillison.net/2026/Dec/18/datasette-unsafe-root-for-all
summary: 'Release: datasette-unsafe-root-for-all 0.1a0 A really simple Datasette plugin - here''s the
  full implementation: from datasette import hookimpl @ hookimpl def actor_from_request (): return { "id"
  : "root" } I found myself wanting this for my local development servers - running this to get a root
  session for all requests is useful for testing new plugins: uvx --with datasette-unsafe-root-for-all
  datasette Tags: datasette , uv'
first_seen: '2026-12-19T01:18:33Z'
last_seen: '2026-12-19T01:18:33Z'
status: pending_filter
sources:
- marketfeeds
sightings:
- source: marketfeeds
  url: https://simonwillison.net/2026/Dec/18/datasette-unsafe-root-for-all/
  seen_at: '2026-12-19T01:18:33Z'
  metrics: {}
  kind: news
---

# datasette-unsafe-root-for-all 0.1a0

Release: datasette-unsafe-root-for-all 0.1a0 A really simple Datasette plugin - here's the full implementation: from datasette import hookimpl @ hookimpl def actor_from_request (): return { "id" : "root" } I found myself wanting this for my local development servers - running this to get a root session for all requests is useful for testing new plugins: uvx --with datasette-unsafe-root-for-all datasette Tags: datasette , uv

## 笔记


