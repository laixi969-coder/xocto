---
slug: reduce-block-storage-costs-with-amazon-ebs-adaptive-volumes
name: Reduce block storage costs with Amazon EBS Adaptive Volumes and AWS Transform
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
url: https://aws.amazon.com/blogs/machine-learning/reduce-block-storage-costs-with-amazon-ebs-adaptive-volumes-and-aws-transform/
canonical_url: https://aws.amazon.com/blogs/machine-learning/reduce-block-storage-costs-with-amazon-ebs-adaptive-volumes-and-aws-transform
summary: When enterprises migrate to AWS, their block storage volumes typically arrive at the size they
  were provisioned on-premises. On-premises, teams size a volume for the capacity a workload will need
  over its full lifecycle and provision that up front. Much of that capacity then sits empty while waiting
  for growth. For example, a volume provisioned at 1,000 GiB might hold only 300 GiB of data. On-premises,
  the array is already paid for, so unused capacity costs nothing extra. On AWS, most Amazon Elastic Block
  Store (Amazon EBS) volume types, including gp3 and io2, bill on provisioned capacity. If you migrate
  that on-premises volume as it is, you pay for all 1,000 GiB every month, even though only 300 GiB holds
  data. Across hundreds or thousands of volumes, that adds up to a large, avoidable cost. AWS addresses
  this in two ways. Amazon EBS Adaptive Volumes, gp3a and io2a , are SSD-backed volumes that bill storage
  on the data you store, not on the full provisioned volume size. That means you can keep your on-premises
  disk sizes without right-sizing first. AWS Transform recommends the right EBS volume type for each workload
  during a migration assessment, then carries that recommendation into migration
first_seen: '2027-01-01T02:46:11Z'
last_seen: '2027-01-01T02:46:11Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/reduce-block-storage-costs-with-amazon-ebs-adaptive-volumes-and-aws-transform/
  seen_at: '2027-01-01T02:46:11Z'
  metrics: {}
  kind: news
---

# Reduce block storage costs with Amazon EBS Adaptive Volumes and AWS Transform

When enterprises migrate to AWS, their block storage volumes typically arrive at the size they were provisioned on-premises. On-premises, teams size a volume for the capacity a workload will need over its full lifecycle and provision that up front. Much of that capacity then sits empty while waiting for growth. For example, a volume provisioned at 1,000 GiB might hold only 300 GiB of data. On-premises, the array is already paid for, so unused capacity costs nothing extra. On AWS, most Amazon Elastic Block Store (Amazon EBS) volume types, including gp3 and io2, bill on provisioned capacity. If you migrate that on-premises volume as it is, you pay for all 1,000 GiB every month, even though only 300 GiB holds data. Across hundreds or thousands of volumes, that adds up to a large, avoidable cost. AWS addresses this in two ways. Amazon EBS Adaptive Volumes, gp3a and io2a , are SSD-backed volumes that bill storage on the data you store, not on the full provisioned volume size. That means you can keep your on-premises disk sizes without right-sizing first. AWS Transform recommends the right EBS volume type for each workload during a migration assessment, then carries that recommendation into migration

## 笔记


