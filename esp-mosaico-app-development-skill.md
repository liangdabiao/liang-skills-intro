# 给 ESP-Mosaico 写应用总踩坑？这份经验包让 Agent 少走弯路 —— esp-mosaico-app-development-skill 介绍

代码仓库：https://github.com/liangdabiao/esp-mosaico-app-development-skill

给 AI 编码助手用的开发经验包。沉淀 ESP-Mosaico 平台上开发应用和固件时实际跑通的工作流、平台能力与踩坑记录，先用模拟器、单测等便宜检查拦住问题，再做十几分钟起步的固件构建和上机验证。

![配图：给 ESP-Mosaico 写应用总踩坑？这份经验包让 Agent 少走弯路](assets/esp-mosaico-app-development-skill/01.png)

## 它到底能做什么

- 把实际跑通的开发流程写成 Agent 可照做的步骤
- 先便宜检查再上机，减少反复烧录
- 记录真实踩过的坑和平台能力边界

## 怎么用

在支持 Skill 的 Agent（codex / workbuddy 等）里装好这个技能，直接用大白话下任务：

**场景 1：我要在 ESP-Mosaico 上做一个新应用**
你：我要在 ESP-Mosaico 上做一个新应用
AI：它先给工作流和检查清单，再进入构建

**场景 2：固件构建失败了怎么排查？**
你：固件构建失败了怎么排查？
AI：它按经验包里的常见坑逐项排查

## 谁适合用

- 在 ESP-Mosaico 上做开发的工程师
- 用 Agent 写嵌入式应用的开发者

## 一点说明 / 小提示

这是给 Agent 用的 Skill，不是手机 App；实际开发仍需要硬件与工具链。（GitHub 当前 2 star，最近推送 2026-10-21。）
