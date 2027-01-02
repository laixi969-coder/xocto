---
slug: github-51
name: Github
builder: '0xf1'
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
url: https://github.com/fonecc/agent-xray
canonical_url: https://github.com/fonecc/agent-xray
summary: "上周在站里发了 `skill-trigger`（用来查单个目录下 `SKILL.md` 语法、常驻 Token 和触发词打架），没想到收到不少挺实在的反馈，还合了第一个社区 PR，顺便进了\
  \ `awesome-claude-code-mods` 和 `Awesome-AI-Agents`。\r\n\r\n但我自己天天用 Claude Code、Codex 和 Cursor 切来切去时，很快发现光检查某一个\
  \ `skills/` 目录还远远不够。很多时候你刚开一个新会话，还没敲第一个字，上下文里就已经塞了一堆看不见的东西：\r\n\r\n比如个人 `~/.claude/CLAUDE.md` 和当前项目\
  \ `./CLAUDE.md` 写重了同一段规范；或者全局和项目底下放了两个同名的 `code-review` Skill，结果个人版本悄悄盖掉了项目里的版本；再或者 Cursor 的 `.mdc`\
  \ 规则、共享 `~/.agents/skills/` 和一堆静态 MCP 配置散落在七八个隐藏目录里，根本搞不清到底哪几份真的生效了、各占多少上下文。\r\n\r\n每次想删一两个不常用的 Skill\
  \ 或规则，又怕改完影响别的项目，干脆就接着做了个本地可视化小工具 **`agent-xray`**，刚发了 `v0.1.0`，一行命令就能跑：\r\n```sh\r\nnpx @fonecc/agent-xray\r\
  \n```\r\n\r\n如果要扫指定项目目录，或者不想开浏览器只在终端看，也可以这样跑：\r\n```sh\r\nnpx @fonecc/agent-xray /path/to/project\r\n\
  npx @fonecc/agent-xray --summary\r\n```\r\n\r\n几个我自己在设计时比较较真的点：\r\n- **默认完全只读，改文件前先在树图上模拟**：点开面板能按工具（Claude\
  \ Code / Codex / Cursor / Shared）切标签看开局估算（Turn-0）的上下文构成。最顺手的是可以直接在 Context spectrum 树图里点选方块，实时模拟排除某份规则文件或某个\
  \ Skill 元数据之后能省下多少 Token（比如示例项目里点掉两个移动端发布 Skill，估值直接从 1,246 降到 815，−34.6%），全程不碰你的真实文件。\r\n- **尽量贴合各客户端真实加载优先级**：比如\
  \ Claude Code 的 `skillOverrides`（项目本地 > 项目共享 > 个人）、Codex 的 `AGENTS.override.md` 逐层优先和 `[[skills.config]]`\
  \ 末条生效、Cursor 仅统计 `alwaysApply: true` 的 `.mdc`。\r\n- **零依赖、纯本地、不乱搞破坏**：Node 20+ 零第三方运行时依赖，无遥测也不要 API\
  \ Key，服务只绑 `127.0.0.1` 且每次启动生成随机 session token。进程匹配和超过 14 天的目录只做只读展示，面板里没有一键杀进程或删目录的危险按钮；如果真想在面板里停用某个\
  \ Skill/MCP 或做实时 MCP 探测，必须显式加 `--allow-changes` 重启并逐项确认，修改前会自动把原文件备份到 `~/.agent-xray/backups/`。\r\n\r\
  \n提前说明下：Token 是按字符加权的估算值（实际计费和加载以各客户端为准），进程按命令特征弱匹配，不等于一定闲置。\r\nGitHub（MIT）：https://github.com/fonecc/agent-xray\
  \  \r\nnpm：https://www.npmjs.com/package/@fonecc/agent-xray\r\n\r\n大家平时同时开两三个 AI 编程工具时，都是怎么管这一堆散落的 `CLAUDE.md`、`AGENTS.md`、`.mdc`\
  \ 和 `SKILL.md` 的？\r\n欢迎直接拿自己的目录跑一下提提意见，\r\n如果大家还有没用完的AI订阅，欢迎大家来提提PR、共同推进。"
