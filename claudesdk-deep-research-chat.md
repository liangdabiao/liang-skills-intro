# 一个问题派 10 个 AI 去查？它把深度研究做成了并行流水线 —— claudesdk-deep-research-chat 介绍

代码仓库：https://github.com/liangdabiao/claudesdk-deep-research-chat

基于 Claude Agent SDK 的多 Agent 并行深度研究平台。输入问题后，调度 deep-research 主 Agent，部署 1–10 个并行研究子 Agent，用 web_search、web_fetch、Playwright 独立研究，最后综合撰写报告并自动加来源引用。

![配图：一个问题派 10 个 AI 去查？它把深度研究做成了并行流水线](assets/claudesdk-deep-research-chat/01.png)

## 它到底能做什么

- 1–10 个子 Agent 并行调研
- 搜索、抓网页、浏览器操作三件套齐备
- 报告自动带来源引用

## 怎么用

在支持 Skill 的 Agent（codex / workbuddy 等）里装好这个技能，直接用大白话下任务：

**场景 1：帮我把这个主题研究透**
你：帮我把这个主题研究透
AI：它拆成多个子问题并行调研再汇总

**场景 2：这些引用点得开吗？**
你：这些引用点得开吗？
AI：它按来源清单核对每条引用

## 谁适合用

- 研究员、分析师
- 需要多源交叉验证的调研人员

## 一点说明 / 小提示

这是完整 Web 应用仓库，不只是 Skill 文档；需要运行服务。（GitHub 当前 7 star，最近推送 2026-05-29。）
