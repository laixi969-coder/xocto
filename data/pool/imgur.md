---
slug: imgur
name: 灵幕
builder: KevZhi
category: AI + 效率
summary_zh: 字幕剪辑师收到客户用 Word 改过三稿的文案后，需把修订合回对应 SRT 且不能动编号和时间轴；灵幕是本地运行的 AI 字幕校对工具，接收 SRT 与修订稿，逐句比对并标出漏改及时间轴偏移位置，输出保留原始编号和时间码的修正
  SRT。
inspiration: 字幕与本地化仍是视频出海、影视后制中手工比对最重的环节，工具停留在 Aegisub 并排目检。切入：面向独立字幕组、MCN 后期或跨境电商视频团队，按交付修正 SRT 文件收费而非按席位；本地运行是隐私壁垒，不碰云端。
summary_en: Subtitle editors merge client Word revisions back into SRT files without altering numbering
  or timecodes. LingMu runs locally, diffs the revisions against the SRT, flags missed edits and timecode
  drift, and outputs a corrected file preserving original IDs.
inspiration_en: Subtitling and localization remain the most manual step in video post-production. Enter
  via independent sub groups, MCN teams, or cross-border e-commerce video crews; charge per delivered
  SRT. Local execution is the privacy moat.
priority_review: false
project_type: new_application
industries:
- 视频后期制作
- 字幕本地化
- MCN 内容生产
industries_en:
- video post-production
- subtitle localization
- MCN content production
jobs:
- 字幕剪辑师
- 本地化专员
- 视频后期制作
jobs_en:
- subtitle editor
- localization specialist
- video post-production operator
regions:
- 中国
regions_en:
- China
open_source: false
url: https://imgur.com/Hvn7o7F.png
canonical_url: https://imgur.com/Hvn7o7F.png
summary: "前段时间在 V2EX 分享了自己写的本地 AI 字幕软件「灵幕」[原帖在这里](https://v2ex.com/t/1254752)\r\n。这几天收到一封邮件，越看越觉得不对劲，发出来让大伙帮着看看。\r\
  \n\r\n![Imgur](https://imgur.com/Hvn7o7F.png)\r\n\r\n\r\n以防看不见图片，以下是邮件原文\r\n\r\n\r\n请教灵幕的字幕返修流程，改文案时怎么保留原时间轴？\r\
  \n\r\nKevZhi 你好！\r\n\r\n我做了 7 年技术，现在也负责产品，平时自己会剪视频。看到你在 V2EX 上拿几段素材比较校对时要主动改多少次，我很喜欢这个衡量方法。\r\n\r\n\
  最近看到一份海外委托，客户在 Word 里改了三份文稿，要求把修改合回对应的 SRT，字幕编号和时间轴都不能动。灵幕已经能提示相似错误，我很好奇，遇到这种二次改稿，你会怎么检查有没有漏改、有没有误动时间轴？\r\
  \n\r\n我做了一个只有 8 句字幕的模拟样例。如果你感兴趣，我很乐意发来一起看看。谢谢！\r\n\r\n*******\r\n\r\n第一眼扫过去其实没啥毛病，没链接没附件，语气也挺客气。但多看两遍，整封邮件就是那种粗看挺合理、细看哪哪都对不上的感觉：\r\
  \n\r\n开头那句自我介绍，「7 年技术、现在负责产品、平时自己剪视频」，短短一句话把我现在的身份全踩中了。但具体做什么技术、什么产品一个字没提，就硬报了个 7 年，像专门照着我画像凑出来的。\r\n\
  \r\n整封邮件看下来，也完全感觉不到他真的用过「灵幕」。他提的校对次数测法、相似错误提示，全是我原帖里写过的东西，照着帖子看一遍就能写出来。\r\n\r\n问题本身也挺别扭。说是「最近看到一份海外委托」——只是看到个单子，就专门去研究、自己造样例，还摸到我邮箱来请教，有点用力过猛了。再说技术上，灵幕的相似错误提示是顺着改过的错别字找同类，他问的是\
  \ Word 改完合回 SRT 怎么保时间轴，这俩压根不挨着。而且为啥要用 word？真干了 7 年技术，查个 SRT 有没有误动时间轴，写两行脚本 diff 一下不就完了，哪用得着专门发邮件问人。\r\
  \n\r\n最让我警觉的是最后一句。他说做了一个「只有 8 句字幕的模拟样例」——且不说 8 句字幕压根测不出什么实际问题、解决不了任何东西，真就 8 句话，直接贴在邮件正文里不就完了？非要问我感不感兴趣，等我回一句「发来看看」。只要我回了，下一封他发\
  \ Word、SRT 甚至压缩包过来就都很自然了，而且因为是自己开口要的，收到附件时警惕性天然就会降低。\r\n\r\n先打窝拉近距离、再高抬你激发你好奇心给你下饵、再让你主动上钩\r\n\r\n以前搞这种精准钓鱼还得人工扒资料，现在直接拿\
  \ AI 爬一下公开帖子就能批量生成，第一封邮件干干净净，纯为了骗你回复要附件。V2EX 上发作品的独立开发者不少，技术栈、联系方式基本都是明牌，主力机里又躺着源码、证书、API Key 甚至更新分发权限，价值都很高，真被盯上非常麻烦的。\r\
  \n\r\n发出来主要是想问问大伙，在 V2EX 分享完作品后有没有收到过类似的邮件？也顺便给各位提个醒，平时收到这种陌生邮件多留个心眼，提高警惕，免得被骗或者中招。"
