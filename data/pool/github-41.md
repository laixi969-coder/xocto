---
slug: github-41
name: Chimey
builder: Code2qing
category: AI + 效率
summary_zh: 群主或社群运营者在群聊里想找回某条旧消息时，Chimey 接收群聊记录并做长期记忆检索，返回答案并附原文跳转；它还能发语音、联网搜索和自动切入群聊，也可配合代理会话总结、查询微信各群与私聊消息。
inspiration: 趋势：群聊机器人正从关键词回复走向带长期记忆和原文溯源的检索，聊天记录本身成为可查询的资产。切入：从社群运营和私域客服的“翻聊天记录找答案”环节进入，卖点是把历史消息变成可检索、可跳转原文的知识库，而非再做一个聊天助手。
summary_en: When a group owner or community operator wants to find an old message, Chimey ingests group
  chat records and performs long-term memory retrieval, returning an answer with a link back to the original
  message; it also sends voice replies, searches the web and interjects in group chats, and can pair with
  a proxy session to summarize and query WeChat group and private chats.
inspiration_en: 'Trend: group-chat bots are moving from keyword replies to retrieval with long-term memory
  and source traceability, making chat history a queryable asset. Entry: start from the community-operations
  and private-domain customer-service step of digging through chat logs for answers, selling a searchable
  knowledge base with links to original messages rather than another chat assistant.'
priority_review: false
project_type: open_source
industries:
- 社群运营
- 即时通讯
industries_en:
- community operations
- instant messaging
jobs:
- 群主或社群运营者在群聊中需要回溯旧消息时，让机器人检索历史聊天记录并定位到原消息
- 个人用户想总结和查询自己微信各群与私聊消息时，通过代理会话功能处理聊天记录
jobs_en:
- Community owners or operators who need to trace back old messages in a group chat ask the bot to retrieve
  chat history and jump to the original message
- Individuals who want to summarize and query their own WeChat group and private chats use the proxy session
  feature to process chat records
regions:
- 中国
regions_en:
- China
open_source: true
url: https://github.com/Code2qing/Chimey**
canonical_url: https://github.com/Code2qing/Chimey**
summary: "先放链接：**Github: https://github.com/Code2qing/Chimey**\r\n### 写在前面\r\n这个项目最开始是写给自己用的，两个月多来陆陆续续迭代优化，目前对一个群聊机器人来说该有的功能基本都有了，长期记忆、语音、网络搜索、自动切入等，部署和配置也力求简洁，`一键部署脚本`直接就能拉起来，目前自己数据库中已经积攒了五百多万条聊天记录没啥问题。想着自己写了这么多年代码还从来没有做过开源，不管有没有人用，放出来再说先吧\U0001F923\
  \r\n![数据库概况截图|689x117](https://dimg02.c-ctrip.com/images/01A5s12000ur711dn6567.png)\r\n我自己主要是用来提供给群友聊天用，还有就是配合`efb-telegram-master`这个项目，利用用本项目中的代理会话功能来总结、查询研究自己微信上的各个群和私聊消息（和微信互动聊天就没开发了怕南山必胜客把我摁了（\U0001F436\
  ），有兴趣的朋友可以自行研究，改十来行代码差不多就可以搞定）\r\n\r\n### 效果介绍\r\n最基本的 AI 文本聊天交互不用说，工程实现细节也不在这里说了，主要介绍一些有用的功能\r\n####\
  \ 1、带“原文跳转”的长期记忆检索\r\n记不住的事情随手一问它就能帮你找到，还可以快速定位到原消息，指哪儿打哪儿。向量检索可开可不开，cloudflare worker AI 和硅基流动都有免费模型提供，管理后台会引导你接入，每天几万条甚至数十万条消息免费方案都能覆盖\r\
  \n![检索历史消息|661x500, 100%](https://dimg02.c-ctrip.com/images/01A4n12000ur6vhwq6E80.jpg)\r\n#### 2、能看图，也能发语音\r\
  \n通过兼容协议，可接入任意 openai 兼容的 TTS 提供商，目前 fish audio s3 pro 免费，效果也挺不错的，主要是声音库很多而且还可以控制情绪标签生成语音，非常拟人化，项目中内置了几个我觉得还不错的音色模板可以一键导入。白嫖的\
  \ TTS 也挺多的，站内找一找，基本都能直接接进来。\r\n![可看图、可发语音|661x500](https://dimg02.c-ctrip.com/images/01A4z12000ur6orpjC7A7.jpg)（图片来源某位群友）\r\
  \n#### 3、懂气氛的聪明群友，知道什么时候该主动切入\r\n我对这个机器人的要求就是要他像一个待在群里的真实的群友一样，聊得火热时自动出来参与聊天接接梗啥的，有群友需要帮助时自动的去检索回答，但是又不能太傻，随便出来瞎说话，目前是自己微调了一个\
  \ jev 兼容的小模型（感兴趣的可以去 README 中看看）直接纯 CPU 来做意图判断，也可以接入其他 jev 兼容的模型进来，基于 token 成本考虑，这个功能是默认关闭的，感兴趣的可以自行研究，工程实现上的点就不在这说了，README\
  \ 中都有。\r\n![主动解决群友的求助|661x500](https://dimg02.c-ctrip.com/images/01A1912000ur722gpF322.jpg)\r\n####\
  \ 4、和音色绑定的百变人设\r\n人设可以跟语音音色多对多绑定，全程自定义，你想要的全都可以有\r\n![以上是几个预设的人设模板|504x500](https://dimg02.c-ctrip.com/images/01A3q12000ur6xohsEDC0.jpg)\r\
  \n#### 5、上手简单，部署无认知成本，运营配置灵活\r\n仓库`README`里有一键脚本，你不需要关心任何细节，无脑跟着引导走下去几分钟就能部署完成，部署完后可根据自己的需要调整各种配置（如配置\
  \ LLM 模型和语音模型等等，多种 API 格式都兼容，建议不明白的直接保持默认就可），全部都是 TG BOT 的图形化配置，大多数配置都可以全局默认兜底，各个群可以自定义。\r\n\r\n\r\n\
  ### 最后的最后\r\n写这个项目初心是为了自用，也希望能帮到大家，欢迎提 Issue / PR，如果觉得有意思可以给个 Star 支持一下就最好最好了\U0001F97A"
