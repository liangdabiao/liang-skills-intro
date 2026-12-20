# 小机器上想听央广？它把 radio.cn 官方流搬了进来 —— ai-passport-cnr-radio 介绍

代码仓库：https://github.com/liangdabiao/ai-passport-cnr-radio

AI Passport 上的央广播音机：接 radio.cn 官方电台，在设备端完成 HLS/AAC 流媒体播放。

![配图：小机器上想听央广？它把 radio.cn 官方流搬了进来](assets/ai-passport-cnr-radio/01.png)

## 它到底能做什么

- 接央广官方电台源
- 设备端直接解 HLS/AAC 流
- 适配 AI Passport 的操作方式

## 怎么用

在支持 Skill 的 Agent（codex / workbuddy 等）里装好这个技能，直接用大白话下任务：

**场景 1：怎么在 AI Passport 上听央广？**
你：怎么在 AI Passport 上听央广？
AI：它给出安装与播放步骤

**场景 2：为什么某个台放不出来？**
你：为什么某个台放不出来？
AI：它按流媒体格式和地址排查

## 谁适合用

- AI Passport 玩家
- 喜欢听广播的小设备用户

## 一点说明 / 小提示

这是硬件应用仓库，含给 Agent 用的开发说明；需要对应硬件和网络。（GitHub 当前 1 star，最近推送 2026-10-23。）
