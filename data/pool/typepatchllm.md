---
slug: typepatchllm
name: TypePatchLLM
builder: Elfonie
category: AI + 开发
summary_zh: 逆向工程师在 Ghidra 中分析缺少符号的 C/C++ 二进制时，TypePatchLLM 在本地读取反编译结果并恢复结构体与字段类型，再把已保存的结构体通过 MCP 提供给编码代理查询；最终交付是恢复出的类型定义，仍需工程师核对。
inspiration: 趋势是逆向工程中的类型恢复从人工逐字段比对转向本地模型加代理查询；切入可从安全研究团队和固件分析场景进入，把类型库沉淀为可复用资产，但需先证明恢复准确率足以替代人工核对。
summary_en: When reverse engineers analyze stripped C/C++ binaries in Ghidra, TypePatchLLM reads decompiled
  output locally to recover struct and field types, then exposes saved structs to coding agents over MCP;
  the deliverable is recovered type definitions that engineers still verify.
inspiration_en: The trend is type recovery in reverse engineering moving from manual field-by-field comparison
  to local models plus agent queries; entry could be security research teams and firmware analysis, turning
  recovered type libraries into reusable assets, but accuracy must first justify replacing manual checks.
priority_review: false
project_type: open_source
industries:
- 网络安全
- 软件与信息技术服务
industries_en:
- Cybersecurity
- Software and IT Services
jobs:
- 逆向工程师在 Ghidra 中分析无符号 C/C++ 二进制时，需要恢复结构体与字段类型，并让编码代理复用已保存的类型结果
jobs_en:
- Reverse engineers analyzing stripped C/C++ binaries in Ghidra need to recover struct and field types
  and let coding agents reuse saved type results
regions: []
regions_en: []
open_source: true
url: https://huggingface.co/Elfonie/typepatch-lfm3-1.7b-v1
canonical_url: https://huggingface.co/Elfonie/typepatch-lfm3-1.7b-v1
summary: Recover C and C++ types locally in Ghidra. Query saved structs from your coding agent over MCP.
  No API key needed for type recovery.
first_seen: '2026-12-16T09:51:35Z'
last_seen: '2026-12-19T01:18:08Z'
status: watching
sources:
- github
sightings:
- source: github
  url: https://huggingface.co/Elfonie/typepatch-lfm3-1.7b-v1
  seen_at: '2026-12-19T01:18:08Z'
  metrics:
    stars: 205
    forks: 13
    open_issues: 1
  kind: product
---

# TypePatchLLM

Recover C and C++ types locally in Ghidra. Query saved structs from your coding agent over MCP. No API key needed for type recovery.

## 笔记