first_seen: '2026-12-18T01:30:14Z'
last_seen: '2026-12-18T01:30:14Z'
status: watching
sources:
- v2ex
sightings:
- source: v2ex
  url: https://github.com/Code2qing/Chimey**
  seen_at: '2026-12-18T01:30:14Z'
  metrics:
    comments: 4
  kind: product
---

# Chimey

先放链接：**Github: https://github.com/Code2qing/Chimey**
### 写在前面
这个项目最开始是写给自己用的，两个月多来陆陆续续迭代优化，目前对一个群聊机器人来说该有的功能基本都有了，长期记忆、语音、网络搜索、自动切入等，部署和配置也力求简洁，`一键部署脚本`直接就能拉起来，目前自己数据库中已经积攒了五百多万条聊天记录没啥问题。想着自己写了这么多年代码还从来没有做过开源，不管有没有人用，放出来再说先吧🤣
![数据库概况截图|689x117](https://dimg02.c-ctrip.com/images/01A5s12000ur711dn6567.png)
我自己主要是用来提供给群友聊天用，还有就是配合`efb-telegram-master`这个项目，利用用本项目中的代理会话功能来总结、查询研究自己微信上的各个群和私聊消息（和微信互动聊天就没开发了怕南山必胜客把我摁了（🐶），有兴趣的朋友可以自行研究，改十来行代码差不多就可以搞定）

### 效果介绍
最基本的 AI 文本聊天交互不用说，工程实现细节也不在这里说了，主要介绍一些有用的功能
#### 1、带“原文跳转”的长期记忆检索
记不住的事情随手一问它就能帮你找到，还可以快速定位到原消息，指哪儿打哪儿。向量检索可开可不开，cloudflare worker AI 和硅基流动都有免费模型提供，管理后台会引导你接入，每天几万条甚至数十万条消息免费方案都能覆盖
![检索历史消息|661x500, 100%](https://dimg02.c-ctrip.com/images/01A4n12000ur6vhwq6E80.jpg)
#### 2、能看图，也能发语音
通过兼容协议，可接入任意 openai 兼容的 TTS 提供商，目前 fish audio s3 pro 免费，效果也挺不错的，主要是声音库很多而且还可以控制情绪标签生成语音，非常拟人化，项目中内置了几个我觉得还不错的音色模板可以一键导入。白嫖的 TTS 也挺多的，站内找一找，基本都能直接接进来。
![可看图、可发语音|661x500](https://dimg02.c-ctrip.com/images/01A4z12000ur6orpjC7A7.jpg)（图片来源某位群友）
#### 3、懂气氛的聪明群友，知道什么时候该主动切入
我对这个机器人的要求就是要他像一个待在群里的真实的群友一样，聊得火热时自动出来参与聊天接接梗啥的，有群友需要帮助时自动的去检索回答，但是又不能太傻，随便出来瞎说话，目前是自己微调了一个 jev 兼容的小模型（感兴趣的可以去 README 中看看）直接纯 CPU 来做意图判断，也可以接入其他 jev 兼容的模型进来，基于 token 成本考虑，这个功能是默认关闭的，感兴趣的可以自行研究，工程实现上的点就不在这说了，README 中都有。
![主动解决群友的求助|661x500](https://dimg02.c-ctrip.com/images/01A1912000ur722gpF322.jpg)
#### 4、和音色绑定的百变人设
人设可以跟语音音色多对多绑定，全程自定义，你想要的全都可以有
![以上是几个预设的人设模板|504x500](https://dimg02.c-ctrip.com/images/01A3q12000ur6xohsEDC0.jpg)
#### 5、上手简单，部署无认知成本，运营配置灵活
仓库`README`里有一键脚本，你不需要关心任何细节，无脑跟着引导走下去几分钟就能部署完成，部署完后可根据自己的需要调整各种配置（如配置 LLM 模型和语音模型等等，多种 API 格式都兼容，建议不明白的直接保持默认就可），全部都是 TG BOT 的图形化配置，大多数配置都可以全局默认兜底，各个群可以自定义。


### 最后的最后
写这个项目初心是为了自用，也希望能帮到大家，欢迎提 Issue / PR，如果觉得有意思可以给个 Star 支持一下就最好最好了🥺

## 笔记


