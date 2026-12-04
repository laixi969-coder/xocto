---
slug: vercel-ai-ai-sdk-alibaba1080
name: 'vercel/ai: @ai-sdk/alibaba@1.0.80'
builder: vercel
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
url: https://github.com/vercel/ai/releases/tag/%40ai-sdk/alibaba%401.0.80
canonical_url: https://github.com/vercel/ai/releases/tag/%40ai-sdk/alibaba%401.0.80
summary: "### Patch Changes\n\n- 6a8e123: feat(alibaba): reasoning effort, prompt cache TTL, video input,\
  \ and `qwen4-max`\n\n  - New `reasoningEffort` provider option, sent as `reasoning_effort` as given,\
  \ so models such as `qwen4-max` can use named effort levels.\n  - New `promptCacheOptions` provider\
  \ option, sent as `prompt_cache_options` for automatic caching and a 5-minute or 1-hour cache TTL. `cacheControl`\
  \ breakpoints also accept `ttl`. The usage schema keeps undeclared fields, so the `cache_creation` split\
  \ of cache writes by TTL and `cache_type` reach `usage.raw`; `cache_creation` is declared on `AlibabaUsage`.\n\
  \  - Video file parts (`video/*`) are sent as Alibaba `video_url` content, from a URL or as a base64\
  \ data URL. Video URLs are passed to Alibaba instead of being downloaded. Previously every non-image\
  \ file part threw `UnsupportedFunctionalityError`.\n  - Adds the `qwen4-max` model ID and capability\
  \ lists: JSON Schema structured output and `preserveThinking` on by default, as Alibaba documents for\
  \ the model."
first_seen: '2026-12-04T11:04:19Z'
last_seen: '2026-12-04T11:04:19Z'
status: pending_filter
sources:
- github
sightings:
- source: github
  url: https://github.com/vercel/ai/releases/tag/%40ai-sdk/alibaba%401.0.80
  seen_at: '2026-12-04T11:04:19Z'
  metrics:
    reactions: 0
  kind: news
---

# vercel/ai: @ai-sdk/alibaba@1.0.80

### Patch Changes

- 6a8e123: feat(alibaba): reasoning effort, prompt cache TTL, video input, and `qwen4-max`

  - New `reasoningEffort` provider option, sent as `reasoning_effort` as given, so models such as `qwen4-max` can use named effort levels.
  - New `promptCacheOptions` provider option, sent as `prompt_cache_options` for automatic caching and a 5-minute or 1-hour cache TTL. `cacheControl` breakpoints also accept `ttl`. The usage schema keeps undeclared fields, so the `cache_creation` split of cache writes by TTL and `cache_type` reach `usage.raw`; `cache_creation` is declared on `AlibabaUsage`.
  - Video file parts (`video/*`) are sent as Alibaba `video_url` content, from a URL or as a base64 data URL. Video URLs are passed to Alibaba instead of being downloaded. Previously every non-image file part threw `UnsupportedFunctionalityError`.
  - Adds the `qwen4-max` model ID and capability lists: JSON Schema structured output and `preserveThinking` on by default, as Alibaba documents for the model.

## 笔记