first_seen: '2027-01-02T02:42:30Z'
last_seen: '2027-01-02T02:42:30Z'
status: pending_filter
sources:
- v2ex
sightings:
- source: v2ex
  url: https://github.com/fonecc/agent-xray
  seen_at: '2027-01-02T02:42:30Z'
  metrics:
    comments: 0
  kind: product
---

# Github

上周在站里发了 `skill-trigger`（用来查单个目录下 `SKILL.md` 语法、常驻 Token 和触发词打架），没想到收到不少挺实在的反馈，还合了第一个社区 PR，顺便进了 `awesome-claude-code-mods` 和 `Awesome-AI-Agents`。

但我自己天天用 Claude Code、Codex 和 Cursor 切来切去时，很快发现光检查某一个 `skills/` 目录还远远不够。很多时候你刚开一个新会话，还没敲第一个字，上下文里就已经塞了一堆看不见的东西：

比如个人 `~/.claude/CLAUDE.md` 和当前项目 `./CLAUDE.md` 写重了同一段规范；或者全局和项目底下放了两个同名的 `code-review` Skill，结果个人版本悄悄盖掉了项目里的版本；再或者 Cursor 的 `.mdc` 规则、共享 `~/.agents/skills/` 和一堆静态 MCP 配置散落在七八个隐藏目录里，根本搞不清到底哪几份真的生效了、各占多少上下文。

每次想删一两个不常用的 Skill 或规则，又怕改完影响别的项目，干脆就接着做了个本地可视化小工具 **`agent-xray`**，刚发了 `v0.1.0`，一行命令就能跑：
```sh
npx @fonecc/agent-xray
```

如果要扫指定项目目录，或者不想开浏览器只在终端看，也可以这样跑：
```sh
npx @fonecc/agent-xray /path/to/project
npx @fonecc/agent-xray --summary
```

几个我自己在设计时比较较真的点：
- **默认完全只读，改文件前先在树图上模拟**：点开面板能按工具（Claude Code / Codex / Cursor / Shared）切标签看开局估算（Turn-0）的上下文构成。最顺手的是可以直接在 Context spectrum 树图里点选方块，实时模拟排除某份规则文件或某个 Skill 元数据之后能省下多少 Token（比如示例项目里点掉两个移动端发布 Skill，估值直接从 1,246 降到 815，−34.6%），全程不碰你的真实文件。
- **尽量贴合各客户端真实加载优先级**：比如 Claude Code 的 `skillOverrides`（项目本地 > 项目共享 > 个人）、Codex 的 `AGENTS.override.md` 逐层优先和 `[[skills.config]]` 末条生效、Cursor 仅统计 `alwaysApply: true` 的 `.mdc`。
- **零依赖、纯本地、不乱搞破坏**：Node 20+ 零第三方运行时依赖，无遥测也不要 API Key，服务只绑 `127.0.0.1` 且每次启动生成随机 session token。进程匹配和超过 14 天的目录只做只读展示，面板里没有一键杀进程或删目录的危险按钮；如果真想在面板里停用某个 Skill/MCP 或做实时 MCP 探测，必须显式加 `--allow-changes` 重启并逐项确认，修改前会自动把原文件备份到 `~/.agent-xray/backups/`。

提前说明下：Token 是按字符加权的估算值（实际计费和加载以各客户端为准），进程按命令特征弱匹配，不等于一定闲置。
GitHub（MIT）：https://github.com/fonecc/agent-xray  
npm：https://www.npmjs.com/package/@fonecc/agent-xray

大家平时同时开两三个 AI 编程工具时，都是怎么管这一堆散落的 `CLAUDE.md`、`AGENTS.md`、`.mdc` 和 `SKILL.md` 的？
欢迎直接拿自己的目录跑一下提提意见，
如果大家还有没用完的AI订阅，欢迎大家来提提PR、共同推进。

## 笔记


