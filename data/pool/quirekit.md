---
slug: quirekit
name: Quirekit
builder: '1244943563'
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
url: https://quirekit.github.io/docx-bench/
canonical_url: https://quirekit.github.io/docx-bench
summary: "前两天做完 [13 款编辑器的 Word 兼容性评测](https://quirekit.github.io/docx-bench/)，其实挺惊讶的：不少 Office 方案在公式这块兼容得不太好。比如分段函数里的对齐符\
  \ `&`，有 5 款产品直接当成普通文字渲染出来，分段函数退化成了一行；积分和极限在一些编辑器里甚至直接丢掉符号，变成了普通字符。\r\n\r\n![矩阵与分段函数在 13 款编辑器里的横向显示对比，左上为\
  \ Word 参考](https://cdn.jsdelivr.net/gh/kingshuaishuai/ys-imgs@main/quirepub/decac95ef0dca40efe73be368fa54829.png)\r\
  \n\r\n但 QuireKit 在公式这块没遇到太多问题，这是因为最初为了让 Classic 排版引擎、DOM 块级编辑器和规划中的 Markdown 编辑器有一致的公式体验，我先把公式编辑器拆成了一套框架无关的独立库；后来接入\
  \ Word 时，为了支持原生双向编辑，又补上了纯 TS 的 `LaTeX ↔ OMML` 双向转换库。这几个包全部 MIT 开源。\r\n\r\n## 一、框架无关的 LaTeX 公式编辑器\r\n\
  \r\n先看它在编辑器里的实际交互。点击公式里的任意结构，蓝色虚线框会直接落到对应的结构槽位（比如下图中的“上标 `2`”），用 `Tab` 或方向键就能在分子、分母、根号、上下标之间切换，下方可选展开的\
  \ LaTeX 源码实时同步：\r\n\r\n![QuireKit 公式编辑器界面：结构槽位高亮、分类工具栏与实时同步的 LaTeX 源码](https://cdn.jsdelivr.net/gh/kingshuaishuai/ys-imgs@main/quirepub/35bd59c0e97c4d746431c0ed78a243d3.png)\r\
  \n\r\n对不熟悉 LaTeX 语法的普通用户，直接点顶部工具栏分类，或者在公式区输入 `\\` 就能按中英文关键词搜索 147 个结构模板和 360 条快捷命令（分式、根式、积分、矩阵、分段函数、自适应括号等），不需要手敲代码，底层落盘的依然是规范的\
  \ LaTeX 源码：\r\n\r\n![点击工具栏分类展开可视化模板面板，支持直接搜索插入常见数学结构](https://cdn.jsdelivr.net/gh/kingshuaishuai/ys-imgs@main/quirepub/0bb912c96ba87265a5ee44ac7cbf3b4a.png)\r\
  \n\r\n这套编辑器拆成四层（全部 MIT 开源）：\r\n\r\n- **`@quirekit/math`（核心状态机，MIT）**：不依赖 Vue、React 或浏览器 DOM，维护精确的 LaTeX\
  \ 源码、基于结构槽位的光标与选区、147 个内置模板、360 条 `\\` 命令以及局部撤销重做。\r\n- **`@quirekit/math-mathjax`（单次排版与几何映射，MIT）**：基于\
  \ MathJax（MathML 输入配合 New Computer Modern 字形），一次排版同时产出独立 SVG、基线位置和每个结构槽位的命中矩形。光标移动、选区高亮或切换主题都不需要重新排版；独立\
  \ SVG 不依赖网页字体，可以直接绘制到 Canvas 上。\r\n- **`@quirekit/math/browser`（浏览器输入层，MIT）**：复用 `@quirekit/ime` 处理键盘、指针和移动端输入法绑定。\r\
  \n- **`@quirekit/math-ui`（Vue 参考面板，MIT）**：提供现成的模板工具栏与交互面板，完整接入方式见[公式编辑器组件文档](https://design.quirekit.com/components/math-editor)。\r\
  \n\r\n调用核心状态机只需要几行代码，接入任意前端框架都很方便：\r\n\r\n```ts\r\nimport { createMathEditor } from \"@quirekit/math\"\
  ;\r\n\r\nconst editor = createMathEditor({ latex: \"\" });\r\nconst stop = editor.subscribe((snapshot)\
  \ => console.log(snapshot.draft));\r\n\r\neditor.chooseCommand(\"fraction\");\r\neditor.insertText(\"\
  a\");\r\neditor.move(\"next\");\r\neditor.insertText(\"b\");\r\n\r\nstop();\r\neditor.destroy();\r\n\
  ```\r\n\r\n## 二、纯 TS 的 `LaTeX ↔ Word OMML` 双向转换库\r\n\r\n很多网页编辑器导出 `.docx` 时直接把公式转成图片贴进去，在 Word 里双击改不了一个下标；Word\
  \ 内部真正可编辑的原生公式是 **OMML**（`<m:oMath>` / `<m:oMathPara>`），不是 LaTeX。\r\n\r\n我把转换层单独抽成了 `@quirekit/math-omml`（MIT\
  \ 开源）：纯 TS 实现，不依赖 DOM，浏览器和 Node.js 都能直接跑，也不绑定任何 DOCX 框架。\r\n\r\n```bash\r\nnpm install @quirekit/math-omml\r\
  \n```\r\n\r\n正向把 LaTeX 编成原生 Word OMML 时不做静默降级：Word 无法原生表达的微调（如负间距）会在 `losses` 里明文列出；不支持的语法或宏直接返回带偏移的报错，不会拼出残缺\
  \ XML：\r\n\r\n```ts\r\nimport { latexToOmml } from \"@quirekit/math-omml\";\r\n\r\nconst result = latexToOmml(\"\
  x=\\\\frac{-b\\\\pm\\\\sqrt{b^2-4ac}}{2a}\", { display: true });\r\nif (result.ok) {\r\n  result.xml;\
  \    // <m:oMathPara xmlns:m=\"…\">…</m:oMathPara>，可直接写入 w:p\r\n  result.losses; // 近似项列表，例如 [\"negative-space\"\
  ]\r\n} else {\r\n  result.diagnostic; // 未支持语法与源码偏移\r\n}\r\n```\r\n\r\n比正向更难的是反向解码：打开一份外部 `.docx`，怎么把\
  \ Word OMML 转回 LaTeX 又不破坏原公式？我在解码层加了一套结构指纹与再编码等价校验流程：\r\n\r\n![流程图：Word OMML 打开与严格往返校验流程](https://cdn.jsdelivr.net/gh/kingshuaishuai/ys-imgs@main/quirepub/73837c25ff54071b59d28a7ed8da4d6f.png)\r\
  \n\r\nQuireKit 导出 `.docx` 时会把源码 LaTeX 存在 CustomXML 里，通过隐藏书签关联到对应公式。重新打开先算一遍 `ommlFingerprint()`，如果别人在\
  \ Word 里改过公式，指纹变了，就以新的 OMML 为准，不会拿旧 LaTeX 把修改覆盖掉。\r\n\r\n打开外部文档时，如果公式里包含超出当前 LaTeX 范围的 Word 专属结构（如自定义框线、特殊矩阵间距），解码再编码后\
  \ `sameOmml()` 比对通不过，编辑器就会用 `ommlToMathML()` 按真实排版只读显示，同时原样保留底层 XML，避免保存时把原公式改坏。\r\n\r\n## 三、对齐 Word\
  \ 的几个细节\r\n\r\n这次评测里，Classic 自己也暴露了两个字号问题：行内斜分式 `3/8` 偏小，分子里套着的小分式 `1/2` 缩得太小。MathJax 按 TeX 和 MathML\
  \ 的默认规则排版，嵌套分式会逐级缩小；Word 的规则不一样，行内公式只有最外层的直立分式缩小一级，斜分式、嵌套分式和上下标里的分式都保持当前字号。\r\n\r\n这次也修复了相关问题，修复后的效果与\
  \ Word 一致：\r\n\r\n![修复后的嵌套分式与根式在 QuireKit Classic 里的显示效果](https://cdn.jsdelivr.net/gh/kingshuaishuai/ys-imgs@main/quirepub/edb3cbaeb8a5913d6fd07235fadc4eab.png)\r\
  \n\r\n## 四、最后\r\n\r\n`@quirekit/math`、`@quirekit/math-mathjax`、`@quirekit/math-omml`、`@quirekit/math-ui`\
  \ 都以 MIT 开源，不绑定 QuireKit 编辑器，如有需求可直接从 npm 下载。Classic 接入插件 `@quirekit/classic-math` 仍暂时跟随商业计划。\r\n\r\n\
  另外提一句，`@quirekit/math-omml` 只处理数学公式，不是完整的 `.tex` 论文编译器，自定义 TeX 宏会直接报错并给出位置。\r\n\r\n- 13 款编辑器 Word 兼容性评测：[https://quirekit.github.io/docx-bench/](https://quirekit.github.io/docx-bench/)\r\
  \n- 公式编辑器组件文档：[https://design.quirekit.com/components/math-editor](https://design.quirekit.com/components/math-editor)\r\
  \n- QuireKit 官网：[https://quirekit.com](https://quirekit.com)\r\n- GitHub（MIT 核心）：[https://github.com/quirekit/quirekit](https://github.com/quirekit/quirekit)\r\
  \n\r\n\r\n> 声明：人工写稿 + AI 错别字修复"
