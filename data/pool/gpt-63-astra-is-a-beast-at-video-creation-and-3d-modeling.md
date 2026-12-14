---
slug: gpt-63-astra-is-a-beast-at-video-creation-and-3d-modeling
name: GPT-6.3 Astra
builder: ''
category: ''
summary_zh: OpenAI 推出新模型 GPT-6.3 Astra，在正式发布约 48 小时内展现出通过代码与静态图像生成结合以实现 2D 与 3D 动画建模的能力。此前 OpenAI 已下线专用视频模型
  Sora，此举意味着前沿大模型正通过多模态工具链协同替代单一专用视频生成管线，直接影响下游内容创作工具的工作流与技术架构。
inspiration: ''
summary_en: OpenAI launched GPT-6.3 Astra, demonstrating 2D and 3D animation and modeling capabilities
  via code execution paired with static image generation within 48 hours of general availability. Following
  OpenAI's earlier retirement of its dedicated Sora video model, this shifts the multi-modal content creation
  pipeline from standalone video models toward integrated LLM-driven generative toolchains.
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
url: https://simonwillison.net/2026/Dec/13/astra-is-a-beast/
canonical_url: https://simonwillison.net/2026/Dec/13/astra-is-a-beast
summary: 'It''s only been generally available for about 48 hours, but it''s quickly becoming apparent
  that one of the most impressive capabilities of OpenAI''s new GPT-6.3 Astra is its talent for 2D and
  3D animation and modeling. I''ll share some of my own experiments and dig into how it achieved these
  results. 2D animated AI mega-slop Matthew Berman shared his result for the prompt "Make the most AI-slop
  video you possibly can". I couldn''t resist trying that exact prompt myself. I ran it using the ChatGPT
  iOS app, in a fresh "Work" session using GPT-6.3 Astra Ultra. Here''s the resulting abomination: Astra
  evidently has a masterful understanding of the slop aesthetic. From the reasoning trace: The kitten
  got zero likes on his birthday and cried hard enough to flood Dubai. I’ve got the opening shots, and
  I’m bringing in a pelican on a bicycle for the rescue. OpenAI retired their video generation model,
  Sora, earlier this year . So how did Astra create this animated video? Unsurprisingly, the answer is
  code, combined with their static image generation model. Astra started out by using the image_gen tool
  to create several reference images. Annoyingly, that tool doesn''t expose the exact version of the'
first_seen: '2026-12-14T10:02:04Z'
last_seen: '2026-12-14T10:02:04Z'
status: market_context
sources:
- marketfeeds
sightings:
- source: marketfeeds
  url: https://simonwillison.net/2026/Dec/13/astra-is-a-beast/
  seen_at: '2026-12-14T10:02:04Z'
  metrics: {}
  kind: news
---

# GPT-6.3 Astra

It's only been generally available for about 48 hours, but it's quickly becoming apparent that one of the most impressive capabilities of OpenAI's new GPT-6.3 Astra is its talent for 2D and 3D animation and modeling. I'll share some of my own experiments and dig into how it achieved these results. 2D animated AI mega-slop Matthew Berman shared his result for the prompt "Make the most AI-slop video you possibly can". I couldn't resist trying that exact prompt myself. I ran it using the ChatGPT iOS app, in a fresh "Work" session using GPT-6.3 Astra Ultra. Here's the resulting abomination: Astra evidently has a masterful understanding of the slop aesthetic. From the reasoning trace: The kitten got zero likes on his birthday and cried hard enough to flood Dubai. I’ve got the opening shots, and I’m bringing in a pelican on a bicycle for the rescue. OpenAI retired their video generation model, Sora, earlier this year . So how did Astra create this animated video? Unsurprisingly, the answer is code, combined with their static image generation model. Astra started out by using the image_gen tool to create several reference images. Annoyingly, that tool doesn't expose the exact version of the

## 笔记


