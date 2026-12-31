---
slug: github-49
name: EVEngine
builder: sunxfancy
category: AI + 开发
summary_zh: 面向独立游戏开发者的 C++20 开源引擎，支持 2D/3D 混合场景与物理模拟。设计目标是让 AI 编程代理直接驱动引擎完成端到端功能（如为角色添加攻击动画），而非仅输出需人工拼装的代码片段。项目处于早期，尚无公开定价或用户规模数据。
inspiration: 趋势：游戏引擎正从'人写脚本、引擎执行'转向'AI 代理直接操作引擎状态'，底层运行时需为 AI 设计原生接口。切入：从独立开发者'加一个功能要改十个文件'的痛点入手，做 AI
  原生引擎运行时，按引擎授权或 AI 调用次数收费。
summary_en: C++20 open-source game engine by an indie developer, supporting 2D/3D hybrid scenes and physics.
  Designed so AI coding agents can directly drive engine features end-to-end (e.g., adding an attack animation)
  instead of emitting raw snippets. Early stage; no public pricing or user metrics.
inspiration_en: 'Trend: engines are shifting from human-scripted to AI-agent-native runtimes. Entry: target
  indie devs facing ''one feature, ten file edits'' by building an AI-native engine runtime; monetize
  via engine licensing or per-AI-call billing.'
priority_review: false
project_type: open_source
industries:
- 游戏开发
industries_en:
- Game Development
jobs:
- 独立游戏开发者
- 小型游戏团队程序员
jobs_en:
- Indie game developer
- Small team game programmer
regions:
- 中国大陆
regions_en:
- Mainland China
open_source: true
url: https://github.com/EVEngine/EVEngine
canonical_url: https://github.com/EVEngine/EVEngine
summary: "我正在开发一个 C++20 构建的 AI 游戏引擎，做游戏引擎这件事，多少有点吃力不讨好。市面上已经有了 Unity、Unreal、Godot，开源的游戏引擎也有一大堆。自己花几年时间写出来的东西，可能还不如人家十年前的版本。\r\
  \n\r\n但我一直想要一款适合自己的游戏引擎。\r\n\r\n我很喜欢 LÖVE（Love2D）。作为一个程序员，我觉得它的设计非常舒服。打开自己喜欢的代码编辑器，写几行 Lua，加载一张图片，处理一下键盘输入，一个简单的游戏就跑起来了。\r\
  \n\r\n游戏怎么组织，用什么架构，怎么管理资源，都由我自己决定。\r\n\r\n可惜 LÖVE 主要面向 2D 游戏。我又比较贪心，既想保留这种简单的开发方式，又想用上现代游戏引擎的 3D 渲染、光照、阴影、物理模拟，甚至想在同一个场景里混合使用\
  \ 2D 和 3D。\r\n\r\n这是我四年前想做 EVEngine 的原因。项目仓库：https://github.com/EVEngine/EVEngine\r\n\r\n后来，AI 编程的出现，让我对游戏引擎有了一些新的想法。\r\
  \n用 AI 开发游戏，为什么这么麻烦？\r\n我尝试过用 AI 配合 Godot 开发游戏，也试过通过 MCP 让 AI 操作编辑器。\r\n\r\n实际用下来，我发现 AI 写代码已经相当不错了，但让它独立完成一个游戏功能，依然很费劲。\r\
  \n\r\n比如，我想给一个角色增加攻击动作。AI 可以很快写出攻击逻辑，但接下来还要修改场景、配置动画、调整碰撞体、关联资源，最后运行游戏，看看效果对不对。\r\n\r\n这些操作对熟悉编辑器的人来说很简单。选中一个节点，拖一个资源，改几个参数，可能十几秒就完成了。换成\
  \ AI，却需要反复查询场景结构，调用工具，检查返回结果。\r\n\r\n有时候折腾半天，我自己早就改完了。\r\n\r\n当然，可以继续完善 MCP，给它增加更多接口。但我后来想，既然 AI 最擅长的事情就是读写代码，为什么不干脆让整个游戏都可以通过代码来控制？\r\
  \n假如游戏引擎从一开始就考虑 AI\r\n现在大部分游戏引擎的编辑器都是为人设计的，这很合理。人擅长观察画面，使用鼠标拖拽，通过直觉调整物体的位置。\r\n\r\nAI 的习惯就完全不同了。\r\n\
  \r\n它可以很快读完几十个源文件，搜索整个工程，批量修改代码，编写测试，然后根据运行结果继续修改。\r\n\r\n我希望游戏引擎能充分利用这些能力。\r\n\r\n在 EVEngine 里，我尽量让游戏的各项功能都可以通过脚本完成。创建场景、加载模型、设置材质、控制摄像机、播放动画、绘制界面，都可以直接写在代码里。\r\
  \n\r\n这样一来，AI 可以像开发普通软件一样开发游戏。它可以使用自己熟悉的代码搜索、版本管理和调试工具。开发者也可以继续使用 VSCode、Vim，或者任何自己喜欢的编辑器。\r\n\r\n至于可视化编辑器，我当然也需要。摆放几百棵树的时候，我可不想手写几百个坐标。\r\
  \n\r\n只是我希望，凡是编辑器能做到的事情，脚本也能做到。\r\n我还想同时用好几个 AI，一同开发，为此，我还专门为很多编辑操作设计了事务系统和可撤销的历史系统。\r\n\r\n最重要的是，我给游戏引擎の\
  \ MCP 服务器加上调试功能，有完整的异常处理能力和查询内部渲染状态的能力。这回多模态模型可以发挥最大能力来直接调试游戏和 shader 了。\r\n\r\n我还试着增加了一下 AI 玩游戏和反馈的实验，不过这些都还在探索阶段。\r\
  \n\r\n自己做这些东西还是很吃力的，哪怕有 AI 帮忙。如果有谁有兴趣，欢迎来贡献代码，更欢迎朋友们测试和反馈。\r\n\r\n另外，这个游戏引擎也用到之前我自己设计和开发的一系列 C++库，这些库也都需要有人来维护：\r\
  \n一款现代的 C++测试框架 https://github.com/sunxfancy/zeroerr\r\n高性能的 C++ECS 系统 https://github.com/sunxfancy/ECS.hpp\r\
  \nVulkan 的验证和便利调用层 https://github.com/sunxfancy/VKBuilder\r\nheader-only 的 IK 反向动力学计算库 https://github.com/sunxfancy/ik.hpp\r\
  \n\r\n欢迎朋友们测试和贡献代码，给与问题反馈。"
