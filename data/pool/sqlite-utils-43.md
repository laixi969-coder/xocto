---
slug: sqlite-utils-43
name: sqlite-utils 4.3
builder: ''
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
url: https://simonwillison.net/2026/Dec/10/sqlite-utils/
canonical_url: https://simonwillison.net/2026/Dec/10/sqlite-utils
summary: 'Release: sqlite-utils 4.3 As is increasingly the case this month, recording an advent calendar
  video about migrations in sqlite-utils inspired me to add a new feature: you can now create and update
  migration files using the CLI . Here''s an example: sqlite-utils create-table creatures.db \ creatures
  id integer name text --pk id -R sqlite-utils add-column creatures.db \ creatures weight float --record
  -R is short for --record - in both cases it means that instead of applying the specified change to the
  database that change should instead be written to a migrations.py file. Having constructed that file,
  you can apply those migrations to a database like this: sqlite-utils migrate creatures.db Tags: sqlite-utils
  , schema-migrations , sqlite'
first_seen: '2026-12-11T11:35:17Z'
last_seen: '2026-12-11T11:35:17Z'
status: pending_filter
sources:
- marketfeeds
sightings:
- source: marketfeeds
  url: https://simonwillison.net/2026/Dec/10/sqlite-utils/
  seen_at: '2026-12-11T11:35:17Z'
  metrics: {}
  kind: news
---

# sqlite-utils 4.3

Release: sqlite-utils 4.3 As is increasingly the case this month, recording an advent calendar video about migrations in sqlite-utils inspired me to add a new feature: you can now create and update migration files using the CLI . Here's an example: sqlite-utils create-table creatures.db \ creatures id integer name text --pk id -R sqlite-utils add-column creatures.db \ creatures weight float --record -R is short for --record - in both cases it means that instead of applying the specified change to the database that change should instead be written to a migrations.py file. Having constructed that file, you can apply those migrations to a database like this: sqlite-utils migrate creatures.db Tags: sqlite-utils , schema-migrations , sqlite

## 笔记


