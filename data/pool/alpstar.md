---
slug: alpstar
name: Alpstar
builder: maxlove1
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
url: https://alpstar.dev/notchpulse/
canonical_url: https://alpstar.dev/notchpulse
summary: "让 AI 跑一个长任务，切去看别的，回来发现它十分钟前就停在那等我授权了。这种事遇到几次之后，我给 Claude Code 和 Codex 都配了跑完提醒。下面两段配置都对过官方文档（12\
  \ 月 20 日），在 macOS 上用系统自带的 osascript 弹通知，不用装任何东西。\r\n\r\n一、Claude Code：用 hooks\r\n\r\nClaude Code 能在特定事件发生时执行一条命令。用两个事件就够了：\r\
  \n- Stop：Claude 回答完时触发\r\n- Notification：它需要你时触发。matcher 写 `permission_prompt` 是要你授权，`idle_prompt` 是已经在等你输入\r\
  \n\r\n打开 ~/.claude/settings.json（没有就新建，对所有项目生效；只想对一个项目生效就写在项目里的 .claude/settings.json），加上：\r\n\r\n```json\r\
  \n{\r\n  \"hooks\": {\r\n    \"Stop\": [\r\n      {\r\n        \"hooks\": [\r\n          {\r\n     \
  \       \"type\": \"command\",\r\n            \"command\": \"osascript -e 'display notification \\\"\
  Claude finished\\\" with title \\\"Claude Code\\\"'; afplay /System/Library/Sounds/Glass.aiff\"\r\n\
  \          }\r\n        ]\r\n      }\r\n    ],\r\n    \"Notification\": [\r\n      {\r\n        \"matcher\"\
  : \"permission_prompt\",\r\n        \"hooks\": [\r\n          {\r\n            \"type\": \"command\"\
  ,\r\n            \"command\": \"osascript -e 'display notification \\\"Claude needs your permission\\\
  \" with title \\\"Claude Code\\\"'\"\r\n          }\r\n        ]\r\n      },\r\n      {\r\n        \"\
  matcher\": \"idle_prompt\",\r\n        \"hooks\": [\r\n          {\r\n            \"type\": \"command\"\
  ,\r\n            \"command\": \"osascript -e 'display notification \\\"Claude is waiting for you\\\"\
  \ with title \\\"Claude Code\\\"'\"\r\n          }\r\n        ]\r\n      }\r\n    ]\r\n  }\r\n}\r\n\
  ```\r\n\r\n几个注意点：\r\n- 文件里本来就有 hooks 的话，把条目合并进去，别整个覆盖，保存后确认还是合法 JSON。\r\n- 改完要重启 Claude Code 才生效。\r\n\
  - afplay 那段是提示音，不想要就删。\r\n- Stop 只在正常回答完时触发。新版文档里还有 StopFailure（因为 API 报错结束）和 Interrupt（被打断结束）两个事件，想连这两种也提醒，把同一条命令挂上去就行。\r\
  \n\r\n二、Codex：两种写法\r\n\r\n写法 1，用 Codex 自带的通知。在 ~/.codex/config.toml 里加：\r\n\r\n```toml\r\n[tui]\r\n\
  notifications = [\"agent-turn-complete\", \"approval-requested\"]\r\n```\r\n\r\nagent-turn-complete\
  \ 是跑完一轮，approval-requested 是要你批准命令。能不能弹横幅取决于终端：iTerm2、WezTerm 这类支持 OSC 9 的会弹，其他终端可能只响一声。可以在 [tui] 下加\
  \ notification_method，可选 auto、osc9、bel，默认 auto。\r\n\r\n写法 2，用 notify 调系统通知，任何终端都能弹。这行要放在 ~/.codex/config.toml\
  \ 的最外层，也就是任何 [xxx] 段落之前：\r\n\r\n```toml\r\nnotify = [\"osascript\", \"-e\", 'display notification \"\
  Codex finished\" with title \"Codex\"']\r\n```\r\n\r\n两个坑：\r\n- notify 写在项目里的 .codex/config.toml 不生效，官方文档写明了\
  \ Codex 会忽略项目配置里的 notify，只能写在用户目录那份。\r\n- Codex 会把事件信息（一段 JSON）作为最后一个参数传给这条命令。上面这条用不到它，直接忽略；想在通知里显示更多内容，可以换成自己的脚本去解析这段\
  \ JSON。\r\n\r\n三、通知没弹出来？\r\n\r\nosascript 发的通知，macOS 通常算在「脚本编辑器」名下。去「系统设置 → 通知」里找到脚本编辑器，打开允许。专注模式开着的时候也会被拦。\r\
  \n\r\n最后说一句：只跑一个会话时，上面的通知就够了。我自己经常 Claude Code 和 Codex 同时开好几个，通知一条叠一条分不清是哪个，所以做了个小工具 NotchPulse，把每个助手的状态显示在\
  \ MacBook 刘海旁边，有 7 天免费试用：https://alpstar.dev/notchpulse/ 。上面的配置和它不冲突，可以都留着。"
