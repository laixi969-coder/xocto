---
slug: assemblium
name: assemblium
builder: abedelez
category: AI + 开发
summary_zh: 开发者在需要零依赖、跨平台嵌入 AI Agent 浏览能力时打开该仓库；内置 MCP 工具链与 CDP 协议直接驱动页面交互与内容提取，无需系统浏览器或外部库；交付为 <1 MB
  纯 NASM 可执行文件，渲染完整性与跨平台兼容性仍待实测核验。
inspiration: 趋势：AI Agent 浏览正从调用外部 Chromium 转向内嵌零依赖运行时，降低容器化部署与沙箱隔离成本。切入：面向边缘设备、Agent 集群或无 libc 环境，把 <1
  MB 浏览器作为 Agent 感知层按交互任务计费，避开与全功能 Chromium 正面竞争。
summary_en: Developers needing zero-dependency cross-platform AI-agent browsing open this repo; built-in
  MCP tools and CDP drive page interaction without system browsers; ships as a <1 MB pure NASM binary.
  Rendering completeness and cross-platform compatibility remain unverified.
inspiration_en: 'Trend: AI-agent browsing shifts from external Chromium to embedded zero-dependency runtimes,
  cutting containerized-deployment and sandbox-isolation costs. Entry: target edge devices, agent clusters,
  or libc-free environments; sell per interaction task, avoiding head-on competition with full Chromium.'
priority_review: false
project_type: open_source
industries:
- Web 基础设施
- AI Agent 工具链
industries_en:
- Web Infrastructure
- AI Agent Tooling
jobs:
- 全栈开发者
- AI Agent 工程师
jobs_en:
- Full-stack Developers
- AI Agent Engineers
regions:
- 全球
regions_en:
- Global
open_source: true
url: https://github.com/abedelez/assemblium
canonical_url: https://github.com/abedelez/assemblium
summary: 'A full modern web & AI-agent browser in < 1 MB of pure x86-64 NASM assembly (0 libc, 0 external
  libs): PQ TLS 1.3 + HTTP/3, H.264 Main/AAC-LC/MSE, Shadow DOM, Set-of-Mark, 10-tool MCP, Playwright
  CDP, DOOM & WebGPU AVX2 JIT — Linux, Windows & macOS.'
first_seen: '2026-12-31T02:42:59Z'
last_seen: '2027-01-01T02:45:51Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://github.com/abedelez/assemblium
  seen_at: '2027-01-01T02:45:51Z'
  metrics:
    stars: 535
    forks: 34
    open_issues: 83
  kind: product
---

# assemblium

A full modern web & AI-agent browser in < 1 MB of pure x86-64 NASM assembly (0 libc, 0 external libs): PQ TLS 1.3 + HTTP/3, H.264 Main/AAC-LC/MSE, Shadow DOM, Set-of-Mark, 10-tool MCP, Playwright CDP, DOOM & WebGPU AVX2 JIT — Linux, Windows & macOS.

## 笔记