first_seen: '2026-12-09T06:46:00Z'
last_seen: '2026-12-09T06:46:00Z'
status: pending_filter
sources:
- v2ex
sightings:
- source: v2ex
  url: https://quirekit.github.io/docx-bench/
  seen_at: '2026-12-09T06:46:00Z'
  metrics:
    comments: 0
  kind: product
---

# Quirekit

前两天做完 [13 款编辑器的 Word 兼容性评测](https://quirekit.github.io/docx-bench/)，其实挺惊讶的：不少 Office 方案在公式这块兼容得不太好。比如分段函数里的对齐符 `&`，有 5 款产品直接当成普通文字渲染出来，分段函数退化成了一行；积分和极限在一些编辑器里甚至直接丢掉符号，变成了普通字符。

![矩阵与分段函数在 13 款编辑器里的横向显示对比，左上为 Word 参考](https://cdn.jsdelivr.net/gh/kingshuaishuai/ys-imgs@main/quirepub/decac95ef0dca40efe73be368fa54829.png)

但 QuireKit 在公式这块没遇到太多问题，这是因为最初为了让 Classic 排版引擎、DOM 块级编辑器和规划中的 Markdown 编辑器有一致的公式体验，我先把公式编辑器拆成了一套框架无关的独立库；后来接入 Word 时，为了支持原生双向编辑，又补上了纯 TS 的 `LaTeX ↔ OMML` 双向转换库。这几个包全部 MIT 开源。

## 一、框架无关的 LaTeX 公式编辑器

先看它在编辑器里的实际交互。点击公式里的任意结构，蓝色虚线框会直接落到对应的结构槽位（比如下图中的“上标 `2`”），用 `Tab` 或方向键就能在分子、分母、根号、上下标之间切换，下方可选展开的 LaTeX 源码实时同步：

![QuireKit 公式编辑器界面：结构槽位高亮、分类工具栏与实时同步的 LaTeX 源码](https://cdn.jsdelivr.net/gh/kingshuaishuai/ys-imgs@main/quirepub/35bd59c0e97c4d746431c0ed78a243d3.png)

对不熟悉 LaTeX 语法的普通用户，直接点顶部工具栏分类，或者在公式区输入 `\` 就能按中英文关键词搜索 147 个结构模板和 360 条快捷命令（分式、根式、积分、矩阵、分段函数、自适应括号等），不需要手敲代码，底层落盘的依然是规范的 LaTeX 源码：

![点击工具栏分类展开可视化模板面板，支持直接搜索插入常见数学结构](https://cdn.jsdelivr.net/gh/kingshuaishuai/ys-imgs@main/quirepub/0bb912c96ba87265a5ee44ac7cbf3b4a.png)

这套编辑器拆成四层（全部 MIT 开源）：

- **`@quirekit/math`（核心状态机，MIT）**：不依赖 Vue、React 或浏览器 DOM，维护精确的 LaTeX 源码、基于结构槽位的光标与选区、147 个内置模板、360 条 `\` 命令以及局部撤销重做。
- **`@quirekit/math-mathjax`（单次排版与几何映射，MIT）**：基于 MathJax（MathML 输入配合 New Computer Modern 字形），一次排版同时产出独立 SVG、基线位置和每个结构槽位的命中矩形。光标移动、选区高亮或切换主题都不需要重新排版；独立 SVG 不依赖网页字体，可以直接绘制到 Canvas 上。
- **`@quirekit/math/browser`（浏览器输入层，MIT）**：复用 `@quirekit/ime` 处理键盘、指针和移动端输入法绑定。
- **`@quirekit/math-ui`（Vue 参考面板，MIT）**：提供现成的模板工具栏与交互面板，完整接入方式见[公式编辑器组件文档](https://design.quirekit.com/components/math-editor)。

调用核心状态机只需要几行代码，接入任意前端框架都很方便：

```ts
import { createMathEditor } from "@quirekit/math";

const editor = createMathEditor({ latex: "" });
const stop = editor.subscribe((snapshot) => console.log(snapshot.draft));

editor.chooseCommand("fraction");
editor.insertText("a");
editor.move("next");
editor.insertText("b");

stop();
editor.destroy();
```

## 二、纯 TS 的 `LaTeX ↔ Word OMML` 双向转换库

很多网页编辑器导出 `.docx` 时直接把公式转成图片贴进去，在 Word 里双击改不了一个下标；Word 内部真正可编辑的原生公式是 **OMML**（`<m:oMath>` / `<m:oMathPara>`），不是 LaTeX。

我把转换层单独抽成了 `@quirekit/math-omml`（MIT 开源）：纯 TS 实现，不依赖 DOM，浏览器和 Node.js 都能直接跑，也不绑定任何 DOCX 框架。

```bash
npm install @quirekit/math-omml
```

正向把 LaTeX 编成原生 Word OMML 时不做静默降级：Word 无法原生表达的微调（如负间距）会在 `losses` 里明文列出；不支持的语法或宏直接返回带偏移的报错，不会拼出残缺 XML：

```ts
import { latexToOmml } from "@quirekit/math-omml";

const result = latexToOmml("x=\\frac{-b\\pm\\sqrt{b^2-4ac}}{2a}", { display: true });
if (result.ok) {
  result.xml;    // <m:oMathPara xmlns:m="…">…</m:oMathPara>，可直接写入 w:p
  result.losses; // 近似项列表，例如 ["negative-space"]
} else {
  result.diagnostic; // 未支持语法与源码偏移
}
```

比正向更难的是反向解码：打开一份外部 `.docx`，怎么把 Word OMML 转回 LaTeX 又不破坏原公式？我在解码层加了一套结构指纹与再编码等价校验流程：

![流程图：Word OMML 打开与严格往返校验流程](https://cdn.jsdelivr.net/gh/kingshuaishuai/ys-imgs@main/quirepub/73837c25ff54071b59d28a7ed8da4d6f.png)

QuireKit 导出 `.docx` 时会把源码 LaTeX 存在 CustomXML 里，通过隐藏书签关联到对应公式。重新打开先算一遍 `ommlFingerprint()`，如果别人在 Word 里改过公式，指纹变了，就以新的 OMML 为准，不会拿旧 LaTeX 把修改覆盖掉。

打开外部文档时，如果公式里包含超出当前 LaTeX 范围的 Word 专属结构（如自定义框线、特殊矩阵间距），解码再编码后 `sameOmml()` 比对通不过，编辑器就会用 `ommlToMathML()` 按真实排版只读显示，同时原样保留底层 XML，避免保存时把原公式改坏。

## 三、对齐 Word 的几个细节

这次评测里，Classic 自己也暴露了两个字号问题：行内斜分式 `3/8` 偏小，分子里套着的小分式 `1/2` 缩得太小。MathJax 按 TeX 和 MathML 的默认规则排版，嵌套分式会逐级缩小；Word 的规则不一样，行内公式只有最外层的直立分式缩小一级，斜分式、嵌套分式和上下标里的分式都保持当前字号。

这次也修复了相关问题，修复后的效果与 Word 一致：

![修复后的嵌套分式与根式在 QuireKit Classic 里的显示效果](https://cdn.jsdelivr.net/gh/kingshuaishuai/ys-imgs@main/quirepub/edb3cbaeb8a5913d6fd07235fadc4eab.png)

## 四、最后

`@quirekit/math`、`@quirekit/math-mathjax`、`@quirekit/math-omml`、`@quirekit/math-ui` 都以 MIT 开源，不绑定 QuireKit 编辑器，如有需求可直接从 npm 下载。Classic 接入插件 `@quirekit/classic-math` 仍暂时跟随商业计划。

另外提一句，`@quirekit/math-omml` 只处理数学公式，不是完整的 `.tex` 论文编译器，自定义 TeX 宏会直接报错并给出位置。

- 13 款编辑器 Word 兼容性评测：[https://quirekit.github.io/docx-bench/](https://quirekit.github.io/docx-bench/)
- 公式编辑器组件文档：[https://design.quirekit.com/components/math-editor](https://design.quirekit.com/components/math-editor)
- QuireKit 官网：[https://quirekit.com](https://quirekit.com)
- GitHub（MIT 核心）：[https://github.com/quirekit/quirekit](https://github.com/quirekit/quirekit)


> 声明：人工写稿 + AI 错别字修复

## 笔记


