# 不会写代码也能分析表格？上传 CSV 让它自己写 Python 出图 —— claudesdk-data-chat 介绍

代码仓库：https://github.com/liangdabiao/claudesdk-data-chat

通过自然语言对话完成数据分析的 Web 应用。基于 Claude Agent SDK，内置 19 个数据分析技能，支持上传 CSV/Excel 文件，AI 自己编写并执行 Python 代码，输出图表和分析报告。

![配图：不会写代码也能分析表格？上传 CSV 让它自己写 Python 出图](assets/claudesdk-data-chat/01.png)

## 它到底能做什么

- 上传表格，用大白话提问题
- 内置 19 个数据分析技能
- AI 写代码、跑代码、出图和报告

## 怎么用

在支持 Skill 的 Agent（codex / workbuddy 等）里装好这个技能，直接用大白话下任务：

**场景 1：这张表哪个区域卖得最好？**
你：这张表哪个区域卖得最好？
AI：它读表、计算并画出对比图

**场景 2：帮我做一份销售分析报告**
你：帮我做一份销售分析报告
AI：它按分析技能输出图表和文字结论

## 谁适合用

- 运营、销售、分析师
- 不会写 Python 但要分析表格的人

## 一点说明 / 小提示

这是完整 Web 应用仓库，不只是 Skill 文档；执行代码在服务端完成。（GitHub 当前 6 star，最近推送 2026-05-29。）
