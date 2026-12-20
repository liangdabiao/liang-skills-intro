# 生图提示词老写不好？它用 JSON 结构化地生成和修改 —— image-prompt-studio 介绍

代码仓库：https://github.com/liangdabiao/image-prompt-studio

结构化 JSON 提示词生成与修改 Skill。一句话生成完整 JSON 绘图提示词，也能对已有提示词做最小化修改、从参考图反推提示词；内置字段规范、下拉词库、9 套预设和 apiz-cli 生图手册。

![配图：生图提示词老写不好？它用 JSON 结构化地生成和修改](assets/image-prompt-studio/01.png)

## 它到底能做什么

- 一句话 → 完整结构化 JSON 提示词
- 已有提示词精准最小化修改，不动其他字段
- 兼容 Nano Banana / GPT-Image 双模型家族，走 apiz-cli 生图

## 怎么用

在支持 Skill 的 Agent（codex / workbuddy 等）里装好这个技能，直接用大白话下任务：

**场景 1：帮我写一张二次元立绘的 JSON 提示词**
你：帮我写一张二次元立绘的 JSON 提示词
AI：它按字段规范生成完整提示词，并给出预设参考

**场景 2：只把背景改成夜景，其他别动**
你：只把背景改成夜景，其他别动
AI：它做最小化修改，只改背景相关字段

## 谁适合用

- 用 AI 生图的设计师和创作者
- 想要系列作品风格一致的人

## 一点说明 / 小提示

它是给 Agent 用的 Skill，不是绘图工具；实际生图依赖 apiz-cli 和对应模型账号。（GitHub 当前 51 star，最近推送 2026-10-15。）
