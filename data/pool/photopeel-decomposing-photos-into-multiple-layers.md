---
slug: photopeel-decomposing-photos-into-multiple-layers
name: 'PhotoPeel: Decomposing Photos into Multiple Layers'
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
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://machinelearning.apple.com/research/photopeel-layer-decomposition
  seen_at: '2026-12-17T02:26:13Z'
  metrics: {}
  kind: news
---

# PhotoPeel: Decomposing Photos into Multiple Layers

Image layer decomposition converts an image into editable RGBA foreground layers and a background image. However, pretrained diffusion models typically use VAEs that encode only RGB images. Most decomposition methods therefore train a specialized RGBA-VAE or an additional alpha decoder, which adds a separate training stage before adapting the diffusion backbone. We introduce PhotoPeel, which adapts a pretrained diffusion transformer for multi-layer decomposition while keeping its original RGB-VAE frozen. Representing each foreground alpha matte as a grayscale image allows the same VAE to…

## 笔记


