# 一堆电商评论看不过来？上传表格它给你画像和看板 —— claudesdk-review-chat 介绍

代码仓库：https://github.com/liangdabiao/claudesdk-review-chat

基于 Claude Agent SDK 的电商评论分析 Web 应用。上传 CSV/Excel 评论文件，自动调用 simple-review-analyzer 技能，做 22 维度智能标签、用户画像识别、VOC 洞察和可视化看板。

![配图：一堆电商评论看不过来？上传表格它给你画像和看板](assets/claudesdk-review-chat/01.png)

## 它到底能做什么

- 上传 CSV/Excel 即可开始分析
- 22 维度标签和用户画像
- 可直接看的 VOC 洞察与可视化看板

## 怎么用

在支持 Skill 的 Agent（codex / workbuddy 等）里装好这个技能，直接用大白话下任务：

**场景 1：这批差评里用户最不满什么？**
你：这批差评里用户最不满什么？
AI：它跑标签和 VOC 分析，给出痛点排行

**场景 2：帮我看看买家人群画像**
你：帮我看看买家人群画像
AI：它按评论内容生成画像和典型语录

## 谁适合用

- 电商运营、产品经理
- 做用户研究和 VOC 分析的人

## 一点说明 / 小提示

这是完整 Web 应用仓库，不只是 Skill 文档；需要运行服务。（GitHub 当前 9 star，最近推送 2026-05-29。）
