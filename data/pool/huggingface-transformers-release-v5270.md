---
slug: huggingface-transformers-release-v5270
name: 'huggingface/transformers: Release v5.27.0'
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
url: https://github.com/huggingface/transformers/releases/tag/v5.27.0
canonical_url: https://github.com/huggingface/transformers/releases/tag/v5.27.0
summary: "# Release v5.27.0\r\n\r\n\r\n## New Model additions\r\n\r\n### Cohere ASR v2\r\n\r\n<img width=\"\
  1920\" height=\"1080\" alt=\"image\" src=\"https://github.com/user-attachments/assets/4002be53-6291-49cf-b76a-702ee4769ee4\"\
  \ />\r\n\r\nCohere ASR v2 is a Conformer encoder-decoder speech recognition model from Cohere and the\
  \ successor to Cohere ASR. It comes in two sizes, 2.15B parameters and a 0.45B \"nano\" version. It\
  \ adds rotary position embeddings, QK normalization, SwiGLU feed-forward layers, RMSNorm, and grouped-query\
  \ attention in the decoder. It transcribes 14 languages, with optional language detection, verbatim\
  \ or clean transcript modes, long-audio chunking, and word-level timestamps at 10 ms or 80 ms resolution\
  \ via CTC and word-boundary alignment heads.\r\n\r\n**Links:** [Documentation](https://huggingface.co/docs/transformers/main/en/model_doc/cohere_asr_v2)\r\
  \n* Add Cohere ASR v2 (#51833) by @ebezzam in [#51833](https://github.com/huggingface/transformers/pull/51833)\r\
  \n\r\n\r\n\r\n## Breaking changes\r\n\r\n* :rotating_light: Granite docling v2 naming (#51383) by @nassarofficial\r\
  \n* \U0001F6A8 Raise when Flash Attention would silently drop a mask overlay (#51564) by @albertvillanova\r\
  \n* \U0001F6A8 Experts: \"auto\" implementation, the default, picks batched_mm or grouped_mm on every\
  \ forward (#51523) by @IlyasMoutawwakil\r\n* \U0001F6A8 [CB] Measure forward passes to size the cache\
  \ (#51031) by @remi-or\r\n\r\n\r\n## Kernels\r\n\r\nThis release restores the MegaBlocks MoE kernel\
  \ for MXFP4 GPT-OSS on CPU and XPU, which fixes CPU crashes and XPU slowness caused by the Triton-only\
  \ path. It also fixes hub kernel initialization when `device_map` uses integer device indices (e.g.\
  \ `{\"\": 1}`), and corrects the liquid_codec kernel tests so `causal_conv1d` width 7 runs in half precision.\r\
  \n\r\n\r\n* Restore MegaBlocks MoE kernel for MXFP4 GPT-OSS on CPU and XPU (#51614) by @jiqing-feng\
  \ in [#51614]\r\n* Fix hub kernel initialization when Accelerate supplies integer device… (#51810) by\
  \ @sywangyi in [#51810]\r\n* Load models on a GPU given by an integer index in `device_map` with kernels\
  \ enabled (#51748) by @albertvillanova in [#51748]\r\n* Fix liquid_codec kernels tests (causal_conv1d\
  \ width 7 needs half precision) (#51736) by @eustlb in [#51736]\r\n\r\n\r\n## Bugfixes and improvements\r\
  \n\r\n* [Cohere transcribe v2] Skip test_flash_attn_2_fp32_ln (#51838) by @ebezzam in [#51838]\r\n*\
  \ [Indexers] Pass the forward's kwargs to the indexers' and compressors' module-level functions (#51751)\
  \ by @albertvillanova in [#51751]\r\n* Fix default model entry for any-to-any pipeline (#51705) by @JeremyL691\
  \ in [#51705]\r\n* Update CONTRIBUTING.md (#51741) by @Rocketknight1 in [#51741]\r\n* Shard the Qwen3-VL,\
  \ Emu3, LFM2 and LFM3 decoders under tensor parallelism (#51680) by @dacorvo in [#51680]\r\n* Start\
  \ the text after a video after the video's positions in Qwen2-VL, Qwen2.5-VL and Ernie-4.5-VL (#51634)\
  \ by @THuynh-91 in [#51634]\r\n* Resolve `output_router_logits` with decorator (#51551) by @zucchini-nlp\
  \ in [#51551]\r\n* [Masking] Avoid int32 intermediate allocation in build_selection_mask (#51828) by\
  \ @eg-bole in [#51828]\r\n* Fix CPU and disk offload of Qwen4-Exp and Qwen4 MoE (#51715) by @albertvillanova\
  \ in [#51715]\r\n* [WeatherNext2] Use `index_add` instead of `embedding_bag` when exporting (fix OpenVINO\
  \ export) (#51775) by @ydshieh in [#51775]\r\n* [Molmo3] Fix CPU/disk offload: pass patch features (not\
  \ a weight) to the rotary embedding (#51774) by @ydshieh in [#51774]\r\n* [CB] Separate varlen and decode\
  \ batches (#51769) by @remi-or in [#51769]\r\n* Extend accelerator test coverage to XPU (#51719) by\
  \ @sywangyi in [#51719]\r\n* [CB] Add the option for the pause to release memory (#51670) by @remi-or\
  \ in [#51670]\r\n* Fix qwen4 MTP (#51805) by @remi-or in [#51805]\r\n* [docs] Fix six broken code examples\
  \ in MIGRATION_GUIDE_V5.md (#51807) by @itsYoga in [#51807]\r\n* Skip test_generate_with_mtp for Qwen4-MoE\
  \ (#51733) by @tarekziade in [#51733]\r\n* test(fastspeech2_conformer): change set_seed from 42 to 0\
  \ in test_training_integration (#50405) by @Ridham2509 in [#50405]\r\n* Fix the default frame count\
  \ for V-JEPA 2 video classification (#51644) by @LE0-Lin in [#51644]\r\n* [vLLM CI] Run the vLLM CI\
  \ jobs on GPU (A10G) too (#51694) by @ydshieh in [#51694]\r\n* Fix table-question-answering pipeline\
  \ crashing with batch_size > 1 (#51690) by @chriselli-dev in [#51690]\r\n* Fix for broken diffusers\
  \ doc-builder (#51588) by @stevhliu in [#51588]\r\n* move mic to 0.1.5 (#51731) by @tarekziade in [#51731]\r\
  \n* Move WeatherNext 2 channel layout (#51728) by @kashif in [#51728]\r\n* fix mtp mellum (#51713) by\
  \ @ArthurZucker in [#51713]\r\n* vLLM CI: import vLLM's CPU torch shim for test_transformers, update\
  \ siglip2-giant deselect (#51727) by @ydshieh in [#51727]\r\n* Fix flaky IDEFICS `test_generate_continue_from_inputs_embeds`:\
  \ force left padding (#51658) by @ydshieh in [#51658]\r\n* update dev version (#51708) by @ArthurZucker\
  \ in [#51708]\r\n* Fix test_generate_with_mtp for Qwen4Moe VLM test (#51707) by @ArthurZucker in [#51707]\r\
  \n\r\n## Significant community contributions\r\n\r\nThe following contributors have made significant\
  \ changes to the library over the last release:\r\n\r\n* @ebezzam\r\n    * [Cohere transcribe v2] Skip\
  \ test_flash_attn_2_fp32_ln (#51838)\r\n    * Add Cohere ASR v2 (#51833)\r\n* @nassarofficial\r\n  \
  \  * :rotating_light: Granite docling v2 naming (#51383)\r\n* @ydshieh\r\n    * Copy the CI docker images\
  \ to the Hugging Face registry (cr.hf.co) (#51835)\r\n    * [WeatherNext2] Use `index_add` instead of\
  \ `embedding_bag` when exporting (fix OpenVINO export) (#51775)\r\n    * [Molmo3] Fix CPU/disk offload:\
  \ pass patch features (not a weight) to the rotary embedding (#51774)\r\n    * Fix flaky `test_generate_continue_from_inputs_embeds`\
  \ (MuseSpark): don't generate modality tokens (#51654)\r\n    * [vLLM CI] Run the vLLM CI jobs on GPU\
  \ (A10G) too (#51694)\r\n    * vLLM CI: import vLLM's CPU torch shim for test_transformers, update siglip2-giant\
  \ deselect (#51727)\r\n    * Fix flaky IDEFICS `test_generate_continue_from_inputs_embeds`: force left\
  \ padding (#51658)\r\n* @remi-or\r\n    * [CB] Separate varlen and decode batches (#51769)\r\n    *\
  \ [CB] Do not accept requests too big for the cache (#51483)\r\n    * [CB] Add the option for the pause\
  \ to release memory (#51670)\r\n    * Fix qwen4 MTP (#51805)\r\n    * \U0001F6A8 [CB] Measure forward\
  \ passes to size the cache (#51031)"
