# 想抓抖音、小红书、TikTok 的数据？这个新版助手直接查接口 —— tikhub_api_skill 介绍

代码仓库：https://github.com/liangdabiao/tikhub_api_skill

TikHub API 助手的独立仓库版。用中英文人话搜索 TikHub 平台上百个接口，查参数、看详情、发起请求取回公开数据，覆盖抖音、TikTok、小红书、B站、微博、知乎、快手、Instagram、YouTube、X、Reddit 等。

![配图：想抓抖音、小红书、TikTok 的数据？这个新版助手直接查接口](assets/tikhub_api_skill/01.png)

## 它到底能做什么

- 按关键词或自然语言找接口，按相关度排序
- 查看接口详情和必填参数，少瞎试
- 拿到令牌后可直接请求并整理返回结果

## 怎么用

在支持 Skill 的 Agent（codex / workbuddy 等）里装好这个技能，直接用大白话下任务：

**场景 1：帮我找查 TikTok 用户资料的接口**
你：帮我找查 TikTok 用户资料的接口
AI：它列出匹配接口和必填参数，也可直接代你请求

**场景 2：这个接口要传哪些参数？**
你：这个接口要传哪些参数？
AI：它把必填项逐条列清楚，并说明各参数怎么填

## 谁适合用

- 社媒数据分析师、运营、竞品调研人员
- 需要接社媒数据的开发者

## 一点说明 / 小提示

站内旧文章 tikhub-api-helper 原先指向 claudesdk-tikhub-chat 里的内嵌路径，现已改到这个独立仓库；正式使用需要自己的 TikHub API 令牌。（GitHub 当前 155 star，最近推送 2026-11-15。）