first_seen: '2026-12-22T03:20:29Z'
last_seen: '2026-12-22T03:20:29Z'
status: pending_filter
sources:
- v2ex
sightings:
- source: v2ex
  url: https://alpstar.dev/notchpulse/
  seen_at: '2026-12-22T03:20:29Z'
  metrics:
    comments: 2
  kind: product
---

# Alpstar

让 AI 跑一个长任务，切去看别的，回来发现它十分钟前就停在那等我授权了。这种事遇到几次之后，我给 Claude Code 和 Codex 都配了跑完提醒。下面两段配置都对过官方文档（12 月 20 日），在 macOS 上用系统自带的 osascript 弹通知，不用装任何东西。

一、Claude Code：用 hooks

Claude Code 能在特定事件发生时执行一条命令。用两个事件就够了：
- Stop：Claude 回答完时触发
- Notification：它需要你时触发。matcher 写 `permission_prompt` 是要你授权，`idle_prompt` 是已经在等你输入

打开 ~/.claude/settings.json（没有就新建，对所有项目生效；只想对一个项目生效就写在项目里的 .claude/settings.json），加上：

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "osascript -e 'display notification \"Claude finished\" with title \"Claude Code\"'; afplay /System/Library/Sounds/Glass.aiff"
          }
        ]
      }
    ],
    "Notification": [
      {
        "matcher": "permission_prompt",
        "hooks": [
          {
            "type": "command",
            "command": "osascript -e 'display notification \"Claude needs your permission\" with title \"Claude Code\"'"
          }
        ]
      },
      {
        "matcher": "idle_prompt",
        "hooks": [
          {
            "type": "command",
            "command": "osascript -e 'display notification \"Claude is waiting for you\" with title \"Claude Code\"'"
          }
        ]
      }
    ]
  }
}
```

几个注意点：
- 文件里本来就有 hooks 的话，把条目合并进去，别整个覆盖，保存后确认还是合法 JSON。
- 改完要重启 Claude Code 才生效。
- afplay 那段是提示音，不想要就删。
- Stop 只在正常回答完时触发。新版文档里还有 StopFailure（因为 API 报错结束）和 Interrupt（被打断结束）两个事件，想连这两种也提醒，把同一条命令挂上去就行。

二、Codex：两种写法

写法 1，用 Codex 自带的通知。在 ~/.codex/config.toml 里加：

```toml
[tui]
notifications = ["agent-turn-complete", "approval-requested"]
```

agent-turn-complete 是跑完一轮，approval-requested 是要你批准命令。能不能弹横幅取决于终端：iTerm2、WezTerm 这类支持 OSC 9 的会弹，其他终端可能只响一声。可以在 [tui] 下加 notification_method，可选 auto、osc9、bel，默认 auto。

写法 2，用 notify 调系统通知，任何终端都能弹。这行要放在 ~/.codex/config.toml 的最外层，也就是任何 [xxx] 段落之前：

```toml
notify = ["osascript", "-e", 'display notification "Codex finished" with title "Codex"']
```

两个坑：
- notify 写在项目里的 .codex/config.toml 不生效，官方文档写明了 Codex 会忽略项目配置里的 notify，只能写在用户目录那份。
- Codex 会把事件信息（一段 JSON）作为最后一个参数传给这条命令。上面这条用不到它，直接忽略；想在通知里显示更多内容，可以换成自己的脚本去解析这段 JSON。

三、通知没弹出来？

osascript 发的通知，macOS 通常算在「脚本编辑器」名下。去「系统设置 → 通知」里找到脚本编辑器，打开允许。专注模式开着的时候也会被拦。

最后说一句：只跑一个会话时，上面的通知就够了。我自己经常 Claude Code 和 Codex 同时开好几个，通知一条叠一条分不清是哪个，所以做了个小工具 NotchPulse，把每个助手的状态显示在 MacBook 刘海旁边，有 7 天免费试用：https://alpstar.dev/notchpulse/ 。上面的配置和它不冲突，可以都留着。

## 笔记


