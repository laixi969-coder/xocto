---
slug: scale-your-existing-agent-cli-with-aws-batch-and-amazon-bedr
name: Scale your existing agent CLI with AWS Batch and Amazon Bedrock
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
url: https://aws.amazon.com/blogs/machine-learning/scale-your-existing-agent-cli-with-aws-batch-and-amazon-bedrock/
canonical_url: https://aws.amazon.com/blogs/machine-learning/scale-your-existing-agent-cli-with-aws-batch-and-amazon-bedrock
summary: 'You built an agent CLI, and it works. Maybe it is a Claude Code plugin, a Kiro CLI configuration,
  or an agent you assembled on a framework such as Strands Agents. You tuned the prompts, defined the
  tools, and validated the output on a single work item. Now you need it to run across thousands of items,
  unattended. One malformed input must not take down the run. You need to know what each item cost, not
  what the batch cost. And if the run fails halfway through, you need to resubmit it without paying twice
  for the items that already succeeded. Most teams meet that requirement by rebuilding the agent as a
  distributed system of orchestrated service calls, which means re-earning correctness they already have.
  There is a less expensive path: package the agent as it stands into a container image, and run one container
  per work item on AWS Batch with AWS Fargate, using Amazon Bedrock for model access. The agent runs unchanged.
  It reads its input from a local file and writes its output to a local file, exactly as it does on your
  laptop, and the surrounding architecture supplies the scale, the isolation, and the accounting. Wrapping'
first_seen: '2026-12-08T07:43:35Z'
last_seen: '2026-12-08T07:43:35Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/scale-your-existing-agent-cli-with-aws-batch-and-amazon-bedrock/
  seen_at: '2026-12-08T07:43:35Z'
  metrics: {}
  kind: news
---

# Scale your existing agent CLI with AWS Batch and Amazon Bedrock

You built an agent CLI, and it works. Maybe it is a Claude Code plugin, a Kiro CLI configuration, or an agent you assembled on a framework such as Strands Agents. You tuned the prompts, defined the tools, and validated the output on a single work item. Now you need it to run across thousands of items, unattended. One malformed input must not take down the run. You need to know what each item cost, not what the batch cost. And if the run fails halfway through, you need to resubmit it without paying twice for the items that already succeeded. Most teams meet that requirement by rebuilding the agent as a distributed system of orchestrated service calls, which means re-earning correctness they already have. There is a less expensive path: package the agent as it stands into a container image, and run one container per work item on AWS Batch with AWS Fargate, using Amazon Bedrock for model access. The agent runs unchanged. It reads its input from a local file and writes its output to a local file, exactly as it does on your laptop, and the surrounding architecture supplies the scale, the isolation, and the accounting. Wrapping

## 笔记


