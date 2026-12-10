---
slug: microsoft-semantic-kernel-python-1480
name: 'microsoft/semantic-kernel: python-1.48.0'
builder: microsoft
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
url: https://github.com/microsoft/semantic-kernel/releases/tag/python-1.48.0
canonical_url: https://github.com/microsoft/semantic-kernel/releases/tag/python-1.48.0
summary: '## Python compatibility


  Requires Python 3.11 or later. CI covers Python 3.11 through 3.14.


  This release includes Python fixes and dependency updates. The generated changelog also includes changes
  to other SDKs.

  ## What''s Changed

  * .Net: Bump package version to 1.82.0 by @rogerbarreto in https://github.com/microsoft/semantic-kernel/pull/14721

  * .Net: Improve OpenAPI uri validation by @westey-m in https://github.com/microsoft/semantic-kernel/pull/14761

  * Python: Reject tool call arguments for parameters with include_in_function_choices=False by @eavanvalkenburg
  in https://github.com/microsoft/semantic-kernel/pull/14774

  * .Net: Update package versions for next release by @rhurey in https://github.com/microsoft/semantic-kernel/pull/14783

  * Python: fix(python): check the full download path in SessionsPythonTool by @westey-m in https://github.com/microsoft/semantic-kernel/pull/14791

  * .Net: Update Aspire packages to latest v13 versions by @westey-m in https://github.com/microsoft/semantic-kernel/pull/14820

  * Python: docs: remove duplicated words in comments, samples, and ADRs by @ninglinLiu in https://github.com/microsoft/semantic-kernel/pull/14758

  * Update .NET SDK to 10.0.404 by @SergeyMenshykh in https://github.com/microsoft/semantic-kernel/pull/14840

  * .Net & Python: Temporarily disable integration tests that need Azure login by @westey-m in https://github.com/microsoft/semantic-kernel/pull/14860

  * Update ProcessFramework sample dependencies by @westey-m in https://github.com/microsoft/semantic-kernel/pull/14831

  * Fix Python CI and replace pull_request_target workflows by @eavanvalkenburg in https://github.com/microsoft/semantic-kernel/pull/14945

  * Python: Fix VolatileMemoryStore ignoring with_embeddings=False in get_batch and get_nearest_matches
  by @VANDRANKI in https://github.com/microsoft/semantic-kernel/pull/14524

  * Python: Stream a final answer when the auto invoke limit is reached by @chaitanya0305 in https://github.com/microsoft/semantic-kernel/pull/14912

  * Python: pass explicit None to optional kernel function parameters unchanged by @anubhavlal07 in https://github.com/microsoft/semantic-kernel/pull/14764

  * Python: fix text_chunker''s never-true split flag so the separator-tier loop can stop early by @DZH166
  in https://github.com/microsoft/semantic-kernel/pull/14795

  * Python: fix(contents): preserve AudioContent and BinaryContent in ChatMessageContent.from_element
  (#14824) by @halcyon-past in https://github.com/microsoft/semantic-kernel/pull/14825

  * Python: report the effective settings model id on every streamed OpenAI chunk by @basil-k-aji-dev
  in https://github.com/microsoft/semantic-kernel/pull/14875

  * Python: Do not repeat tool call text in the final ChatCompletionAgent streaming message by @chaitanya0305
  in https://github.com/microsoft/semantic-kernel/pull/14919

  * Python: preserve shared extension data when overriding prompt settings by @Twiink in https://github.com/microsoft/semantic-kernel/pull/14854

  * Python: return empty embeddings for empty input batches by @Twiink in https://github.com/microsoft/semantic-kernel/pull/14855

  * Python: Encode Brave search filter values only once by @anishmehta24 in https://github.com/microsoft/semantic-kernel/pull/14932

  * Python: Preserve the system message when reducing group-chat history by @Shy7777 in https://github.com/microsoft/semantic-kernel/pull/14943

  * Python: keep NVIDIA embedding input type overrides local by @Twiink in https://github.com/microsoft/semantic-kernel/pull/14858

  * Python: fix: preserve tool call correlation ids across XML round-trip by @feiiiiii5 in https://github.com/microsoft/semantic-kernel/pull/14870

  * Python: Preserve metadata when merging streaming text content by @roli-lpci in https://github.com/microsoft/semantic-kernel/pull/14287

  * Python: Preserve messages when replacing chat history from itself by @YaoxinHuang in https://github.com/microsoft/semantic-kernel/pull/14465

  * Python: Decode the rendered prompt before streaming it to a text completion service by @chaitanya0305
  in https://github.com/microsoft/semantic-kernel/pull/14917

  * Python: return NotImplemented for unsupported operands in CompletionUsage.__add__ by @hardikkaurani
  in https://github.com/microsoft/semantic-kernel/pull/14707

  * Python: Fix repetition_penalty and length_penalty ranges in OnnxGenAIPromptExecutionSettings by @14H034160212
  in https://github.com/microsoft/semantic-kernel/pull/14738

  * Python: Fix presence_penalty, frequency_penalty and n ranges in MistralAIChatPromptExecutionSettings
  by @14H034160212 in https://github.com/microsoft/semantic-kernel/pull/14741

  * Python: Allow output_dimensionality above 768 in GoogleAIEmbeddingPromptExecutionSettings by @14H034160212
  in https://github.com/microsoft/semantic-kernel/pull/14742

  * Python: Keep the plugin name on Ollama assistant tool calls by @Shizoqua in https://github.com/microsoft/semantic-kernel/pull/14749

  * Python: use storage names for Redis search return fields and decode aliased vectors (#14753) by @wasim-builds
  in https://github.com/microsoft/semantic-kernel/pull/14766

  * .Net: Use shared URL and path validation helpers in WebFileDownload, SessionsPython and Document plugins
  by @westey-m in https://github.com/microsoft/semantic-kernel/pull/14947

  * .Net: fix: apply OpenAPI URL validation options and parameter filters consistently by @baywet in https://github.com/microsoft/semantic-kernel/pull/14830

  * Python: Fix FunctionResult.__str__ rendering falsy values (0, False, 0.0) as empty string by @sohumt123
  in https://github.com/microsoft/semantic-kernel/pull/14162

  * Python: Map NoneType to JSON Schema "null" instead of "object" in schema builder by @LeSingh1 in https://github.com/microsoft/semantic-kernel/pull/14155

  * Python: handle empty NVIDIA embedding batches by @Twiink in https://github.com/microsoft/semantic-kernel/pull/14859

  * Python: Preserve message status in chat history XML by @Jokasa7 in https://github.com/microsoft/semantic-kernel/pull/14453

  * Python: fix {{range}} handlebars helper crashing on consecutive invalid args by @Osamaali313 in https://github.com/microsoft/semantic-kernel/pull/14120

  * Python: consume local process inputs before awaiting step invocations by @remote-controlled-man in
  https://github.com/microsoft/semantic-kernel/pull/14760

  * Python: fix(python): preserve zero MCP streamable HTTP timeouts by @jstar0 in https://github.com/microsoft/semantic-kernel/pull/14288

  * .Net: Python: fix: align IPv6 address classification across SDKs by @baywet in https://github.com/microsoft/semantic-kernel/pull/14817

  * .Net: Fix serialization of `OpenAIPromptExecutionSettings` with `System.Type` in `ResponseFormat`
  by @shethaadit in https://github.com/microsoft/semantic-kernel/pull/13116

  * .Net: Support reasoning effort none for OpenAI by @cyh0530 in https://github.com/microsoft/semantic-kernel/pull/13410

  * CI: remove Python Azure DevOps release triggers by @eavanvalkenburg in https://github.com/microsoft/semantic-kernel/pull/14983

  * .Net: fix: reject OpenAPI hostname requests on targets without address binding by @baywet in https://github.com/microsoft/semantic-kernel/pull/14986

  * ci: removes java team from code owners by @baywet in https://github.com/microsoft/semantic-kernel/pull/14991

  * Python: Prepare 1.48.0 release by @eavanvalkenburg in https://github.com/microsoft/semantic-kernel/pull/15015


  ## New Contributors

  * @rhurey made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14783

  * @ninglinLiu made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14758

  * @chaitanya0305 made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14912

  * @anubhavlal07 made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14764

  * @DZH166 made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14795

  * @halcyon-past made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14825

  * @basil-k-aji-dev made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14875

  * @Twiink made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14854

  * @Shy7777 made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14943

  * @YaoxinHuang made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14465

  * @14H034160212 made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14738

  * @Shizoqua made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14749

  * @sohumt123 made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14162

  * @LeSingh1 made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14155

  * @Jokasa7 made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14453

  * @Osamaali313 made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14120

  * @remote-controlled-man made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14760

  * @cyh0530 made their first contribution in https://github.com/microsoft/semantic-kernel/pull/13410


  **Full Changelog**: https://github.com/microsoft/semantic-kernel/compare/python-1.47.0...python-1.48.0'
first_seen: '2026-12-09T06:46:25Z'
last_seen: '2026-12-10T10:24:57Z'
status: pending_filter
sources:
- github
sightings:
- source: github
  url: https://github.com/microsoft/semantic-kernel/releases/tag/python-1.48.0
  seen_at: '2026-12-10T10:24:57Z'
  metrics:
    reactions: 2
  kind: news
---

# microsoft/semantic-kernel: python-1.48.0

## Python compatibility

Requires Python 3.11 or later. CI covers Python 3.11 through 3.14.

This release includes Python fixes and dependency updates. The generated changelog also includes changes to other SDKs.
## What's Changed
* .Net: Bump package version to 1.82.0 by @rogerbarreto in https://github.com/microsoft/semantic-kernel/pull/14721
* .Net: Improve OpenAPI uri validation by @westey-m in https://github.com/microsoft/semantic-kernel/pull/14761
* Python: Reject tool call arguments for parameters with include_in_function_choices=False by @eavanvalkenburg in https://github.com/microsoft/semantic-kernel/pull/14774
* .Net: Update package versions for next release by @rhurey in https://github.com/microsoft/semantic-kernel/pull/14783
* Python: fix(python): check the full download path in SessionsPythonTool by @westey-m in https://github.com/microsoft/semantic-kernel/pull/14791
* .Net: Update Aspire packages to latest v13 versions by @westey-m in https://github.com/microsoft/semantic-kernel/pull/14820
* Python: docs: remove duplicated words in comments, samples, and ADRs by @ninglinLiu in https://github.com/microsoft/semantic-kernel/pull/14758
* Update .NET SDK to 10.0.404 by @SergeyMenshykh in https://github.com/microsoft/semantic-kernel/pull/14840
* .Net & Python: Temporarily disable integration tests that need Azure login by @westey-m in https://github.com/microsoft/semantic-kernel/pull/14860
* Update ProcessFramework sample dependencies by @westey-m in https://github.com/microsoft/semantic-kernel/pull/14831
* Fix Python CI and replace pull_request_target workflows by @eavanvalkenburg in https://github.com/microsoft/semantic-kernel/pull/14945
* Python: Fix VolatileMemoryStore ignoring with_embeddings=False in get_batch and get_nearest_matches by @VANDRANKI in https://github.com/microsoft/semantic-kernel/pull/14524
* Python: Stream a final answer when the auto invoke limit is reached by @chaitanya0305 in https://github.com/microsoft/semantic-kernel/pull/14912
* Python: pass explicit None to optional kernel function parameters unchanged by @anubhavlal07 in https://github.com/microsoft/semantic-kernel/pull/14764
* Python: fix text_chunker's never-true split flag so the separator-tier loop can stop early by @DZH166 in https://github.com/microsoft/semantic-kernel/pull/14795
* Python: fix(contents): preserve AudioContent and BinaryContent in ChatMessageContent.from_element (#14824) by @halcyon-past in https://github.com/microsoft/semantic-kernel/pull/14825
* Python: report the effective settings model id on every streamed OpenAI chunk by @basil-k-aji-dev in https://github.com/microsoft/semantic-kernel/pull/14875
* Python: Do not repeat tool call text in the final ChatCompletionAgent streaming message by @chaitanya0305 in https://github.com/microsoft/semantic-kernel/pull/14919
* Python: preserve shared extension data when overriding prompt settings by @Twiink in https://github.com/microsoft/semantic-kernel/pull/14854
* Python: return empty embeddings for empty input batches by @Twiink in https://github.com/microsoft/semantic-kernel/pull/14855
* Python: Encode Brave search filter values only once by @anishmehta24 in https://github.com/microsoft/semantic-kernel/pull/14932
* Python: Preserve the system message when reducing group-chat history by @Shy7777 in https://github.com/microsoft/semantic-kernel/pull/14943
* Python: keep NVIDIA embedding input type overrides local by @Twiink in https://github.com/microsoft/semantic-kernel/pull/14858
* Python: fix: preserve tool call correlation ids across XML round-trip by @feiiiiii5 in https://github.com/microsoft/semantic-kernel/pull/14870
* Python: Preserve metadata when merging streaming text content by @roli-lpci in https://github.com/microsoft/semantic-kernel/pull/14287
* Python: Preserve messages when replacing chat history from itself by @YaoxinHuang in https://github.com/microsoft/semantic-kernel/pull/14465
* Python: Decode the rendered prompt before streaming it to a text completion service by @chaitanya0305 in https://github.com/microsoft/semantic-kernel/pull/14917
* Python: return NotImplemented for unsupported operands in CompletionUsage.__add__ by @hardikkaurani in https://github.com/microsoft/semantic-kernel/pull/14707
* Python: Fix repetition_penalty and length_penalty ranges in OnnxGenAIPromptExecutionSettings by @14H034160212 in https://github.com/microsoft/semantic-kernel/pull/14738
* Python: Fix presence_penalty, frequency_penalty and n ranges in MistralAIChatPromptExecutionSettings by @14H034160212 in https://github.com/microsoft/semantic-kernel/pull/14741
* Python: Allow output_dimensionality above 768 in GoogleAIEmbeddingPromptExecutionSettings by @14H034160212 in https://github.com/microsoft/semantic-kernel/pull/14742
* Python: Keep the plugin name on Ollama assistant tool calls by @Shizoqua in https://github.com/microsoft/semantic-kernel/pull/14749
* Python: use storage names for Redis search return fields and decode aliased vectors (#14753) by @wasim-builds in https://github.com/microsoft/semantic-kernel/pull/14766
* .Net: Use shared URL and path validation helpers in WebFileDownload, SessionsPython and Document plugins by @westey-m in https://github.com/microsoft/semantic-kernel/pull/14947
* .Net: fix: apply OpenAPI URL validation options and parameter filters consistently by @baywet in https://github.com/microsoft/semantic-kernel/pull/14830
* Python: Fix FunctionResult.__str__ rendering falsy values (0, False, 0.0) as empty string by @sohumt123 in https://github.com/microsoft/semantic-kernel/pull/14162
* Python: Map NoneType to JSON Schema "null" instead of "object" in schema builder by @LeSingh1 in https://github.com/microsoft/semantic-kernel/pull/14155
* Python: handle empty NVIDIA embedding batches by @Twiink in https://github.com/microsoft/semantic-kernel/pull/14859
* Python: Preserve message status in chat history XML by @Jokasa7 in https://github.com/microsoft/semantic-kernel/pull/14453
* Python: fix {{range}} handlebars helper crashing on consecutive invalid args by @Osamaali313 in https://github.com/microsoft/semantic-kernel/pull/14120
* Python: consume local process inputs before awaiting step invocations by @remote-controlled-man in https://github.com/microsoft/semantic-kernel/pull/14760
* Python: fix(python): preserve zero MCP streamable HTTP timeouts by @jstar0 in https://github.com/microsoft/semantic-kernel/pull/14288
* .Net: Python: fix: align IPv6 address classification across SDKs by @baywet in https://github.com/microsoft/semantic-kernel/pull/14817
* .Net: Fix serialization of `OpenAIPromptExecutionSettings` with `System.Type` in `ResponseFormat` by @shethaadit in https://github.com/microsoft/semantic-kernel/pull/13116
* .Net: Support reasoning effort none for OpenAI by @cyh0530 in https://github.com/microsoft/semantic-kernel/pull/13410
* CI: remove Python Azure DevOps release triggers by @eavanvalkenburg in https://github.com/microsoft/semantic-kernel/pull/14983
* .Net: fix: reject OpenAPI hostname requests on targets without address binding by @baywet in https://github.com/microsoft/semantic-kernel/pull/14986
* ci: removes java team from code owners by @baywet in https://github.com/microsoft/semantic-kernel/pull/14991
* Python: Prepare 1.48.0 release by @eavanvalkenburg in https://github.com/microsoft/semantic-kernel/pull/15015

## New Contributors
* @rhurey made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14783
* @ninglinLiu made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14758
* @chaitanya0305 made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14912
* @anubhavlal07 made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14764
* @DZH166 made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14795
* @halcyon-past made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14825
* @basil-k-aji-dev made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14875
* @Twiink made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14854
* @Shy7777 made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14943
* @YaoxinHuang made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14465
* @14H034160212 made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14738
* @Shizoqua made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14749
* @sohumt123 made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14162
* @LeSingh1 made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14155
* @Jokasa7 made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14453
* @Osamaali313 made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14120
* @remote-controlled-man made their first contribution in https://github.com/microsoft/semantic-kernel/pull/14760
* @cyh0530 made their first contribution in https://github.com/microsoft/semantic-kernel/pull/13410

**Full Changelog**: https://github.com/microsoft/semantic-kernel/compare/python-1.47.0...python-1.48.0

## 笔记


