---
slug: datasette-10a49
name: Datasette
builder: ''
category: AI + 开发
summary_zh: 数据分析师或后端开发者在整理 CSV、SQLite 等表格数据时打开 Datasette，把宽表中一列或多列抽取到另一张表并用外键关联，再通过 API 浏览器查询结果；配置权限时，系统记录最近
  200 次权限检查并只标记真正拦截用户操作的检查，供插件读取，最终由用户自行确认权限策略是否正确。
inspiration: 趋势：数据发布工具开始把“拆表建外键”和“权限调试”这类原本靠手写 SQL 与日志排查的步骤收进产品本身。切入：可从面向数据记者的公开数据集发布、或面向内部团队的 SQLite
  数据门户切入，按托管实例或权限审计服务收费；具体定价未披露。
summary_en: Data analysts or backend developers open Datasette when cleaning tabular data such as CSV
  or SQLite files, extract one or more columns from a wide table into another table linked by a foreign
  key, and query the result through an API explorer; when configuring permissions, it records the 200
  most recent permission checks and marks only those that gated a real user action, which plugins can
  read, leaving the user to confirm the policy is correct.
inspiration_en: 'Trend: data publishing tools are folding steps like splitting tables with foreign keys
  and debugging permissions, previously done with hand-written SQL and log digging, into the product itself.
  Entry: target public dataset publishing for data journalists or internal SQLite data portals, charging
  for hosted instances or permission auditing; pricing is not disclosed.'
priority_review: false
project_type: open_source
industries:
- 软件与信息服务
- 数据分析
industries_en:
- Software and IT services
- Data analytics
jobs:
- 数据分析师或后端开发者在整理 CSV、SQLite 等表格数据时，需要把宽表中的一列或多列拆到独立表并建立外键关系，以便发布可查询的数据集
- 开发者在为 Datasette 实例配置访问权限时，需要排查某次请求中哪些权限检查真正拦截了用户操作，以修正权限策略
jobs_en:
- Data analysts or backend developers cleaning tabular data such as CSV or SQLite files need to split
  one or more columns from a wide table into a separate table with a foreign key so the dataset can be
  published and queried
- Developers configuring access permissions on a Datasette instance need to identify which permission
  checks actually blocked a user action in a request so they can fix the policy
regions: []
regions_en: []
open_source: true
url: https://simonwillison.net/2026/Dec/16/datasette/
canonical_url: https://simonwillison.net/2026/Dec/16/datasette
summary: 'Release: datasette 1.0a49 I covered the biggest feature in this release in this advent video
  a couple of days ago: column extraction, allowing you to select one or more columns in a table and extract
  them out to another table, referenced by a foreign key. The release also features a new API explorer
  - try that out here - as well as an improved system for tracking and then debugging permission checks.
  Datasette tracks the 200 most recent permission checks that were performed, so users with the permissions-debug
  permission can debug permissions policies. This interface was pretty noisy, since a page might run dozens
  of permission checks just for things like seeing if the user should have a visible "edit" button or
  not. Datasette core now marks permission checks as "used" when they gate a real action that the user
  has performed - like updating or deleting a row. Plugins can then use the new request_permission_checks()
  hook to take custom actions against the list of checks used during a request. Tags: datasette , annotated-release-notes'
first_seen: '2026-12-16T09:52:07Z'
last_seen: '2026-12-16T09:52:07Z'
status: queued
sources:
- marketfeeds
sightings:
- source: marketfeeds
  url: https://simonwillison.net/2026/Dec/16/datasette/
  seen_at: '2026-12-16T09:52:07Z'
  metrics: {}
  kind: news
---

# Datasette

Release: datasette 1.0a49 I covered the biggest feature in this release in this advent video a couple of days ago: column extraction, allowing you to select one or more columns in a table and extract them out to another table, referenced by a foreign key. The release also features a new API explorer - try that out here - as well as an improved system for tracking and then debugging permission checks. Datasette tracks the 200 most recent permission checks that were performed, so users with the permissions-debug permission can debug permissions policies. This interface was pretty noisy, since a page might run dozens of permission checks just for things like seeing if the user should have a visible "edit" button or not. Datasette core now marks permission checks as "used" when they gate a real action that the user has performed - like updating or deleting a row. Plugins can then use the new request_permission_checks() hook to take custom actions against the list of checks used during a request. Tags: datasette , annotated-release-notes

## 笔记


