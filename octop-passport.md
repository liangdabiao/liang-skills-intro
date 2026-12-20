# 想把 AI Passport 变成自己的语音终端？它接的是自托管 Octop —— octop-passport 介绍

代码仓库：https://github.com/liangdabiao/octop-passport

把 AI Passport 变成口袋语音终端：按住 OK 说话，录音上传做语音转写，再送给自托管的 Octop 智能体处理，结果回到小屏上显示。

![配图：想把 AI Passport 变成自己的语音终端？它接的是自托管 Octop](assets/octop-passport/01.png)

## 它到底能做什么

- 按住说话、松开发送的语音交互
- 接自托管 Octop，不走第三方托管
- 转写与回答结果在设备端呈现

## 怎么用

在支持 Skill 的 Agent（codex / workbuddy 等）里装好这个技能，直接用大白话下任务：

**场景 1：我想用自己搭的 Octop 接设备**
你：我想用自己搭的 Octop 接设备
AI：它给出服务端与设备端配置步骤

**场景 2：语音识别结果不对怎么调？**
你：语音识别结果不对怎么调？
AI：它按链路定位是录音、转写还是智能体环节

## 谁适合用

- 自托管 Octop 的用户
- AI Passport 硬件玩家

## 一点说明 / 小提示

这是硬件应用仓库，含给 Agent 用的说明；需要对应设备和自建服务。（GitHub 当前 1 star，最近推送 2026-10-14。）
