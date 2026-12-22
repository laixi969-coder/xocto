---
slug: github-44
name: Veilway
builder: TheBlind
category: AI + 开发
summary_zh: 开发团队通过第三方中转站运行编码 Agent 时，Agent 读取 .env、环境变量或报错日志会把数据库密码和 SSH 私钥带进请求体。Veilway 在本机网关内存中保存凭据，Agent
  经本机鉴权隧道照常执行 psql、mysql、redis-cli、curl、ssh，本机磁盘与上下文不留明文密钥，并可把配置共享给同事、即时撤权。
inspiration: 趋势：编码 Agent 大量经由第三方中转站调用模型，凭据随上下文外泄成为新的安全环节。切入：从需要共享测试库和服务器权限的中小开发团队进入，卖点是不发密码的团队共享与秒级撤权；开源版可作获客，企业版可围绕审计与
  Vault 集成收费。
summary_en: When development teams run coding agents through third-party relays, an agent reading .env
  files, environment variables or error logs can push database passwords and SSH keys into request bodies.
  Veilway keeps credentials in local gateway memory so agents still run psql, mysql, redis-cli, curl and
  ssh through a local authenticated tunnel, leaving no plaintext keys on disk or in context, and lets
  teams share configurations with instant revocation.
inspiration_en: 'Trend: coding agents increasingly call models through third-party relays, making credential
  leakage via context a new security step. Entry: start with small development teams that share test databases
  and server access, selling password-free team sharing and second-level revocation; the open-source edition
  can drive adoption while an enterprise edition charges for audit and Vault integration.'
priority_review: false
project_type: open_source
industries:
- 软件开发
- 信息技术服务
industries_en:
- Software Development
- IT Services
jobs:
- 开发团队在通过第三方中转站运行 Claude Code、Codex、Cursor 等编码 Agent 时，处理 .env、环境变量和报错日志中的数据库密码与 SSH 私钥，防止凭据进入请求体
- 开发团队在向同事共享测试数据库或服务器访问权限时，处理凭据分发与离职撤权，避免明文密码流转
jobs_en:
- Development teams running coding agents such as Claude Code, Codex or Cursor through third-party relays
  handle database passwords and SSH keys in .env files, environment variables and error logs to keep credentials
  out of request bodies
- Development teams sharing access to test databases or servers handle credential distribution and offboarding
  revocation without passing plaintext passwords
regions:
- 全球
regions_en:
- Global
open_source: true
url: https://github.com/TheBlindM/Veilway
canonical_url: https://github.com/TheBlindM/Veilway
summary: "用中转站接 Claude Code / Codex / Cursor 时，Agent 只要顺手读了 `.env`、环境变量或报错日志，数据库密码和 SSH 私钥就会直接进请求体，躺在别人的日志硬盘里。\r\
  \n\r\n与其靠正则脱敏拼运气，最彻底的办法是**开发机根本不放明文密码**：我用 Rust 写了个开源的零凭据原生协议网关 [Veilway](https://github.com/TheBlindM/Veilway)，把凭据锁在自己网关内存里。\r\
  \n\r\n![Veilway 零凭据原生协议网关](https://iili.io/Sa1SpU8E.gif)\r\n\r\n- **中转站什么都拿不到**：Agent 只在 `127.0.0.1`\
  \ 拉起 DPoP 鉴权隧道，照常敲原生 `psql`、`mysql`、`redis-cli`、`curl`、`ssh`，上下文和本机磁盘零明文密钥。\r\n- **超方便分享给同事用**：配好的库或服务器直接一键共享到团队「共享空间」，**不用发密码、也不复制凭据**；同事配对自己的设备就能直接用，离职或撤权\
  \ **1 秒内切断活跃连接**。\r\n- **默认硬护栏**：SSH 默认禁 SFTP 与转发，支持 Vault 动态 5 分钟 SSH 证书；遇 `sudo` 自动弹本机终端由人输一次密码，绝不进大模型。\r\
  \n\r\n单容器内置 SQLite，免克隆直接跑：\r\n\r\n```bash\r\nexport VEILWAY_MASTER_KEY=\"$(openssl rand -hex 32)\"\r\
  \nprintf '⚠️ 请备份主密钥: %s\\n' \"$VEILWAY_MASTER_KEY\"\r\n\r\ndocker run -d --name veilway -p 127.0.0.1:8080:8080\
  \ \\\r\n  -e VEILWAY_MASTER_KEY=\"$VEILWAY_MASTER_KEY\" -v veilway-data:/data \\\r\n  ghcr.io/theblindm/veilway:latest\r\
  \n```\r\n\r\n开源地址（Apache-2.0）：https://github.com/TheBlindM/Veilway\r\n\r\n大家平时用中转站跑 Agent 都是怎么防泄密、怎么和同事共享测试环境的？"
first_seen: '2026-12-22T03:20:29Z'
last_seen: '2026-12-22T03:20:29Z'
status: queued
sources:
- v2ex
sightings:
- source: v2ex
  url: https://github.com/TheBlindM/Veilway
  seen_at: '2026-12-22T03:20:29Z'
  metrics:
    comments: 4
  kind: product
---

# Veilway

用中转站接 Claude Code / Codex / Cursor 时，Agent 只要顺手读了 `.env`、环境变量或报错日志，数据库密码和 SSH 私钥就会直接进请求体，躺在别人的日志硬盘里。

与其靠正则脱敏拼运气，最彻底的办法是**开发机根本不放明文密码**：我用 Rust 写了个开源的零凭据原生协议网关 [Veilway](https://github.com/TheBlindM/Veilway)，把凭据锁在自己网关内存里。

![Veilway 零凭据原生协议网关](https://iili.io/Sa1SpU8E.gif)

- **中转站什么都拿不到**：Agent 只在 `127.0.0.1` 拉起 DPoP 鉴权隧道，照常敲原生 `psql`、`mysql`、`redis-cli`、`curl`、`ssh`，上下文和本机磁盘零明文密钥。
- **超方便分享给同事用**：配好的库或服务器直接一键共享到团队「共享空间」，**不用发密码、也不复制凭据**；同事配对自己的设备就能直接用，离职或撤权 **1 秒内切断活跃连接**。
- **默认硬护栏**：SSH 默认禁 SFTP 与转发，支持 Vault 动态 5 分钟 SSH 证书；遇 `sudo` 自动弹本机终端由人输一次密码，绝不进大模型。

单容器内置 SQLite，免克隆直接跑：

```bash
export VEILWAY_MASTER_KEY="$(openssl rand -hex 32)"
printf '⚠️ 请备份主密钥: %s\n' "$VEILWAY_MASTER_KEY"

docker run -d --name veilway -p 127.0.0.1:8080:8080 \
  -e VEILWAY_MASTER_KEY="$VEILWAY_MASTER_KEY" -v veilway-data:/data \
  ghcr.io/theblindm/veilway:latest
```

开源地址（Apache-2.0）：https://github.com/TheBlindM/Veilway

大家平时用中转站跑 Agent 都是怎么防泄密、怎么和同事共享测试环境的？

## 笔记


