---
slug: build-conversational-voice-agents-on-webrtc-with-amazon-ivs
name: Build conversational voice agents on WebRTC with Amazon IVS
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
url: https://aws.amazon.com/blogs/machine-learning/build-conversational-voice-agents-on-webrtc-with-amazon-ivs/
canonical_url: https://aws.amazon.com/blogs/machine-learning/build-conversational-voice-agents-on-webrtc-with-amazon-ivs
summary: 'Users judge a conversational voice agent in the first few seconds. If replies lag or arrive
  in choppy bursts, the conversation stops feeling natural, no matter how capable the model is. WebRTC
  supports real-time communication over the internet, which makes it a natural fit for voice agents. However,
  running WebRTC reliably for users around the world is a major infrastructure project. Amazon Interactive
  Video Service (Amazon IVS) Real-Time Streaming manages that WebRTC infrastructure for you and delivers
  audio with latency as low as 80 milliseconds. With the recently released Amazon IVS Broadcast SDK for
  Linux, your server-side voice agent can join the same WebRTC session as your users. In this post, you
  build a conversational voice agent with Amazon Nova 2.5 Sonic and connect it to a web application using
  Amazon IVS. The sample has two parts: a web application and a Go service. The Go service bridges Amazon
  IVS and Nova 2.5 Sonic. It receives the user’s spoken audio, streams it to Nova 2.5 Sonic, and publishes
  the agent’s spoken reply back to the user. Amazon IVS handles the real-time media transport, so your
  application can focus on the conversation. The challenges of building voice agents in the real'
first_seen: '2026-12-11T11:35:16Z'
last_seen: '2026-12-11T11:35:16Z'
status: pending_filter
sources:
- officialfeeds
sightings:
- source: officialfeeds
  url: https://aws.amazon.com/blogs/machine-learning/build-conversational-voice-agents-on-webrtc-with-amazon-ivs/
  seen_at: '2026-12-11T11:35:16Z'
  metrics: {}
  kind: news
---

# Build conversational voice agents on WebRTC with Amazon IVS

Users judge a conversational voice agent in the first few seconds. If replies lag or arrive in choppy bursts, the conversation stops feeling natural, no matter how capable the model is. WebRTC supports real-time communication over the internet, which makes it a natural fit for voice agents. However, running WebRTC reliably for users around the world is a major infrastructure project. Amazon Interactive Video Service (Amazon IVS) Real-Time Streaming manages that WebRTC infrastructure for you and delivers audio with latency as low as 80 milliseconds. With the recently released Amazon IVS Broadcast SDK for Linux, your server-side voice agent can join the same WebRTC session as your users. In this post, you build a conversational voice agent with Amazon Nova 2.5 Sonic and connect it to a web application using Amazon IVS. The sample has two parts: a web application and a Go service. The Go service bridges Amazon IVS and Nova 2.5 Sonic. It receives the user’s spoken audio, streams it to Nova 2.5 Sonic, and publishes the agent’s spoken reply back to the user. Amazon IVS handles the real-time media transport, so your application can focus on the conversation. The challenges of building voice agents in the real

## 笔记


