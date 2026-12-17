---
slug: ollama-ollama-v04023
name: Ollama
builder: ollama
category: ''
summary_zh: Ollama 是本地运行大模型的工具，本次更新让它能直接下载并运行三个输出选项、概率与评分的决策模型，开发者可在本机对文本或图片提问并拿到结构化判断结果。
inspiration: ''
summary_en: Ollama is a tool for running large models locally; this release lets it download and run three
  decision models that return choices, probabilities and scores, so developers can ask questions about
  text or images on their own machine and get structured judgments.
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
url: https://github.com/ollama/ollama/releases/tag/v0.40.23
canonical_url: https://github.com/ollama/ollama/releases/tag/v0.40.23
summary: "## Nemotron 3.5 Decision 8B\r\n\r\nNVIDIA's [nemotron-3.5-decision](https://ollama.com/library/nemotron-3.5-decision)\
  \ is now supported locally in Ollama. It is NVIDIA's first open decision model. It takes text and returns\
  \ choices, yes/no probabilities and scores for the questions you supply. It is a 7.2 GB download.\r\n\
  \r\n```\r\nollama run nemotron-3.5-decision \"Our checkout is down.\" --ask \"Is this urgent?\"\r\n\
  ```\r\n\r\n## Clef 2\r\n\r\nCloudflare's [clef-2](https://ollama.com/library/clef-2) is now supported\
  \ locally in Ollama. It is a multimodal decision model built on Qwen4-35B-A3B. It reads text, JSON and\
  \ images, and returns probabilities for the answers you allow. The default tag is a 35 GB download.\r\
  \n\r\n```\r\nollama run clef-2 \"Invoice from Acme: total 1,250 USD, status overdue.\" \\\r\n  --ask\
  \ \"Is the total above 1000 USD?\"\r\n```\r\n\r\nNote: clef-2 is supported on Apple silicon in this\
  \ release.\r\n\r\n## D3.1 Nano\r\n\r\nThe vLLM Semantic Router team's [d3.1-nano](https://ollama.com/library/d3.1-nano)\
  \ is now supported locally in Ollama. It is a 2.2B decision model that answers multiple-choice, yes-or-no\
  \ and rating questions about text and images. It is a 2.6 GB download.\r\n\r\n```\r\nollama run d3.1-nano\
  \ 'The order arrived yesterday, but the screen is cracked. Please refund the purchase.' \\\r\n  --ask\
  \ 'Which team should handle this ticket?' \\\r\n  --choice returns='Damaged items and returns' \\\r\n\
  \  --choice billing='Incorrect charges and invoices' \\\r\n  --choice technical='Software troubleshooting'\
  \ \\\r\n  --format json\r\n```\r\n\r\n## What's Changed\r\n\r\n* Faster Qwen4, Qwen3.8 Flash Next, Qwen\
  \ 3.6 and Qwen 3.5 on Apple silicon by [@dhiltgen](https://github.com/dhiltgen) in [#20340](https://github.com/ollama/ollama/pull/20340),\
  \ [#20342](https://github.com/ollama/ollama/pull/20342) and [#20343](https://github.com/ollama/ollama/pull/20343)\r\
  \n* GGUF models now report an error when a reply is cut off, instead of showing it as complete by [@milennalim](https://github.com/milennalim)\
  \ in [#20107](https://github.com/ollama/ollama/pull/20107)\r\n* Better tool calling with Nemotron Bolt\
  \ models by [@pdevine](https://github.com/pdevine) in [#20464](https://github.com/ollama/ollama/pull/20464)\r\
  \n* SDKs generated from the OpenAPI spec now include timing and token counts for chat streams by [@ltianyi992](https://github.com/ltianyi992)\
  \ in [#16218](https://github.com/ollama/ollama/pull/16218)\r\n* New docs for audio transcription, Teams\
  \ and API error codes by [@anra8571](https://github.com/anra8571) in [#20369](https://github.com/ollama/ollama/pull/20369),\
  \ [#20395](https://github.com/ollama/ollama/pull/20395) and [#20368](https://github.com/ollama/ollama/pull/20368)\r\
  \n* Updated MLX and llama.cpp by [@dhiltgen](https://github.com/dhiltgen) in [#20488](https://github.com/ollama/ollama/pull/20488)\
  \ and [#20489](https://github.com/ollama/ollama/pull/20489)\r\n\r\n## New Contributors\r\n* @ltianyi992\
  \ made their first contribution in https://github.com/ollama/ollama/pull/16218\r\n\r\n**Full Changelog**:\
  \ https://github.com/ollama/ollama/compare/v0.40.22...v0.40.23-rc0"