first_seen: '2026-12-08T07:43:07Z'
last_seen: '2026-12-10T10:24:57Z'
status: pending_filter
sources:
- github
sightings:
- source: github
  url: https://github.com/huggingface/transformers/releases/tag/v5.27.0
  seen_at: '2026-12-10T10:24:57Z'
  metrics:
    reactions: 5
  kind: news
---

# huggingface/transformers: Release v5.27.0

# Release v5.27.0


## New Model additions

### Cohere ASR v2

<img width="1920" height="1080" alt="image" src="https://github.com/user-attachments/assets/4002be53-6291-49cf-b76a-702ee4769ee4" />

Cohere ASR v2 is a Conformer encoder-decoder speech recognition model from Cohere and the successor to Cohere ASR. It comes in two sizes, 2.15B parameters and a 0.45B "nano" version. It adds rotary position embeddings, QK normalization, SwiGLU feed-forward layers, RMSNorm, and grouped-query attention in the decoder. It transcribes 14 languages, with optional language detection, verbatim or clean transcript modes, long-audio chunking, and word-level timestamps at 10 ms or 80 ms resolution via CTC and word-boundary alignment heads.

**Links:** [Documentation](https://huggingface.co/docs/transformers/main/en/model_doc/cohere_asr_v2)
* Add Cohere ASR v2 (#51833) by @ebezzam in [#51833](https://github.com/huggingface/transformers/pull/51833)



## Breaking changes

* :rotating_light: Granite docling v2 naming (#51383) by @nassarofficial
* 🚨 Raise when Flash Attention would silently drop a mask overlay (#51564) by @albertvillanova
* 🚨 Experts: "auto" implementation, the default, picks batched_mm or grouped_mm on every forward (#51523) by @IlyasMoutawwakil
* 🚨 [CB] Measure forward passes to size the cache (#51031) by @remi-or


## Kernels

This release restores the MegaBlocks MoE kernel for MXFP4 GPT-OSS on CPU and XPU, which fixes CPU crashes and XPU slowness caused by the Triton-only path. It also fixes hub kernel initialization when `device_map` uses integer device indices (e.g. `{"": 1}`), and corrects the liquid_codec kernel tests so `causal_conv1d` width 7 runs in half precision.


* Restore MegaBlocks MoE kernel for MXFP4 GPT-OSS on CPU and XPU (#51614) by @jiqing-feng in [#51614]
* Fix hub kernel initialization when Accelerate supplies integer device… (#51810) by @sywangyi in [#51810]
* Load models on a GPU given by an integer index in `device_map` with kernels enabled (#51748) by @albertvillanova in [#51748]
* Fix liquid_codec kernels tests (causal_conv1d width 7 needs half precision) (#51736) by @eustlb in [#51736]


## Bugfixes and improvements

* [Cohere transcribe v2] Skip test_flash_attn_2_fp32_ln (#51838) by @ebezzam in [#51838]
* [Indexers] Pass the forward's kwargs to the indexers' and compressors' module-level functions (#51751) by @albertvillanova in [#51751]
* Fix default model entry for any-to-any pipeline (#51705) by @JeremyL691 in [#51705]
* Update CONTRIBUTING.md (#51741) by @Rocketknight1 in [#51741]
* Shard the Qwen3-VL, Emu3, LFM2 and LFM3 decoders under tensor parallelism (#51680) by @dacorvo in [#51680]
* Start the text after a video after the video's positions in Qwen2-VL, Qwen2.5-VL and Ernie-4.5-VL (#51634) by @THuynh-91 in [#51634]
* Resolve `output_router_logits` with decorator (#51551) by @zucchini-nlp in [#51551]
* [Masking] Avoid int32 intermediate allocation in build_selection_mask (#51828) by @eg-bole in [#51828]
* Fix CPU and disk offload of Qwen4-Exp and Qwen4 MoE (#51715) by @albertvillanova in [#51715]
* [WeatherNext2] Use `index_add` instead of `embedding_bag` when exporting (fix OpenVINO export) (#51775) by @ydshieh in [#51775]
* [Molmo3] Fix CPU/disk offload: pass patch features (not a weight) to the rotary embedding (#51774) by @ydshieh in [#51774]
* [CB] Separate varlen and decode batches (#51769) by @remi-or in [#51769]
* Extend accelerator test coverage to XPU (#51719) by @sywangyi in [#51719]
* [CB] Add the option for the pause to release memory (#51670) by @remi-or in [#51670]
* Fix qwen4 MTP (#51805) by @remi-or in [#51805]
* [docs] Fix six broken code examples in MIGRATION_GUIDE_V5.md (#51807) by @itsYoga in [#51807]
* Skip test_generate_with_mtp for Qwen4-MoE (#51733) by @tarekziade in [#51733]
* test(fastspeech2_conformer): change set_seed from 42 to 0 in test_training_integration (#50405) by @Ridham2509 in [#50405]
* Fix the default frame count for V-JEPA 2 video classification (#51644) by @LE0-Lin in [#51644]
* [vLLM CI] Run the vLLM CI jobs on GPU (A10G) too (#51694) by @ydshieh in [#51694]
* Fix table-question-answering pipeline crashing with batch_size > 1 (#51690) by @chriselli-dev in [#51690]
* Fix for broken diffusers doc-builder (#51588) by @stevhliu in [#51588]
* move mic to 0.1.5 (#51731) by @tarekziade in [#51731]
* Move WeatherNext 2 channel layout (#51728) by @kashif in [#51728]
* fix mtp mellum (#51713) by @ArthurZucker in [#51713]
* vLLM CI: import vLLM's CPU torch shim for test_transformers, update siglip2-giant deselect (#51727) by @ydshieh in [#51727]
* Fix flaky IDEFICS `test_generate_continue_from_inputs_embeds`: force left padding (#51658) by @ydshieh in [#51658]
* update dev version (#51708) by @ArthurZucker in [#51708]
* Fix test_generate_with_mtp for Qwen4Moe VLM test (#51707) by @ArthurZucker in [#51707]

## Significant community contributions

The following contributors have made significant changes to the library over the last release:

* @ebezzam
    * [Cohere transcribe v2] Skip test_flash_attn_2_fp32_ln (#51838)
    * Add Cohere ASR v2 (#51833)
* @nassarofficial
    * :rotating_light: Granite docling v2 naming (#51383)
* @ydshieh
    * Copy the CI docker images to the Hugging Face registry (cr.hf.co) (#51835)
    * [WeatherNext2] Use `index_add` instead of `embedding_bag` when exporting (fix OpenVINO export) (#51775)
    * [Molmo3] Fix CPU/disk offload: pass patch features (not a weight) to the rotary embedding (#51774)
    * Fix flaky `test_generate_continue_from_inputs_embeds` (MuseSpark): don't generate modality tokens (#51654)
    * [vLLM CI] Run the vLLM CI jobs on GPU (A10G) too (#51694)
    * vLLM CI: import vLLM's CPU torch shim for test_transformers, update siglip2-giant deselect (#51727)
    * Fix flaky IDEFICS `test_generate_continue_from_inputs_embeds`: force left padding (#51658)
* @remi-or
    * [CB] Separate varlen and decode batches (#51769)
    * [CB] Do not accept requests too big for the cache (#51483)
    * [CB] Add the option for the pause to release memory (#51670)
    * Fix qwen4 MTP (#51805)
    * 🚨 [CB] Measure forward passes to size the cache (#51031)

## 笔记


