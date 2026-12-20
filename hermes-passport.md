# 把 AI Passport 接到 Hermes 智能体？这个仓库做了适配 —— hermes-passport 介绍

代码仓库：https://github.com/liangdabiao/hermes-passport

Hermes agent 在 AI Passport 上的适配仓库：把三键小设备接进 Hermes 智能体生态，作为语音/文本交互的端侧入口。

![配图：把 AI Passport 接到 Hermes 智能体？这个仓库做了适配](assets/hermes-passport/01.png)

## 它到底能做什么

- AI Passport 与 Hermes agent 的连接层
- 端侧交互适配，设备可作为智能体入口
- 便于继续扩展自己的设备端应用

## 怎么用

在支持 Skill 的 Agent（codex / workbuddy 等）里装好这个技能，直接用大白话下任务：

**场景 1：怎么让 AI Passport 连到 Hermes？**
你：怎么让 AI Passport 连到 Hermes？
AI：它按仓库说明给出配置和连接方式

**场景 2：设备端怎么加一个自定义指令？**
你：设备端怎么加一个自定义指令？
AI：它按适配层结构给出改法

## 谁适合用

- AI Passport 玩家
- 自建 Hermes 智能体的开发者

## 一点说明 / 小提示

这是硬件适配仓库，含给 Agent 用的说明；需要对应设备与 Hermes 服务。（GitHub 当前 0 star，最近推送 2026-10-21。）
