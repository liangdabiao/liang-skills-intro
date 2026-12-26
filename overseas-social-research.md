# 想验证一个出海想法？它扫完五平台再给 0-100 分 —— overseas-social-research 介绍

代码仓库：https://github.com/liangdabiao/overseas-social-research-skill

海外社媒调研 / 出海市场验证器：基于 Monid 数据接口，一次采集 TikTok、Instagram、YouTube、Reddit、X 的公开帖子与评论，提炼需求、痛点、竞品方案与情绪，给出 0-100 综合评分并生成自包含 HTML 调研报告。

![配图：想验证一个出海想法](assets/overseas-social-research/01.png)

## 它到底能做什么

- 五平台一次采集：搜索、评论、去重、归一化全封装在脚本里
- AI 分析给出痛点、信号、情绪与 0-100 分，最后出可分享的 HTML 报告
- 成本透明：快速模式约 $0.001–0.005/次，余额不足会先提示充值

## 怎么用

在支持 Skill 的 Agent（codex / workbuddy 等）里装好这个技能，直接用大白话下任务：

**场景 1：便携榨汁杯在欧美有没有市场？**
你：便携榨汁杯在欧美有没有市场？
AI：给英文搜索词和平台范围，采集后输出评分与调研报告

**场景 2：TikTok 上 deepseek 的声量怎么样？**
你：TikTok 上 deepseek 的声量怎么样？
AI：按时间范围拉帖子与评论，输出声量趋势与情绪结论


## 谁适合用

- 做出海选品/独立站的卖家
- 海外市场与社媒运营

## 一点说明 / 小提示

需要 Monid CLI 与 MONID_API_KEY，数据按次扣费。（GitHub 当前 23 star，最近推送 2026-12-23。）
