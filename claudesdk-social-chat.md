# 想跨平台研究社媒话题？它把 14 个平台的数据接进对话 —— claudesdk-social-chat 介绍

代码仓库：https://github.com/liangdabiao/claudesdk-social-chat

基于 Claude Agent SDK + TikHub API 的社交媒体深度研究 Web 应用。集成 14 个社媒平台数据访问能力和 Web 深度研究技能，支持多 Agent 并行研究、自动引用标注，生成结构化报告。

![配图：想跨平台研究社媒话题？它把 14 个平台的数据接进对话](assets/claudesdk-social-chat/01.png)

## 它到底能做什么

- 14 个平台数据接入，跨平台查话题和账号
- 多 Agent 并行研究，自动标注引用
- 输出结构化研究报告

## 怎么用

在支持 Skill 的 Agent（codex / workbuddy 等）里装好这个技能，直接用大白话下任务：

**场景 1：这个话题在 TikTok 和小红书上一样火吗？**
你：这个话题在 TikTok 和小红书上一样火吗？
AI：它跨平台取数并做对比分析

**场景 2：帮我找这条视频下的高赞评论**
你：帮我找这条视频下的高赞评论
AI：它调用社媒数据接口整理评论

## 谁适合用

- 社媒研究员、舆情分析师
- 做跨平台内容调研的运营

## 一点说明 / 小提示

这是完整 Web 应用仓库，不只是 Skill 文档；调用平台数据需要对应令牌。（GitHub 当前 9 star，最近推送 2026-05-29。）
