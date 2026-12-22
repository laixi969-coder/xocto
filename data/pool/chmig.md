---
slug: chmig
name: Chmig
builder: saisrirampur
category: AI + 开发
summary_zh: 数据库管理员在无法访问 Postgres 预写日志（WAL）时使用 Chmig 迁移数据；工具接收源库数据并执行迁移，用户最终得到目标库中的迁移结果。具体支持的数据量、停机窗口和校验方式仍待核验。
inspiration: 趋势是数据库迁移工具开始覆盖无 WAL 权限的受限环境；切入可从托管数据库或云厂商切入，把迁移做成按实例或按数据量收费的托管服务，并附带校验报告。
summary_en: Database administrators use Chmig to migrate data when they cannot access Postgres write-ahead
  logs (WAL); the tool receives source data and performs the migration, leaving the user with migrated
  data in the target database. Supported data volumes, downtime windows and verification methods remain
  unverified.
inspiration_en: The trend is migration tools covering restricted environments without WAL access; an entry
  point is managed database or cloud providers offering migration as a hosted service charged per instance
  or data volume, bundled with a verification report.
priority_review: false
project_type: open_source
industries:
- 软件
- 信息技术服务
industries_en:
- software
- IT services
jobs:
- 数据库管理员在无法访问 WAL 时把 Postgres 数据迁移到目标库
jobs_en:
- Database administrators migrating Postgres data to a target database without WAL access
regions: []
regions_en: []
open_source: true
url: https://github.com/ClickHouse/chmig
canonical_url: https://github.com/ClickHouse/chmig
summary: migrate Postgres without WAL access
first_seen: '2026-12-22T03:20:31Z'
last_seen: '2026-12-22T03:20:31Z'
status: watching
sources:
- hackernews
sightings:
- source: hackernews
  url: https://github.com/ClickHouse/chmig
  seen_at: '2026-12-22T03:20:31Z'
  metrics:
    points: 6
    comments: 0
  kind: product
---

# Chmig

migrate Postgres without WAL access

## 笔记


