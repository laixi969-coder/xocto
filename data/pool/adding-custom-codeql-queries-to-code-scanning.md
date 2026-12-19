---
slug: adding-custom-codeql-queries-to-code-scanning
name: Adding custom CodeQL queries to Code Scanning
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
url: https://blog.github.com/security/adding-custom-codeql-queries-to-code-scanning/
canonical_url: https://blog.github.com/security/adding-custom-codeql-queries-to-code-scanning
summary: 'CodeQL is a static code analysis tool that finds vulnerabilities in code and is built into GitHub’s
  Code Scanning . In most cases, the default setting is sufficient, but for others, for example, when
  you would like to catch bug classes specific to your codebase, it could be beneficial to set up custom
  CodeQL queries. CodeQL finds vulnerabilities by taking the source code of a project, parsing that code
  into a database of facts about your source code—a CodeQL database—and then running specialized CodeQL
  queries which spot vulnerable patterns in the code. Maintainers of open source repositories on GitHub
  can enable Code Scanning with CodeQL for free to detect vulnerabilities in their projects. Code Scanning
  launches a GitHub Actions workflow which runs CodeQL analyses for various vulnerability types and then
  uploads their results to the Code Scanning tab of your repository. You can configure Code Scanning with
  CodeQL in one of the three ways: Default setup , which automatically chooses the languages to analyze,
  query suite to run, and events that trigger scans. Advanced setup , which adds the CodeQL workflow to
  your repository. Since CodeQL is run using an actions workflow, it can be customized like any actions
  workflow'
first_seen: '2026-12-19T01:18:32Z'
last_seen: '2026-12-19T01:18:32Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://blog.github.com/security/adding-custom-codeql-queries-to-code-scanning/
  seen_at: '2026-12-19T01:18:32Z'
  metrics: {}
  kind: news
---

# Adding custom CodeQL queries to Code Scanning

CodeQL is a static code analysis tool that finds vulnerabilities in code and is built into GitHub’s Code Scanning . In most cases, the default setting is sufficient, but for others, for example, when you would like to catch bug classes specific to your codebase, it could be beneficial to set up custom CodeQL queries. CodeQL finds vulnerabilities by taking the source code of a project, parsing that code into a database of facts about your source code—a CodeQL database—and then running specialized CodeQL queries which spot vulnerable patterns in the code. Maintainers of open source repositories on GitHub can enable Code Scanning with CodeQL for free to detect vulnerabilities in their projects. Code Scanning launches a GitHub Actions workflow which runs CodeQL analyses for various vulnerability types and then uploads their results to the Code Scanning tab of your repository. You can configure Code Scanning with CodeQL in one of the three ways: Default setup , which automatically chooses the languages to analyze, query suite to run, and events that trigger scans. Advanced setup , which adds the CodeQL workflow to your repository. Since CodeQL is run using an actions workflow, it can be customized like any actions workflow

## 笔记


