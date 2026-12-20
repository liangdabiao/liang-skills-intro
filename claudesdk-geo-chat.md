# 给个网址就知道怎么改才容易被 AI 推荐？它做成对话工具了 —— claudesdk-geo-chat 介绍

代码仓库：https://github.com/liangdabiao/claudesdk-geo-chat

基于 Claude Agent SDK 的 GEO（生成式引擎优化）内容优化 Web 应用。输入 URL，系统自动调用 geo-content-optimizer 技能，跑 6 阶段分析流水线，生成中文内容优化建议报告。

![配图：给个网址就知道怎么改才容易被 AI 推荐？它做成对话工具了](assets/claudesdk-geo-chat/01.png)

## 它到底能做什么

- 网页输入 URL，不用自己配复杂流程
- 自动跑 6 阶段 GEO 分析
- 产出中文优化建议报告

## 怎么用

在支持 Skill 的 Agent（codex / workbuddy 等）里装好这个技能，直接用大白话下任务：

**场景 1：帮看看这个页面怎么改才容易被 AI 推荐**
你：帮看看这个页面怎么改才容易被 AI 推荐
AI：它抓取页面并跑 GEO 分析流水线

**场景 2：报告里说的改动怎么落地？**
你：报告里说的改动怎么落地？
AI：它按问题点给出具体改文案建议

## 谁适合用

- 做 GEO、SEO 的运营
- 想让内容被 AI 引用的站点作者

## 一点说明 / 小提示

这是完整 Web 应用仓库，不只是 Skill 文档；需要运行服务。（GitHub 当前 10 star，最近推送 2026-05-29。）
