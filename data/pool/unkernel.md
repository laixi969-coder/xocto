---
slug: unkernel
name: unkernel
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
url: https://simonwillison.net/2026/Dec/31/unkernel/
canonical_url: https://simonwillison.net/2026/Dec/31/unkernel
summary: 'unkernel unkernel describes itself as "a real Linux kernel, compiled to WebAssembly". It''s
  a new project from Pooya Parsa , who has serious open source credentials as maintainer/creator of Nitro
  , H3 , and UnJS . I''ve previously experimented with v86 for running Linux in WebAssembly, but that
  project emulates an entire computer where unkernel offers a smaller and faster mechanism where syscalls
  are handled directly by the kernel running as native WASM. The project launched in November but is already
  attracting a flurry of activity. It works great in a browser, but I''m also excited about its potential
  application as a robust sandbox for server-side code. unkernel-rs offers a Rust and Python package for
  running Linux 7.x micro-VMs, using Wasmtime as the WebAssembly engine. Here''s a uv one-liner to try
  that out: uv run --with unkernel-rs python -c '' import unkernel_rs print(unkernel_rs.Vm().shell("uname
  -a").stdout_text)'' I get this output: Linux unkernel 7.3.4+ #603f80190af8 SMP Mon Nov 30 11:42:45 UTC
  2026 aarch64 Linux I came across unkernel while digging into computerplease by Steve Faulkner, which
  uses unkernel to run extremely cheap full Linux machines inside Cloudflare''s Durable Objects. Tags:
  javascript , linux , python , sandboxing , rust , cloudflare , webassembly'
first_seen: '2027-01-01T02:46:13Z'
last_seen: '2027-01-01T02:46:13Z'
status: pending_filter
sources:
- marketfeeds
sightings:
- source: marketfeeds
  url: https://simonwillison.net/2026/Dec/31/unkernel/
  seen_at: '2027-01-01T02:46:13Z'
  metrics: {}
  kind: news
---

# unkernel

unkernel unkernel describes itself as "a real Linux kernel, compiled to WebAssembly". It's a new project from Pooya Parsa , who has serious open source credentials as maintainer/creator of Nitro , H3 , and UnJS . I've previously experimented with v86 for running Linux in WebAssembly, but that project emulates an entire computer where unkernel offers a smaller and faster mechanism where syscalls are handled directly by the kernel running as native WASM. The project launched in November but is already attracting a flurry of activity. It works great in a browser, but I'm also excited about its potential application as a robust sandbox for server-side code. unkernel-rs offers a Rust and Python package for running Linux 7.x micro-VMs, using Wasmtime as the WebAssembly engine. Here's a uv one-liner to try that out: uv run --with unkernel-rs python -c ' import unkernel_rs print(unkernel_rs.Vm().shell("uname -a").stdout_text)' I get this output: Linux unkernel 7.3.4+ #603f80190af8 SMP Mon Nov 30 11:42:45 UTC 2026 aarch64 Linux I came across unkernel while digging into computerplease by Steve Faulkner, which uses unkernel to run extremely cheap full Linux machines inside Cloudflare's Durable Objects. Tags: javascript , linux , python , sandboxing , rust , cloudflare , webassembly

## 笔记


