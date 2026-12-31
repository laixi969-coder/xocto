---
slug: opus-56-和-gpt-63-发布后为什么剪辑师也有了危机感
name: Flova Koda
builder: ''
category: AI + 创作
summary_zh: 内容团队做片头动效或广告视觉合成时，原先在 AE 和 Blender 中逐帧手工搭建；Flova Koda 是桌面端工作台，调用 GPT-6.3 Astra 与 Opus 5.6
  编写 Python 动画脚本、操控三维建模并渲染 20 秒广告片段，输出可导出项目文件或渲染视频，关键帧仍需人工确认。
inspiration: 趋势：大模型从生成视频转向操控专业软件，影视后期第一次出现可被代码驱动的工作台。切入：不必做通用剪辑，从广告公司或 MCN 的片头包装动画这一窄口按条收费，而非按月订阅。
summary_en: Motion designers who manually build title sequences or VFX composites in AE/Blender can open
  Flova Koda, a desktop workstation that calls GPT-6.3 Astra and Opus 5.6 to write Python animation scripts,
  drive Blender 3D modeling, and render 20-second ad clips. Output is an exportable project or video;
  keyframes still need human review.
inspiration_en: 'LLMs are shifting from ''generating video'' to ''driving pro software,'' creating the
  first code-driven post-production desk. Entry: skip general-purpose editing; target ad-agency or MCN
  title/packaging work, billing per deliverable rather than per-seat.'
priority_review: false
project_type: new_application
industries:
- 影视后期
- 广告制作
- MCN 内容生产
industries_en:
- post-production
- advertising production
- MCN content production
jobs:
- 动效设计师
- 视频剪辑师
- 视觉合成师
jobs_en:
- motion designer
- video editor
- VFX compositor
regions: []
regions_en: []
open_source: false
url: http://www.geekpark.net/news/376029
canonical_url: https://geekpark.net/news/376029
summary: 作者｜Moonshot 编辑｜郑玄 今年 12 月，OpenAI 和 Anthropic 在发布新一代大语言模型时，不约而同地用视频制作展示了 AI 的编程能力。 OpenAI 让 GPT-6.3
  Astra 参与制作了自己的发布视频。界面动画用 Python 编写，三维模型在 Blender 里搭建，几乎整支视频都在同一个 Codex 对话里完成。Anthropic 则让 Claude Opus
  5.6 从零编写了一套流体模拟器和光照渲染器，用来制作一支 20 秒的商业广告。 过去两年，从 Sora 到 Seedance，AI 视频行业的技术竞争主要围绕视频生成模型展开。如今，大语言模型既能看懂视频，又能写代码、操作专业软件，已经可以直接参与影视后期制作。
  最近，Flova 推出了一款面向内容团队的桌面端专业 AI 剪辑工作台 Flova Koda，接入了刚刚发布的两大旗舰模型 6.3 Astra 和 Opus 5.6。这款产品我们测试下来，真的可以取代
  AE 了。 诞生于 1993 年的 Adobe After Effects（以下简称 AE），是影视后期行业制作动效和视觉合成的标准工具之一。从影视剧的片头、电视栏目的视觉包装，到商业广告里的产品动画，都能看到
  AE 的身影。 这款软件的学习门槛也相当高。据 Adobe 官方估算，仅达到 AE 中级专业认证所要求的熟练程度，通常就需要约 150 小时的学习和实操。 如今，Flova Koda 可以让一个从未接触过
  AE 的人，也能用自然语言完成专业的剪辑和后期动效制作。 如果大模型的编程能力可以让创作者绕过专业软件的学习门槛，视频后期行业几十年来积累的技术壁垒，还剩下多少？ 01 大模型学会写代码， 为什么会冲击
  AE？ Flova 是一个集成了 Seedance、可灵、Nano Banana 等主流图像和视频生成模型的 AI 视频创作平台。这次推出的 Flova Koda，又为 Flova 补上了专业剪辑和后期制作的能力。
  创作者可以把原片、脚本或者参考视频交给 Flova Koda，用自然语言提出制作需求。Agent 会根据素材内容制定剪辑方案，调用不同的模型和专业工具，在一条可编辑的多轨时间线上完成剪辑和包装。 自动生成字幕、抠像、降噪、变声，大家平时用得比较多的
  AI 剪辑功能，Flova Koda 基本都有。 我把一段剪好的横版视频拖进 Flova Koda，让它改成适合手机观看的竖版，自动识别语音、添加字幕，把值得强调的关键词做成花字，再调下音色。 其中几项功能，在我常用的剪辑软件里还需要开通会员。Flova
  Koda 一次就全部处理好了，成片可以直接发布。 但如果想给视频加上一些更复杂的动效，过去要么自己学 AE，要么就去特效网站找模板。 Flova Koda 的灵感模块很像早年间的 Final Cut
  Pro 特效素材网站。片头、转场、字效都可以直接预览，看上哪种效果，告诉 Agent 想拿它做什么就行。 Flova Koda 灵感库 内的大量特效可以直接套用、修改｜图源：Flova Koda 比如，我选了一段图片展示动画，@
  Flova Koda「把陈绮贞所有的专辑封面做成这个样式」。 我没有上传任何图片。Flova Koda 先去查了陈绮贞发行过哪些专辑，根据专辑名称搜集封面，再识别原动画中需要替换的图片，将专辑封面逐一放到对应的位置上，配上专辑名称。
  用陈绮贞的专辑封面制作的动效｜图源：作者自制 模板是别人提前设计好的。如果我想要的效果没有现成的模板呢？Flova Koda 也可以从零开始做。 我虚构了一档科技新闻栏目《极客周报》，每期用三四分钟介绍上周最值得关注的几条科技新闻。第一期的口播稿已经写好了，还缺一套栏目包装。
  我先向 Flova Koda 介绍了这档栏目的定位，并且找来了美剧《硅谷》的片头做参考。 这段片头用一座微缩城市展现了硅谷科技公司的兴衰。我希望借鉴其中 2.5D 的俯视视角，加入更多科技媒体的元素，给《极客周报》设计一个
  5 秒左右的开场。 参考《硅谷》后，Flova Koda 设计的片头｜图源：作者自制 在影视行业，创作者经常会拿着参考样片和动效师沟通，希望借鉴其中的视觉风格、镜头运动或者某个转场特效。 现在，同样的需求可以直接提给
  Flova Koda。大模型负责分析参考视频，再通过编写代码实现相应的视觉效果。这就是 Code to Video（代码生成视频）。 以《极客周报》片头用到的 2.5D 效果为例，动效师可以把平面素材分成多个图层，在
  AE 里按远近关系排布。虚拟摄影机移动时，各个图层产生视差，观众就能感受到画面的纵深。 图层的位置、镜头的运动轨迹、动画的速度变化，都可以用代码描述。AE 本身就支持用 JavaScript 表达式控制动画，动效师写几行代码，就能省去手动设置大量关键帧的工作。
  我在完成项目后，让 Flova Koda 分析和拆解项目过程｜图源：Flova Koda 随着 Coding Agent 的成熟，大模型已经能够自主编写、运行代码，甚至直接调用专业软件来完成视频制作。
  在 Flova Koda 里，Code to Video 只是 Agent 制作视频的方式之一。需要配音，Agent 可以调用语音模型；需要生成新的镜头，可以调用 Seedance、可灵等视频模型；需要制作复杂的视觉效果，还可以直接调用创作者电脑上安装的
  AE、Blender、C4D 等专业软件。 此前，剪辑行业很看重的「软件熟练度」，这层技术门槛可能要被 Flova Koda 打破了。 这两件事并不矛盾。过去，想要独立制作一段专业动效，创作者得先学会操作专业软件。如今，大模型已经可以代替创作者操作这些软件，甚至直接编写代码实现相同的视觉效果。
  AE 依然可以是专业动效的制作工具，但创作者未必还需要成为 AE 的用户。 02 给 AI 一份脚本， 它能做完多少剪辑师的工作？ Code to Video 解决了 AI 如何制作动效的问题。但在视频后期，决定什么时候使用动效、用什么样的动效来表达内容，同样是剪辑师的专业能力。
  这也是 Flova 将 Flova Koda
