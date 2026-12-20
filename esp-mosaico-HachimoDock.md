# 想让 AI 编码助手的工作状态变成桌面宠物？它搬到小方块屏上了 —— esp-mosaico-HachimoDock 介绍

代码仓库：https://github.com/liangdabiao/esp-mosaico-HachimoDock

HachimoDock（哈基米机）在 ESP-Mosaico（ESP32-S31、480×480 触摸屏）上的移植版：把 PC 上 AI Agent 的工作状态变成桌宠的表情、会话气泡和提醒。

![配图：想让 AI 编码助手的工作状态变成桌面宠物？它搬到小方块屏上了](assets/esp-mosaico-HachimoDock/01.png)

## 它到底能做什么

- 把 Agent 状态映射到桌宠表情和气泡
- 适配 480×480 方形触摸屏
- 带会话提醒，一眼看到 AI 在干什么

## 怎么用

在支持 Skill 的 Agent（codex / workbuddy 等）里装好这个技能，直接用大白话下任务：

**场景 1：把我的 Codex 工作状态接到桌宠上**
你：把我的 Codex 工作状态接到桌宠上
AI：它说明如何连接状态源并在屏幕上展示

**场景 2：怎么换一套表情？**
你：怎么换一套表情？
AI：它按资源结构给出替换方法

## 谁适合用

- 喜欢桌宠的开发者
- ESP-Mosaico 玩家

## 一点说明 / 小提示

这是硬件应用仓库，含给 Agent 用的开发说明；需要对应硬件。（GitHub 当前 10 star，最近推送 2026-10-24。）