first_seen: '2026-12-31T02:42:53Z'
last_seen: '2026-12-31T02:42:54Z'
status: watching
sources:
- v2ex
- hackernews
sightings:
- source: v2ex
  url: https://imgur.com/Hvn7o7F.png
  seen_at: '2026-12-31T02:42:53Z'
  metrics:
    comments: 5
  kind: product
- source: hackernews
  url: https://imgur.com/a/3YQon9a
  seen_at: '2026-12-31T02:42:54Z'
  metrics:
    points: 114
    comments: 87
  kind: news
---

# 灵幕

前段时间在 V2EX 分享了自己写的本地 AI 字幕软件「灵幕」[原帖在这里](https://v2ex.com/t/1254752)
。这几天收到一封邮件，越看越觉得不对劲，发出来让大伙帮着看看。

![Imgur](https://imgur.com/Hvn7o7F.png)


以防看不见图片，以下是邮件原文


请教灵幕的字幕返修流程，改文案时怎么保留原时间轴？

KevZhi 你好！

我做了 7 年技术，现在也负责产品，平时自己会剪视频。看到你在 V2EX 上拿几段素材比较校对时要主动改多少次，我很喜欢这个衡量方法。

最近看到一份海外委托，客户在 Word 里改了三份文稿，要求把修改合回对应的 SRT，字幕编号和时间轴都不能动。灵幕已经能提示相似错误，我很好奇，遇到这种二次改稿，你会怎么检查有没有漏改、有没有误动时间轴？

我做了一个只有 8 句字幕的模拟样例。如果你感兴趣，我很乐意发来一起看看。谢谢！

*******

第一眼扫过去其实没啥毛病，没链接没附件，语气也挺客气。但多看两遍，整封邮件就是那种粗看挺合理、细看哪哪都对不上的感觉：

开头那句自我介绍，「7 年技术、现在负责产品、平时自己剪视频」，短短一句话把我现在的身份全踩中了。但具体做什么技术、什么产品一个字没提，就硬报了个 7 年，像专门照着我画像凑出来的。

整封邮件看下来，也完全感觉不到他真的用过「灵幕」。他提的校对次数测法、相似错误提示，全是我原帖里写过的东西，照着帖子看一遍就能写出来。

问题本身也挺别扭。说是「最近看到一份海外委托」——只是看到个单子，就专门去研究、自己造样例，还摸到我邮箱来请教，有点用力过猛了。再说技术上，灵幕的相似错误提示是顺着改过的错别字找同类，他问的是 Word 改完合回 SRT 怎么保时间轴，这俩压根不挨着。而且为啥要用 word？真干了 7 年技术，查个 SRT 有没有误动时间轴，写两行脚本 diff 一下不就完了，哪用得着专门发邮件问人。

最让我警觉的是最后一句。他说做了一个「只有 8 句字幕的模拟样例」——且不说 8 句字幕压根测不出什么实际问题、解决不了任何东西，真就 8 句话，直接贴在邮件正文里不就完了？非要问我感不感兴趣，等我回一句「发来看看」。只要我回了，下一封他发 Word、SRT 甚至压缩包过来就都很自然了，而且因为是自己开口要的，收到附件时警惕性天然就会降低。

先打窝拉近距离、再高抬你激发你好奇心给你下饵、再让你主动上钩

以前搞这种精准钓鱼还得人工扒资料，现在直接拿 AI 爬一下公开帖子就能批量生成，第一封邮件干干净净，纯为了骗你回复要附件。V2EX 上发作品的独立开发者不少，技术栈、联系方式基本都是明牌，主力机里又躺着源码、证书、API Key 甚至更新分发权限，价值都很高，真被盯上非常麻烦的。

发出来主要是想问问大伙，在 V2EX 分享完作品后有没有收到过类似的邮件？也顺便给各位提个醒，平时收到这种陌生邮件多留个心眼，提高警惕，免得被骗或者中招。

## 笔记


