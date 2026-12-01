---
slug: github-32
name: Github
builder: manbudezhu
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
url: https://github.com/blue-idea/liorui
canonical_url: https://github.com/blue-idea/liorui
summary: "> 做项目时，自己习惯先把 ui 搭起来，一直使用 v0、blot.new 和 google stitch。blot 到期，没续费。stitch 又感觉用的有些不顺手，就开发了一款免费的桌面端软件，不需要部署，本地化，可以导出\
  \ react、next.js、react native。正好对应自己 web、app、Desktop 开发 3 种前端技术，项目正在初期阶段，本身准备开源，但是作为一个素人，为了保护一个从零开始的项目，先暂时选择了闭源，等项目的\
  \ star 到了一定阶段，更愿意开源，去融入社区生态。感谢大家的批评指正。\r\n\r\n> LiorUI 是一款**本地优先（Local-first）**的桌面原型工作区：把一句话的产品想法、设计参考和多轮对话，直接变成**可运行、可编辑、可交付**的真实项目。\r\
  \n\r\n- **GitHub 仓库**：<https://github.com/blue-idea/liorui>\r\n\r\n[![LiorUI 首页：平台选择、风格预设与模型选择](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/main.png)](https://github.com/blue-idea/liorui)\r\
  \n\r\n*在同一块专注的工作区里，用自然语言提示、风格预设和你自己的 AI 模型服务商，开启 Web / Desktop / Mobile App 原型。*\r\n\r\n---\r\n\r\n\
  ## 为什么选择 LiorUI\r\n\r\n软件创造中最需要快速反馈的阶段，是「描述一个想法 → 对齐产品方向 → 生成可运行原型 → 持续迭代」。LiorUI 正是为这一阶段而生，它与 Google\
  \ Stitch、Bolt.new、v0 这类快速原型工具同场竞技，但坚持**项目文件与工作流本地优先**。\r\n\r\nLiorUI **不是 Claude Code、Cursor 等编码代理的替代品**，而是一个互补的原型工作区：适合追求项目本地所有权、即时实时预览、以及从视觉意图快速走到可编辑代码的个人与团队。\r\
  \n\r\n## 演示视频\r\n\r\n[![观看 LiorUI 演示视频](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/build.png)](https://github.com/blue-idea/liorui/raw/main/assets/readme/liorui-en.mp4)\r\
  \n\r\n\U0001F3AC [点击观看 LiorUI 演示视频（`liorui-en.mp4`）](https://github.com/blue-idea/liorui/raw/main/assets/readme/liorui-en.mp4)\r\
  \n\r\n---\r\n\r\n## 核心功能\r\n\r\n### 1. 蓝图先行 · 实时交互预览\r\n\r\n写代码之前，LiorUI 先通过结构化提问，澄清你的产品焦点、首屏优先级、视觉基调与交互偏好，并起草一份**架构设计蓝图**。你审阅并批准蓝图后，它才在你的本地工作区里生成原型——左侧是多轮澄清与蓝图批准，右侧是热重载实时预览与源码检视，并排进行。\r\
  \n\r\n![交互式工作区与实时预览](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/build.png)\r\
  \n\r\n*左侧：多轮澄清与蓝图批准；右侧：热重载实时预览与代码检视。*\r\n\r\n### 2. 局部编辑模式 · 元素审查器\r\n\r\n小改动不必整页重生成。在实时预览中开启 **Local\
  \ Edit**，点击任意元素即可审查：LiorUI 会精确定位到对应的组件文件与行号范围（例如 `src/app/page.tsx Lines 86-121`），并提供快捷样式控件，以及针对性的自然语言编辑。\r\
  \n\r\n![局部编辑模式与元素审查器](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/edit.png)\r\
  \n\r\n*锁定精确的组件源码范围，调整间距、颜色、圆角，或提交「作用域内」的 AI 编辑。*\r\n\r\n### 3. 设计与风格中心 · 参考风格提取器\r\n\r\n**精选工业级设计预设**\
  \ —— 内置 Midnight Slate、Linear、Stripe、Supabase、Vercel、Airbnb、Notion 等设计系统预设，按 Web、Mobile App、Desktop\
  \ 分类，一键全局应用。\r\n\r\n![设计与风格中心预设](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/style.png)\r\
  \n\r\n*跨平台浏览并一键应用精选设计系统预设。*\r\n\r\n**风格参考提取器** —— 输入知名品牌名称或上传一张设计截图，即可提取配色、字体排印、圆角半径，以及可复用的样式提示词。\r\n\
  \r\n![风格参考提取器](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/style2.png)\r\n\
  \r\n*从品牌关键词或参考截图中提取设计 Token 与可复用样式提示词。*\r\n\r\n### 4. 组件与工具目录\r\n\r\n连接可复用的 UI 组件、工具与 MCP 生态集成，覆盖 Google\
  \ Stitch、Mobbin、Awwwards、Expo、shadcn/ui、Playwright、Magic UI、Remotion、Figma、Lucide Icons 等。\r\n\r\n![LiorUI\
  \ 组件与工具目录](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/plugin.png)\r\n\r\n\
  *接入可复用工具、MCP 服务器与外部组件生态。*\r\n\r\n### 5. 版本时光机 · 安全快照\r\n\r\n每一次 AI 迭代都会自动创建本地 Git 快照检查点。在版本时光机面板里，你可以查看历史检查点、审阅文件\
  \ diff，并随时安全回滚。\r\n\r\n![版本时光机](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/version.png)\r\
  \n\r\n*自动本地快照，追踪每一次变更，安全回退。*\r\n\r\n### 6. 模型服务商 · 多语言界面\r\n\r\n**灵活的模型服务商配置** —— 支持 OpenAI、DeepSeek、本地\
  \ Ollama，以及任意 OpenAI 兼容的 API 端点。每个服务商可独立设置 Base URL、API Key 与模型名称，并内置连通性测试。\r\n\r\n![模型服务商设置](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/llm.png)\r\
  \n\r\n*配置云端与本地 LLM 服务商，一键检测连接。*\r\n\r\n**多语言界面** —— 在偏好设置中直接切换 English、简体中文、Español、Français 等界面语言。\r\
  \n\r\n![通用偏好与语言设置](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/language.png)\r\
  \n\r\n*切换应用界面语言与工作区偏好。*\r\n\r\n### 7. 原型成果展示\r\n\r\n用 LiorUI 真实生成的原型输出，具备统一的排版、视觉素材与可交互卡片流程：\r\n\r\n\
  ![生成的原型成果展示](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/project1.png)\r\n\
  \r\n*高保真生成原型示例：PawHeart 宠物照护平台。*\r\n\r\n<details>\r\n<summary><b>展开整页截图</b></summary>\r\n\r\n\r\n![整页生成原型截图](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/project.png)\r\
  \n\r\n</details>\r\n\r\n---\r\n\r\n## 能力一览\r\n\r\n| 能力                     | 说明                    \
  \                                     |\r\n| ------------------------ | ------------------------------------------------------------\
  \ |\r\n| **多框架支持**           | 原生构建并预览 **React**、**Next.js**（App Router）、**React Native**（Expo）项目，覆盖\
  \ Web、Desktop 与 Mobile App。 |\r\n| **本地优先工作区**       | 项目文件、SQLite 应用状态、对话历史、预览与版本快照都保留在本地。远程请求仅发送到你自行配置的模型服务商。\
  \ |\r\n| **多语言本地化**         | 内置多语言界面与响应本地化，并提供 10 种语言的 README 文档。 |\r\n| **自定义模型与服务商**   | 支持 OpenAI、DeepSeek、本地\
  \ Ollama 及任意 OpenAI 兼容端点，Base URL、API Key、模型可独立配置。 |\r\n| **蓝图先行**             | 先澄清范围、布局与视觉方向，生成设计蓝图供你批准，再产出项目文件。\
  \ |\r\n| **隔离构建验证**         | 在隔离的临时工作树中本地运行并验证生产构建，不污染你的工作区。 |\r\n| **自动自我修复**         | 运行 TypeScript\
  \ 诊断与构建检查，将可操作的错误反馈进修复循环后再交付。 |\r\n| **局部编辑与作用域重绘** | 在实时预览中点击任意元素定位其源码组件，只做定向修改，不重写整页。 |\r\n| **多轮迭代**\
  \             | 通过后续指令、澄清与参考附件，逐步推进项目。                 |\r\n| **风格提取与预设**       | 从品牌或截图中提取配色、字体、圆角与可复用提示词，并保存为预设。\
  \ |\r\n| **组件驱动项目**         | 从精选模板与 UI 原语起步，检视已渲染组件，并用目录中的工具进行扩展。 |\r\n| **实时预览与导出**       | 预览 Web、Desktop、Mobile\
  \ 应用，抓取项目缩略图，检视源文件，导出独立 ZIP，浏览快照。 |\r\n\r\n---\r\n\r\n## 支持的框架\r\n\r\nLiorUI 原生支持生成、预览并迭代以下技术栈构建的项目：\r\
  \n\r\n- **React** —— 基于 Vite、React、TypeScript 与 Tailwind CSS 的现代 Web 与桌面原型。\r\n- **Next.js** —— 使用 Next.js\
  \ App Router、React、TypeScript 与 Tailwind CSS 的全功能 Web 应用。\r\n- **React Native** —— 基于 Expo、React Native、NativeWind\
  \ 与 Expo Router 的跨平台移动应用原型。\r\n\r\n---\r\n\r\n## 典型工作流程\r\n\r\n1. **描述你的产品** —— 选择 Web、Desktop 或 App，用自然语言描述你的原型。\r\
  \n2. **澄清意图** —— 可选地回答关于功能、布局、配色与氛围的针对性提问。\r\n3. **批准蓝图** —— 在实现开始前，审阅生成的设计方向。\r\n4. **在本地沙箱中构建** ——\
  \ LiorUI 写入文件、安装缺失依赖、启动实时预览并验证构建。\r\n5. **通过对话迭代** —— 增加页面、优化交互、切换视觉方向，或编辑单个选中的元素。\r\n6. **提取并复用风格**\
  \ —— 将设计语言保存为预设，供未来的原型使用。\r\n7. **检视与导出** —— 审阅预览与源码，抓取缩略图、恢复快照，或导出项目。\r\n\r\n---\r\n\r\n## 快速开始\r\n\
  \r\n### macOS — Homebrew（推荐）\r\n\r\n```bash\r\nbrew update\r\nbrew install --cask blue-idea/tap/liorui\r\
  \n```\r\n\r\n升级：\r\n\r\n```bash\r\nbrew update\r\nbrew upgrade --cask liorui\r\n```\r\n\r\n卸载：\r\n\r\
  \n```bash\r\nbrew uninstall --cask liorui\r\n```\r\n\r\n### macOS — 直接下载发布包\r\n\r\n从 [GitHub Releases](https://github.com/blue-idea/liorui/releases)\
  \ 下载最新的 `LiorUI.dmg`，将 `LiorUI.app` 拖入 `/Applications`。若因隔离属性被 Gatekeeper 阻止首次启动：\r\n\r\n```bash\r\n\
  xattr -dr com.apple.quarantine /Applications/LiorUI.app\r\n```\r\n\r\n也可以使用一行安装脚本：\r\n\r\n```bash\r\n\
  /bin/bash -c \"$(curl -fsSL https://raw.githubusercontent.com/blue-idea/liorui/main/scripts/install-mac.sh)\"\
  \r\n```\r\n\r\n### Windows 与 Linux\r\n\r\n从 [GitHub Releases](https://github.com/blue-idea/liorui/releases)\
  \ 直接下载 Windows 可执行文件，或 Linux 安装包（`.deb`、`.rpm` 或二进制文件）。\r\n\r\n---\r\n\r\n## 开源计划\r\n\r\n\U0001F31F\
  \ **开源计划**：LiorUI 是开源软件。为在早期阶段保护这个从零构建的项目，源码暂时不开源。当 GitHub Stars 达到 **2k** 时，我们将全面开源全部代码与授权。目前以**免费跨平台桌面软件**的形式提供。\r\
  \n\r\n## 相关链接\r\n\r\n- **GitHub 仓库**：<https://github.com/blue-idea/liorui>\r\n- **下载发布包**：<https://github.com/blue-idea/liorui/releases>\r\
  \n- **问题反馈**：<https://github.com/blue-idea/liorui/issues>\r\n- **英文文档**：[README.md](https://github.com/blue-idea/liorui/blob/main/README.md)\r\
  \n- **多语言文档**：[中文](https://github.com/blue-idea/liorui/blob/main/README.zh-CN.md) · [Español](https://github.com/blue-idea/liorui/blob/main/README.es.md)\
  \ · [Português](https://github.com/blue-idea/liorui/blob/main/README.pt-BR.md) · [Français](https://github.com/blue-idea/liorui/blob/main/README.fr.md)\
  \ · [日本語](https://github.com/blue-idea/liorui/blob/main/README.ja.md) · [Deutsch](https://github.com/blue-idea/liorui/blob/main/README.de.md)\
  \ · [한국어](https://github.com/blue-idea/liorui/blob/main/README.ko.md) · [العربية](https://github.com/blue-idea/liorui/blob/main/README.ar.md)\
  \ · [Bahasa Indonesia](https://github.com/blue-idea/liorui/blob/main/README.id.md)\r\n\r\n---\r\n\r\n\
  <sub>Copyright (c) 2026 blue-idea. All rights reserved.</sub>"
