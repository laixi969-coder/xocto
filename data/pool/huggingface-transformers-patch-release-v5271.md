---
slug: huggingface-transformers-patch-release-v5271
name: 'huggingface/transformers: Patch release v5.27.1'
builder: huggingface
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
url: https://github.com/huggingface/transformers/releases/tag/v5.27.1
canonical_url: https://github.com/huggingface/transformers/releases/tag/v5.27.1
summary: "# Patch release v5.27.1\r\n\r\nThis patch fixes a few issues for Inkling 2 and other minor problems.\
  \ See the full list below:\r\n\r\n- Keep the Inkling 2 Loop message gates' down_proj out of quantization\
  \ (#51740) by @qgallouedec \r\n- Move Inkling 2's relative bias and dynamic conv into named functions\
  \ (#51374) by @kashif \r\n- Pass position_ids to the attention masks of gpt-oss, AFMoE, GraniteMoeHybrid,\
  \ OPT, XGLM and BioGPT (#51756) by @qgallouedec \r\n- Fix Trainer leaking gradients across epochs with\
  \ IterableDataset and gradient accumulation (#51449) by @Kaif10"
first_seen: '2026-12-12T11:52:09Z'
last_seen: '2026-12-12T11:52:09Z'
status: pending_filter
sources:
- github
sightings:
- source: github
  url: https://github.com/huggingface/transformers/releases/tag/v5.27.1
  seen_at: '2026-12-12T11:52:09Z'
  metrics:
    reactions: 0
  kind: news
---

# huggingface/transformers: Patch release v5.27.1

# Patch release v5.27.1

This patch fixes a few issues for Inkling 2 and other minor problems. See the full list below:

- Keep the Inkling 2 Loop message gates' down_proj out of quantization (#51740) by @qgallouedec 
- Move Inkling 2's relative bias and dynamic conv into named functions (#51374) by @kashif 
- Pass position_ids to the attention masks of gpt-oss, AFMoE, GraniteMoeHybrid, OPT, XGLM and BioGPT (#51756) by @qgallouedec 
- Fix Trainer leaking gradients across epochs with IterableDataset and gradient accumulation (#51449) by @Kaif10

## 笔记