first_seen: '2026-12-31T02:43:24Z'
last_seen: '2026-12-31T02:43:24Z'
status: queued
sources:
- marketfeeds
sightings:
- source: marketfeeds
  url: http://www.geekpark.net/news/376029
  seen_at: '2026-12-31T02:43:24Z'
  metrics: {}
  kind: news
---

# Flova Koda

作者｜Moonshot 编辑｜郑玄 今年 12 月，OpenAI 和 Anthropic 在发布新一代大语言模型时，不约而同地用视频制作展示了 AI 的编程能力。 OpenAI 让 GPT-6.3 Astra 参与制作了自己的发布视频。界面动画用 Python 编写，三维模型在 Blender 里搭建，几乎整支视频都在同一个 Codex 对话里完成。Anthropic 则让 Claude Opus 5.6 从零编写了一套流体模拟器和光照渲染器，用来制作一支 20 秒的商业广告。 过去两年，从 Sora 到 Seedance，AI 视频行业的技术竞争主要围绕视频生成模型展开。如今，大语言模型既能看懂视频，又能写代码、操作专业软件，已经可以直接参与影视后期制作。 最近，Flova 推出了一款面向内容团队的桌面端专业 AI 剪辑工作台 Flova Koda，接入了刚刚发布的两大旗舰模型 6.3 Astra 和 Opus 5.6。这款产品我们测试下来，真的可以取代 AE 了。 诞生于 1993 年的 Adobe After Effects（以下简称 AE），是影视后期行业制作动效和视觉合成的标准工具之一。从影视剧的片头、电视栏目的视觉包装，到商业广告里的产品动画，都能看到 AE 的身影。 这款软件的学习门槛也相当高。据 Adobe 官方估算，仅达到 AE 中级专业认证所要求的熟练程度，通常就需要约 150 小时的学习和实操。 如今，Flova Koda 可以让一个从未接触过 AE 的人，也能用自然语言完成专业的剪辑和后期动效制作。 如果大模型的编程能力可以让创作者绕过专业软件的学习门槛，视频后期行业几十年来积累的技术壁垒，还剩下多少？ 01 大模型学会写代码， 为什么会冲击 AE？ Flova 是一个集成了 Seedance、可灵、Nano Banana 等主流图像和视频生成模型的 AI 视频创作平台。这次推出的 Flova Koda，又为 Flova 补上了专业剪辑和后期制作的能力。 创作者可以把原片、脚本或者参考视频交给 Flova Koda，用自然语言提出制作需求。Agent 会根据素材内容制定剪辑方案，调用不同的模型和专业工具，在一条可编辑的多轨时间线上完成剪辑和包装。 自动生成字幕、抠像、降噪、变声，大家平时用得比较多的 AI 剪辑功能，Flova Koda 基本都有。 我把一段剪好的横版视频拖进 Flova Koda，让它改成适合手机观看的竖版，自动识别语音、添加字幕，把值得强调的关键词做成花字，再调下音色。 其中几项功能，在我常用的剪辑软件里还需要开通会员。Flova Koda 一次就全部处理好了，成片可以直接发布。 但如果想给视频加上一些更复杂的动效，过去要么自己学 AE，要么就去特效网站找模板。 Flova Koda 的灵感模块很像早年间的 Final Cut Pro 特效素材网站。片头、转场、字效都可以直接预览，看上哪种效果，告诉 Agent 想拿它做什么就行。 Flova Koda 灵感库 内的大量特效可以直接套用、修改｜图源：Flova Koda 比如，我选了一段图片展示动画，@ Flova Koda「把陈绮贞所有的专辑封面做成这个样式」。 我没有上传任何图片。Flova Koda 先去查了陈绮贞发行过哪些专辑，根据专辑名称搜集封面，再识别原动画中需要替换的图片，将专辑封面逐一放到对应的位置上，配上专辑名称。 用陈绮贞的专辑封面制作的动效｜图源：作者自制 模板是别人提前设计好的。如果我想要的效果没有现成的模板呢？Flova Koda 也可以从零开始做。 我虚构了一档科技新闻栏目《极客周报》，每期用三四分钟介绍上周最值得关注的几条科技新闻。第一期的口播稿已经写好了，还缺一套栏目包装。 我先向 Flova Koda 介绍了这档栏目的定位，并且找来了美剧《硅谷》的片头做参考。 这段片头用一座微缩城市展现了硅谷科技公司的兴衰。我希望借鉴其中 2.5D 的俯视视角，加入更多科技媒体的元素，给《极客周报》设计一个 5 秒左右的开场。 参考《硅谷》后，Flova Koda 设计的片头｜图源：作者自制 在影视行业，创作者经常会拿着参考样片和动效师沟通，希望借鉴其中的视觉风格、镜头运动或者某个转场特效。 现在，同样的需求可以直接提给 Flova Koda。大模型负责分析参考视频，再通过编写代码实现相应的视觉效果。这就是 Code to Video（代码生成视频）。 以《极客周报》片头用到的 2.5D 效果为例，动效师可以把平面素材分成多个图层，在 AE 里按远近关系排布。虚拟摄影机移动时，各个图层产生视差，观众就能感受到画面的纵深。 图层的位置、镜头的运动轨迹、动画的速度变化，都可以用代码描述。AE 本身就支持用 JavaScript 表达式控制动画，动效师写几行代码，就能省去手动设置大量关键帧的工作。 我在完成项目后，让 Flova Koda 分析和拆解项目过程｜图源：Flova Koda 随着 Coding Agent 的成熟，大模型已经能够自主编写、运行代码，甚至直接调用专业软件来完成视频制作。 在 Flova Koda 里，Code to Video 只是 Agent 制作视频的方式之一。需要配音，Agent 可以调用语音模型；需要生成新的镜头，可以调用 Seedance、可灵等视频模型；需要制作复杂的视觉效果，还可以直接调用创作者电脑上安装的 AE、Blender、C4D 等专业软件。 此前，剪辑行业很看重的「软件熟练度」，这层技术门槛可能要被 Flova Koda 打破了。 这两件事并不矛盾。过去，想要独立制作一段专业动效，创作者得先学会操作专业软件。如今，大模型已经可以代替创作者操作这些软件，甚至直接编写代码实现相同的视觉效果。 AE 依然可以是专业动效的制作工具，但创作者未必还需要成为 AE 的用户。 02 给 AI 一份脚本， 它能做完多少剪辑师的工作？ Code to Video 解决了 AI 如何制作动效的问题。但在视频后期，决定什么时候使用动效、用什么样的动效来表达内容，同样是剪辑师的专业能力。 这也是 Flova 将 Flova Koda

## 笔记