first_seen: '2026-12-17T02:25:47Z'
last_seen: '2026-12-17T02:25:47Z'
status: market_context
sources:
- github
sightings:
- source: github
  url: https://github.com/ollama/ollama/releases/tag/v0.40.23
  seen_at: '2026-12-17T02:25:47Z'
  metrics:
    reactions: 14
  kind: news
---

# Ollama

## Nemotron 3.5 Decision 8B

NVIDIA's [nemotron-3.5-decision](https://ollama.com/library/nemotron-3.5-decision) is now supported locally in Ollama. It is NVIDIA's first open decision model. It takes text and returns choices, yes/no probabilities and scores for the questions you supply. It is a 7.2 GB download.

```
ollama run nemotron-3.5-decision "Our checkout is down." --ask "Is this urgent?"
```

## Clef 2

Cloudflare's [clef-2](https://ollama.com/library/clef-2) is now supported locally in Ollama. It is a multimodal decision model built on Qwen4-35B-A3B. It reads text, JSON and images, and returns probabilities for the answers you allow. The default tag is a 35 GB download.

```
ollama run clef-2 "Invoice from Acme: total 1,250 USD, status overdue." \
  --ask "Is the total above 1000 USD?"
```

Note: clef-2 is supported on Apple silicon in this release.

## D3.1 Nano

The vLLM Semantic Router team's [d3.1-nano](https://ollama.com/library/d3.1-nano) is now supported locally in Ollama. It is a 2.2B decision model that answers multiple-choice, yes-or-no and rating questions about text and images. It is a 2.6 GB download.

```
ollama run d3.1-nano 'The order arrived yesterday, but the screen is cracked. Please refund the purchase.' \
  --ask 'Which team should handle this ticket?' \
  --choice returns='Damaged items and returns' \
  --choice billing='Incorrect charges and invoices' \
  --choice technical='Software troubleshooting' \
  --format json
```

## What's Changed

* Faster Qwen4, Qwen3.8 Flash Next, Qwen 3.6 and Qwen 3.5 on Apple silicon by [@dhiltgen](https://github.com/dhiltgen) in [#20340](https://github.com/ollama/ollama/pull/20340), [#20342](https://github.com/ollama/ollama/pull/20342) and [#20343](https://github.com/ollama/ollama/pull/20343)
* GGUF models now report an error when a reply is cut off, instead of showing it as complete by [@milennalim](https://github.com/milennalim) in [#20107](https://github.com/ollama/ollama/pull/20107)
* Better tool calling with Nemotron Bolt models by [@pdevine](https://github.com/pdevine) in [#20464](https://github.com/ollama/ollama/pull/20464)
* SDKs generated from the OpenAPI spec now include timing and token counts for chat streams by [@ltianyi992](https://github.com/ltianyi992) in [#16218](https://github.com/ollama/ollama/pull/16218)
* New docs for audio transcription, Teams and API error codes by [@anra8571](https://github.com/anra8571) in [#20369](https://github.com/ollama/ollama/pull/20369), [#20395](https://github.com/ollama/ollama/pull/20395) and [#20368](https://github.com/ollama/ollama/pull/20368)
* Updated MLX and llama.cpp by [@dhiltgen](https://github.com/dhiltgen) in [#20488](https://github.com/ollama/ollama/pull/20488) and [#20489](https://github.com/ollama/ollama/pull/20489)

## New Contributors
* @ltianyi992 made their first contribution in https://github.com/ollama/ollama/pull/16218

**Full Changelog**: https://github.com/ollama/ollama/compare/v0.40.22...v0.40.23-rc0

## 笔记


