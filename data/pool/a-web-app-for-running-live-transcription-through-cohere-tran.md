---
slug: a-web-app-for-running-live-transcription-through-cohere-tran
name: A web app for running live transcription through Cohere Transcribe 2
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
url: https://simonwillison.net/2026/Dec/7/transcribe-2/
canonical_url: https://simonwillison.net/2026/Dec/7/transcribe-2
summary: Cohere released their new Transcribe 2 family of speech-to-text models this morning - two models,
  one full-sized and one "nano" variant, both under the Apache 2.0 license. I had Claude Opus 5.5 help
  build a web app for exercising the models which upgrades them to handle live transcription. The new
  models score well on the Hugging Face OpenASR leaderboard . The full model is 4.32GB while the Nano
  model is just 933MB. Cohere are running a live demo here . I read about the new models on my phone this
  morning, and since I have Claude Code Remote Control configured I kicked off a remote session on my
  MacBook Pro to have Claude install the model and figure out how to run it. After some iteration - almost
  all of it through my phone, previewing the app via Tailscale - I had something that worked really well.
  The code is at simonw/cohere-transcribe-ui . The app lets you upload audio, or record from a microphone
  to transcribe audio against either of the two models (or both of them at once). The best feature is
  the live transcription mode, which displays results directly as you talk. Live transcription isn't supported
  directly by
first_seen: '2026-12-08T07:43:36Z'
last_seen: '2026-12-08T07:43:36Z'
status: pending_filter
sources:
- marketfeeds
sightings:
- source: marketfeeds
  url: https://simonwillison.net/2026/Dec/7/transcribe-2/
  seen_at: '2026-12-08T07:43:36Z'
  metrics: {}
  kind: news
---

# A web app for running live transcription through Cohere Transcribe 2

Cohere released their new Transcribe 2 family of speech-to-text models this morning - two models, one full-sized and one "nano" variant, both under the Apache 2.0 license. I had Claude Opus 5.5 help build a web app for exercising the models which upgrades them to handle live transcription. The new models score well on the Hugging Face OpenASR leaderboard . The full model is 4.32GB while the Nano model is just 933MB. Cohere are running a live demo here . I read about the new models on my phone this morning, and since I have Claude Code Remote Control configured I kicked off a remote session on my MacBook Pro to have Claude install the model and figure out how to run it. After some iteration - almost all of it through my phone, previewing the app via Tailscale - I had something that worked really well. The code is at simonw/cohere-transcribe-ui . The app lets you upload audio, or record from a microphone to transcribe audio against either of the two models (or both of them at once). The best feature is the live transcription mode, which displays results directly as you talk. Live transcription isn't supported directly by

## 笔记


