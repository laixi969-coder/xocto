---
slug: unpatched-critical-vulnerabilities-in-orjson
name: Unpatched critical vulnerabilities in orjson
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
url: https://simonwillison.net/2026/Dec/11/unpatched-critical-vulnerabilities-in-orjson/
canonical_url: https://simonwillison.net/2026/Dec/11/unpatched-critical-vulnerabilities-in-orjson
summary: 'Unpatched critical vulnerabilities in orjson Trail of Bits found critical vulnerabilities in
  the orjson Python/C JSON parsing library, and were unable to get the maintainer to release a patched
  version. If you use it to handle JSON from untrusted sources (a very common use case for that library)
  you should act now. Removing it entirely or switching to the new meteorjson fork are two good options.
  You should also check that none of the software or libraries you use depend on orjson . According to
  gitranks it''s the 155th most popular package on PyPI, with 227 million monthly downloads. Dependents
  include vLLM, AutoGPT, Streamlit, DSPy and many more. Tags: json , python , security'
first_seen: '2026-12-11T11:35:17Z'
last_seen: '2026-12-11T11:35:17Z'
status: pending_filter
sources:
- marketfeeds
sightings:
- source: marketfeeds
  url: https://simonwillison.net/2026/Dec/11/unpatched-critical-vulnerabilities-in-orjson/
  seen_at: '2026-12-11T11:35:17Z'
  metrics: {}
  kind: news
---

# Unpatched critical vulnerabilities in orjson

Unpatched critical vulnerabilities in orjson Trail of Bits found critical vulnerabilities in the orjson Python/C JSON parsing library, and were unable to get the maintainer to release a patched version. If you use it to handle JSON from untrusted sources (a very common use case for that library) you should act now. Removing it entirely or switching to the new meteorjson fork are two good options. You should also check that none of the software or libraries you use depend on orjson . According to gitranks it's the 155th most popular package on PyPI, with 227 million monthly downloads. Dependents include vLLM, AutoGPT, Streamlit, DSPy and many more. Tags: json , python , security

## 笔记


