---
slug: photopeel-decomposing-photos-into-multiple-layers
name: PhotoPeel
builder: ''
category: ''
summary_zh: 苹果公开的 PhotoPeel 是一项图像分层分解研究：把一张照片拆成可编辑的 RGBA 前景层和背景图，并通过冻结原有 RGB-VAE、用灰度图表示 alpha 遮罩来减少额外训练阶段。材料未显示独立应用、定价或用户交付流程。
inspiration: ''
summary_en: PhotoPeel, published by Apple, is image layer decomposition research that splits a photo into
  editable RGBA foreground layers and a background image. It keeps the original RGB-VAE frozen and represents
  alpha mattes as grayscale images to avoid extra training stages. The materials show no standalone application,
  pricing, or user delivery workflow.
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
url: https://machinelearning.apple.com/research/photopeel-layer-decomposition
canonical_url: https://machinelearning.apple.com/research/photopeel-layer-decomposition
summary: Image layer decomposition converts an image into editable RGBA foreground layers and a background
  image. However, pretrained diffusion models typically use VAEs that encode only RGB images. Most decomposition
  methods therefore train a specialized RGBA-VAE or an additional alpha decoder, which adds a separate
  training stage before adapting the diffusion backbone. We introduce PhotoPeel, which adapts a pretrained
  diffusion transformer for multi-layer decomposition while keeping its original RGB-VAE frozen. Representing
  each foreground alpha matte as a grayscale image allows the same VAE to…
first_seen: '2026-12-17T02:26:13Z'
last_seen: '2026-12-17T02:26:13Z'
status: market_context
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://machinelearning.apple.com/research/photopeel-layer-decomposition
  seen_at: '2026-12-17T02:26:13Z'
  metrics: {}
  kind: news
---

# PhotoPeel

Image layer decomposition converts an image into editable RGBA foreground layers and a background image. However, pretrained diffusion models typically use VAEs that encode only RGB images. Most decomposition methods therefore train a specialized RGBA-VAE or an additional alpha decoder, which adds a separate training stage before adapting the diffusion backbone. We introduce PhotoPeel, which adapts a pretrained diffusion transformer for multi-layer decomposition while keeping its original RGB-VAE frozen. Representing each foreground alpha matte as a grayscale image allows the same VAE to…

## 笔记


