---
slug: apple-hid-agent
name: apple-hid-agent
builder: chenshaorong0118
category: AI + 开发
summary_zh: 做 iOS 自动化测试或设备操作的开发者，在需要让 AI 代理直接操作真实 iPhone、iPad 时打开它：它通过 AirPlay 与 ESP32-S3 蓝牙 HID 把触控、Unicode
  输入和双向语音送进设备，并接入 MCP 与 Gemini Live，最终由代理在真机上完成点击、打字和语音交互；具体流程与交付仍待核验。
inspiration: 趋势是 AI 代理开始绕过应用内接口，直接操作真实终端设备，把“真机验证”这一步交给代理。切入可从移动应用测试与设备农场入手，卖按设备时长或按回归任务计费的自动化验证，而非卖硬件套件。
summary_en: 'Developers doing iOS automation or device operation open it when an AI agent must act on
  a real iPhone or iPad: via AirPlay and an ESP32-S3 Bluetooth HID it delivers touch, Unicode typing and
  two-way voice into the device and connects to MCP and Gemini Live, so the agent taps, types and speaks
  on real hardware; the exact workflow and deliverable still need verification.'
inspiration_en: The trend is AI agents bypassing in-app APIs to operate real devices directly, handing
  the real-device verification step to the agent. A way in is mobile app testing and device farms, selling
  automation verification billed per device-hour or per regression task rather than selling a hardware
  kit.
priority_review: false
project_type: open_source
industries:
- 软件测试
- 移动应用开发
industries_en:
- software testing
- mobile app development
jobs:
- 移动应用测试工程师在回归测试时，需要让 AI 代理在真实 iPhone 上完成点击、输入和语音交互，以复现并验证问题
- 开发者在不越狱、不装测试应用的情况下，用外部代理驱动真实 iOS 设备完成自动化操作
jobs_en:
- Mobile QA engineers during regression testing need an AI agent to tap, type and speak on a real iPhone
  to reproduce and verify issues
- Developers drive real iOS devices with an external agent without jailbreaking or installing a test app
regions: []
regions_en: []
open_source: true
url: https://chenshaorong0118.github.io/apple-hid-agent/
canonical_url: https://chenshaorong0118.github.io/apple-hid-agent
summary: Give AI native multi-touch, Unicode typing and two-way voice calls on real iPhones and iPads.
  AirPlay + ESP32-S3 Bluetooth HID on Linux. MCP, Web KVM and Gemini Live. No iOS app, jailbreak or Developer
  Mode required.
first_seen: '2026-12-24T02:39:28Z'
last_seen: '2026-12-24T02:39:28Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://chenshaorong0118.github.io/apple-hid-agent/
  seen_at: '2026-12-24T02:39:28Z'
  metrics:
    stars: 75
    forks: 14
    open_issues: 5
  kind: product
---

# apple-hid-agent

Give AI native multi-touch, Unicode typing and two-way voice calls on real iPhones and iPads. AirPlay + ESP32-S3 Bluetooth HID on Linux. MCP, Web KVM and Gemini Live. No iOS app, jailbreak or Developer Mode required.

## 笔记