first_seen: '2026-12-31T02:42:53Z'
last_seen: '2026-12-31T02:42:53Z'
status: watching
sources:
- v2ex
sightings:
- source: v2ex
  url: https://github.com/EVEngine/EVEngine
  seen_at: '2026-12-31T02:42:53Z'
  metrics:
    comments: 9
  kind: product
---

# EVEngine

我正在开发一个 C++20 构建的 AI 游戏引擎，做游戏引擎这件事，多少有点吃力不讨好。市面上已经有了 Unity、Unreal、Godot，开源的游戏引擎也有一大堆。自己花几年时间写出来的东西，可能还不如人家十年前的版本。

但我一直想要一款适合自己的游戏引擎。

我很喜欢 LÖVE（Love2D）。作为一个程序员，我觉得它的设计非常舒服。打开自己喜欢的代码编辑器，写几行 Lua，加载一张图片，处理一下键盘输入，一个简单的游戏就跑起来了。

游戏怎么组织，用什么架构，怎么管理资源，都由我自己决定。

可惜 LÖVE 主要面向 2D 游戏。我又比较贪心，既想保留这种简单的开发方式，又想用上现代游戏引擎的 3D 渲染、光照、阴影、物理模拟，甚至想在同一个场景里混合使用 2D 和 3D。

这是我四年前想做 EVEngine 的原因。项目仓库：https://github.com/EVEngine/EVEngine

后来，AI 编程的出现，让我对游戏引擎有了一些新的想法。
用 AI 开发游戏，为什么这么麻烦？
我尝试过用 AI 配合 Godot 开发游戏，也试过通过 MCP 让 AI 操作编辑器。

实际用下来，我发现 AI 写代码已经相当不错了，但让它独立完成一个游戏功能，依然很费劲。

比如，我想给一个角色增加攻击动作。AI 可以很快写出攻击逻辑，但接下来还要修改场景、配置动画、调整碰撞体、关联资源，最后运行游戏，看看效果对不对。

这些操作对熟悉编辑器的人来说很简单。选中一个节点，拖一个资源，改几个参数，可能十几秒就完成了。换成 AI，却需要反复查询场景结构，调用工具，检查返回结果。

有时候折腾半天，我自己早就改完了。

当然，可以继续完善 MCP，给它增加更多接口。但我后来想，既然 AI 最擅长的事情就是读写代码，为什么不干脆让整个游戏都可以通过代码来控制？
假如游戏引擎从一开始就考虑 AI
现在大部分游戏引擎的编辑器都是为人设计的，这很合理。人擅长观察画面，使用鼠标拖拽，通过直觉调整物体的位置。

AI 的习惯就完全不同了。

它可以很快读完几十个源文件，搜索整个工程，批量修改代码，编写测试，然后根据运行结果继续修改。

我希望游戏引擎能充分利用这些能力。

在 EVEngine 里，我尽量让游戏的各项功能都可以通过脚本完成。创建场景、加载模型、设置材质、控制摄像机、播放动画、绘制界面，都可以直接写在代码里。

这样一来，AI 可以像开发普通软件一样开发游戏。它可以使用自己熟悉的代码搜索、版本管理和调试工具。开发者也可以继续使用 VSCode、Vim，或者任何自己喜欢的编辑器。

至于可视化编辑器，我当然也需要。摆放几百棵树的时候，我可不想手写几百个坐标。

只是我希望，凡是编辑器能做到的事情，脚本也能做到。
我还想同时用好几个 AI，一同开发，为此，我还专门为很多编辑操作设计了事务系统和可撤销的历史系统。

最重要的是，我给游戏引擎の MCP 服务器加上调试功能，有完整的异常处理能力和查询内部渲染状态的能力。这回多模态模型可以发挥最大能力来直接调试游戏和 shader 了。

我还试着增加了一下 AI 玩游戏和反馈的实验，不过这些都还在探索阶段。

自己做这些东西还是很吃力的，哪怕有 AI 帮忙。如果有谁有兴趣，欢迎来贡献代码，更欢迎朋友们测试和反馈。

另外，这个游戏引擎也用到之前我自己设计和开发的一系列 C++库，这些库也都需要有人来维护：
一款现代的 C++测试框架 https://github.com/sunxfancy/zeroerr
高性能的 C++ECS 系统 https://github.com/sunxfancy/ECS.hpp
Vulkan 的验证和便利调用层 https://github.com/sunxfancy/VKBuilder
header-only 的 IK 反向动力学计算库 https://github.com/sunxfancy/ik.hpp

欢迎朋友们测试和贡献代码，给与问题反馈。

## 笔记