first_seen: '2026-12-01T10:55:07Z'
last_seen: '2026-12-01T10:55:07Z'
status: pending_filter
sources:
- v2ex
sightings:
- source: v2ex
  url: https://github.com/blue-idea/liorui
  seen_at: '2026-12-01T10:55:07Z'
  metrics:
    comments: 0
  kind: product
---

# Github

> 做项目时，自己习惯先把 ui 搭起来，一直使用 v0、blot.new 和 google stitch。blot 到期，没续费。stitch 又感觉用的有些不顺手，就开发了一款免费的桌面端软件，不需要部署，本地化，可以导出 react、next.js、react native。正好对应自己 web、app、Desktop 开发 3 种前端技术，项目正在初期阶段，本身准备开源，但是作为一个素人，为了保护一个从零开始的项目，先暂时选择了闭源，等项目的 star 到了一定阶段，更愿意开源，去融入社区生态。感谢大家的批评指正。

> LiorUI 是一款**本地优先（Local-first）**的桌面原型工作区：把一句话的产品想法、设计参考和多轮对话，直接变成**可运行、可编辑、可交付**的真实项目。

- **GitHub 仓库**：<https://github.com/blue-idea/liorui>

[![LiorUI 首页：平台选择、风格预设与模型选择](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/main.png)](https://github.com/blue-idea/liorui)

*在同一块专注的工作区里，用自然语言提示、风格预设和你自己的 AI 模型服务商，开启 Web / Desktop / Mobile App 原型。*

---

## 为什么选择 LiorUI

软件创造中最需要快速反馈的阶段，是「描述一个想法 → 对齐产品方向 → 生成可运行原型 → 持续迭代」。LiorUI 正是为这一阶段而生，它与 Google Stitch、Bolt.new、v0 这类快速原型工具同场竞技，但坚持**项目文件与工作流本地优先**。

LiorUI **不是 Claude Code、Cursor 等编码代理的替代品**，而是一个互补的原型工作区：适合追求项目本地所有权、即时实时预览、以及从视觉意图快速走到可编辑代码的个人与团队。

## 演示视频

[![观看 LiorUI 演示视频](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/build.png)](https://github.com/blue-idea/liorui/raw/main/assets/readme/liorui-en.mp4)

🎬 [点击观看 LiorUI 演示视频（`liorui-en.mp4`）](https://github.com/blue-idea/liorui/raw/main/assets/readme/liorui-en.mp4)

---

## 核心功能

### 1. 蓝图先行 · 实时交互预览

写代码之前，LiorUI 先通过结构化提问，澄清你的产品焦点、首屏优先级、视觉基调与交互偏好，并起草一份**架构设计蓝图**。你审阅并批准蓝图后，它才在你的本地工作区里生成原型——左侧是多轮澄清与蓝图批准，右侧是热重载实时预览与源码检视，并排进行。

![交互式工作区与实时预览](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/build.png)

*左侧：多轮澄清与蓝图批准；右侧：热重载实时预览与代码检视。*

### 2. 局部编辑模式 · 元素审查器

小改动不必整页重生成。在实时预览中开启 **Local Edit**，点击任意元素即可审查：LiorUI 会精确定位到对应的组件文件与行号范围（例如 `src/app/page.tsx Lines 86-121`），并提供快捷样式控件，以及针对性的自然语言编辑。

![局部编辑模式与元素审查器](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/edit.png)

*锁定精确的组件源码范围，调整间距、颜色、圆角，或提交「作用域内」的 AI 编辑。*

### 3. 设计与风格中心 · 参考风格提取器

**精选工业级设计预设** —— 内置 Midnight Slate、Linear、Stripe、Supabase、Vercel、Airbnb、Notion 等设计系统预设，按 Web、Mobile App、Desktop 分类，一键全局应用。

![设计与风格中心预设](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/style.png)

*跨平台浏览并一键应用精选设计系统预设。*

**风格参考提取器** —— 输入知名品牌名称或上传一张设计截图，即可提取配色、字体排印、圆角半径，以及可复用的样式提示词。

![风格参考提取器](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/style2.png)

*从品牌关键词或参考截图中提取设计 Token 与可复用样式提示词。*

### 4. 组件与工具目录

连接可复用的 UI 组件、工具与 MCP 生态集成，覆盖 Google Stitch、Mobbin、Awwwards、Expo、shadcn/ui、Playwright、Magic UI、Remotion、Figma、Lucide Icons 等。

![LiorUI 组件与工具目录](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/plugin.png)

*接入可复用工具、MCP 服务器与外部组件生态。*

### 5. 版本时光机 · 安全快照

每一次 AI 迭代都会自动创建本地 Git 快照检查点。在版本时光机面板里，你可以查看历史检查点、审阅文件 diff，并随时安全回滚。

![版本时光机](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/version.png)

*自动本地快照，追踪每一次变更，安全回退。*

### 6. 模型服务商 · 多语言界面

**灵活的模型服务商配置** —— 支持 OpenAI、DeepSeek、本地 Ollama，以及任意 OpenAI 兼容的 API 端点。每个服务商可独立设置 Base URL、API Key 与模型名称，并内置连通性测试。

![模型服务商设置](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/llm.png)

*配置云端与本地 LLM 服务商，一键检测连接。*

**多语言界面** —— 在偏好设置中直接切换 English、简体中文、Español、Français 等界面语言。

![通用偏好与语言设置](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/language.png)

*切换应用界面语言与工作区偏好。*

### 7. 原型成果展示

用 LiorUI 真实生成的原型输出，具备统一的排版、视觉素材与可交互卡片流程：

![生成的原型成果展示](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/project1.png)

*高保真生成原型示例：PawHeart 宠物照护平台。*

<details>
<summary><b>展开整页截图</b></summary>


![整页生成原型截图](https://raw.githubusercontent.com/blue-idea/liorui/main/assets/readme/project.png)

</details>

---

## 能力一览

| 能力                     | 说明                                                         |
| ------------------------ | ------------------------------------------------------------ |
| **多框架支持**           | 原生构建并预览 **React**、**Next.js**（App Router）、**React Native**（Expo）项目，覆盖 Web、Desktop 与 Mobile App。 |
| **本地优先工作区**       | 项目文件、SQLite 应用状态、对话历史、预览与版本快照都保留在本地。远程请求仅发送到你自行配置的模型服务商。 |
| **多语言本地化**         | 内置多语言界面与响应本地化，并提供 10 种语言的 README 文档。 |
| **自定义模型与服务商**   | 支持 OpenAI、DeepSeek、本地 Ollama 及任意 OpenAI 兼容端点，Base URL、API Key、模型可独立配置。 |
| **蓝图先行**             | 先澄清范围、布局与视觉方向，生成设计蓝图供你批准，再产出项目文件。 |
| **隔离构建验证**         | 在隔离的临时工作树中本地运行并验证生产构建，不污染你的工作区。 |
| **自动自我修复**         | 运行 TypeScript 诊断与构建检查，将可操作的错误反馈进修复循环后再交付。 |
| **局部编辑与作用域重绘** | 在实时预览中点击任意元素定位其源码组件，只做定向修改，不重写整页。 |
| **多轮迭代**             | 通过后续指令、澄清与参考附件，逐步推进项目。                 |
| **风格提取与预设**       | 从品牌或截图中提取配色、字体、圆角与可复用提示词，并保存为预设。 |
| **组件驱动项目**         | 从精选模板与 UI 原语起步，检视已渲染组件，并用目录中的工具进行扩展。 |
| **实时预览与导出**       | 预览 Web、Desktop、Mobile 应用，抓取项目缩略图，检视源文件，导出独立 ZIP，浏览快照。 |

---

## 支持的框架

LiorUI 原生支持生成、预览并迭代以下技术栈构建的项目：

- **React** —— 基于 Vite、React、TypeScript 与 Tailwind CSS 的现代 Web 与桌面原型。
- **Next.js** —— 使用 Next.js App Router、React、TypeScript 与 Tailwind CSS 的全功能 Web 应用。
- **React Native** —— 基于 Expo、React Native、NativeWind 与 Expo Router 的跨平台移动应用原型。

---

## 典型工作流程

1. **描述你的产品** —— 选择 Web、Desktop 或 App，用自然语言描述你的原型。
2. **澄清意图** —— 可选地回答关于功能、布局、配色与氛围的针对性提问。
3. **批准蓝图** —— 在实现开始前，审阅生成的设计方向。
4. **在本地沙箱中构建** —— LiorUI 写入文件、安装缺失依赖、启动实时预览并验证构建。
5. **通过对话迭代** —— 增加页面、优化交互、切换视觉方向，或编辑单个选中的元素。
6. **提取并复用风格** —— 将设计语言保存为预设，供未来的原型使用。
7. **检视与导出** —— 审阅预览与源码，抓取缩略图、恢复快照，或导出项目。

---

## 快速开始

### macOS — Homebrew（推荐）

```bash
brew update
brew install --cask blue-idea/tap/liorui
```

升级：

```bash
brew update
brew upgrade --cask liorui
```

卸载：

```bash
brew uninstall --cask liorui
```

### macOS — 直接下载发布包

从 [GitHub Releases](https://github.com/blue-idea/liorui/releases) 下载最新的 `LiorUI.dmg`，将 `LiorUI.app` 拖入 `/Applications`。若因隔离属性被 Gatekeeper 阻止首次启动：

```bash
xattr -dr com.apple.quarantine /Applications/LiorUI.app
```

也可以使用一行安装脚本：

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/blue-idea/liorui/main/scripts/install-mac.sh)"
```

### Windows 与 Linux

从 [GitHub Releases](https://github.com/blue-idea/liorui/releases) 直接下载 Windows 可执行文件，或 Linux 安装包（`.deb`、`.rpm` 或二进制文件）。

---

## 开源计划

🌟 **开源计划**：LiorUI 是开源软件。为在早期阶段保护这个从零构建的项目，源码暂时不开源。当 GitHub Stars 达到 **2k** 时，我们将全面开源全部代码与授权。目前以**免费跨平台桌面软件**的形式提供。

## 相关链接

- **GitHub 仓库**：<https://github.com/blue-idea/liorui>
- **下载发布包**：<https://github.com/blue-idea/liorui/releases>
- **问题反馈**：<https://github.com/blue-idea/liorui/issues>
- **英文文档**：[README.md](https://github.com/blue-idea/liorui/blob/main/README.md)
- **多语言文档**：[中文](https://github.com/blue-idea/liorui/blob/main/README.zh-CN.md) · [Español](https://github.com/blue-idea/liorui/blob/main/README.es.md) · [Português](https://github.com/blue-idea/liorui/blob/main/README.pt-BR.md) · [Français](https://github.com/blue-idea/liorui/blob/main/README.fr.md) · [日本語](https://github.com/blue-idea/liorui/blob/main/README.ja.md) · [Deutsch](https://github.com/blue-idea/liorui/blob/main/README.de.md) · [한국어](https://github.com/blue-idea/liorui/blob/main/README.ko.md) · [العربية](https://github.com/blue-idea/liorui/blob/main/README.ar.md) · [Bahasa Indonesia](https://github.com/blue-idea/liorui/blob/main/README.id.md)

---

<sub>Copyright (c) 2026 blue-idea. All rights reserved.</sub>

## 笔记


