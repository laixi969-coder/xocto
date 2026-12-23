---
slug: fetching-and-streaming-user-provided-urls-with-safehttpx
name: Fetching and streaming user-provided URLs with safehttpx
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
url: https://simonwillison.net/2026/Dec/21/safehttpx-evaluation/
canonical_url: https://simonwillison.net/2026/Dec/21/safehttpx-evaluation
summary: 'Research: Fetching and streaming user-provided URLs with safehttpx Making user-initiated HTTP
  requests from inside a web application is a surprisingly gnarly problem. You need to consider attacks
  like Server-side request forgery , where an attacker uses your server to proxy access to something they
  could not otherwise access, such as the AWS EC2 http://169.254.169.254/latest/meta-data/ endpoint. You
  need protection against maliciously large responses, or tarpit URLs that tie up your client by trickling
  back content at a deliberately slow speed. You need to watch out for DNS rebinding attacks , where you
  resolve DNS from an attacker''s server which then switches the response to something malicious in between
  your initial check and your final response. I went looking for a Python library for this and found safehttpx
  , recently reworked on top of httpx2 by Gradio. Here''s a research report where I had Codex + GPT-6.3
  Astra evaluate the library for me. Tags: sandboxing , python , httpx'
first_seen: '2026-12-23T02:21:52Z'
last_seen: '2026-12-23T02:21:52Z'
status: pending_filter
sources:
- marketfeeds
sightings:
- source: marketfeeds
  url: https://simonwillison.net/2026/Dec/21/safehttpx-evaluation/
  seen_at: '2026-12-23T02:21:52Z'
  metrics: {}
  kind: news
---

# Fetching and streaming user-provided URLs with safehttpx

Research: Fetching and streaming user-provided URLs with safehttpx Making user-initiated HTTP requests from inside a web application is a surprisingly gnarly problem. You need to consider attacks like Server-side request forgery , where an attacker uses your server to proxy access to something they could not otherwise access, such as the AWS EC2 http://169.254.169.254/latest/meta-data/ endpoint. You need protection against maliciously large responses, or tarpit URLs that tie up your client by trickling back content at a deliberately slow speed. You need to watch out for DNS rebinding attacks , where you resolve DNS from an attacker's server which then switches the response to something malicious in between your initial check and your final response. I went looking for a Python library for this and found safehttpx , recently reworked on top of httpx2 by Gradio. Here's a research report where I had Codex + GPT-6.3 Astra evaluate the library for me. Tags: sandboxing , python , httpx

## 笔记


