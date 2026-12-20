# DeepSeek Harness 插件全家桶：49 个 dsh-* 一次看懂 —— deepseek-harness-plugins 介绍

代码仓库：https://github.com/liangdabiao/dsh-amazon-skills

2026 年 11 月起，项目里出现了一整批以 `dsh-` 开头的仓库。它们不是普通 App，而是 DeepSeek Harness（dsh）的侧栏插件：把原来独立的 Skill 打包成可在 dsh 面板里调用的零件，覆盖电商、投研、教育、内容创作、社媒情报等方向。

![配图：DeepSeek Harness 插件全家桶](assets/deepseek-harness-plugins/01.png)

## 这批插件能做什么

- **直接装进 dsh 用**：每个 `dsh-<名称>` 仓库就是一个插件工程，带自己的 SKILL.md 和脚本。
- **覆盖已有的热门方向**：亚马逊运营、A 股投研、GEO 优化、互动课件、手绘视频、社媒日报等，都能找到对应插件。
- **多数是已有 Skill 的 dsh 适配版**：例如 `dsh-amazon-skills` 打包 54 个亚马逊运营技能，`dsh-stock-research` 是股票尽调的 8 阶段框架，`dsh-edulab` 带 8 个学科课件技能。

## 怎么用

在 DeepSeek Harness 里加载对应插件，然后用大白话提需求：

**场景 1：做亚马逊选品调研**
你：帮我用 Sorftime 分析这个类目
AI：调用 `dsh-sorftime-research` 的技能链，给出选品分析。

**场景 2：做一节课的互动课件**
你：把这份讲义做成能翻页的课件
AI：调用 `dsh-interactive-courseware` 或 `dsh-edulab`，生成可直接上课的 HTML。

## 全部 49 个插件速查

| 仓库 | star | 最近推送 | 一句话 |
|---|---:|---|---|
| `dsh-realman-studio` | 55 | 2026-11-18 | 真人剧工坊：真人实拍质感 Seedance 短剧 dsh 插件（skill 快照+即梦官方 CLI 出图出片+跨集接力+机械事故安检）「真人实拍质感 Seedance 分镜」skill 搬进 |
| `dsh-amazon-image-studio` | 44 | 2026-11-16 | dsh-amazon-image-studio · 亚马逊图片工作台 DeepSeek Harness（dsh）插件：Amazon Listing / A+ 图片 AI 策划 + 逐张生图  |
| `dsh-resume-matcher` | 29 | 2026-11-16 | dsh-resume-matcher · 简历诊所 DeepSeek Harness（dsh）插件：HR 视角的中文简历深度优化工作台。上传简历（PDF/DOCX）+ 目标岗位 JD，会话模 |
| `dsh-reddit-research` | 22 | 2026-11-16 | dsh 插件：Reddit 调研台 — Arctic Shift 抓取 ，从 subreddit 抓取真实用户讨论（Arctic Shift 免认证档案 API），输出痛点评分卡、商业信号（ |
| `dsh-edulab` | 16 | 2026-11-21 | 课件实验室：把学科题目/知识点生成为单文件交互课件 HTML（8 个学科技能，Three.js/KaTeX/sympy 内核），dsh 全形态插件.. |
| `dsh-invest-radar` | 11 | 2026-11-16 | dsh-invest-radar · 投资雷达 DeepSeek Harness（dsh）插件：A股投资者的全球产业链资讯看板。12 大赛道一一对应 A股板块，106 个海外权威 RSS 源 |
| `dsh-interactive-courseware` | 9 | 2026-11-21 | dsh-interactive-courseware 课件放映厅 把一节课的讲义交给 agent，还你一套能直接上课的翻页互动课件——播放器、页面骨架、打包脚本、机械盘点、单文件打包、档案预 |
| `dsh-lego-forge` | 9 | 2026-12-02 | 积木工坊 · dsh-lego-forge 把一句话想法变成一套真实可拼的 LEGO 积木模型。引擎、零件几何与构建方法论源自 lego-forge（MIT），LDraw 零件几何 。Dee |
| `dsh-ecom-agent` | 8 | 2026-11-16 | dsh-ecom-agent · 亚马逊运营 Agent 工具箱 DeepSeek Harness（dsh）插件：15 个实战运营工具（市场调研/商品采集/广告报表确定性诊断/AI 生图/领 |
| `dsh-seedance-studio` | 7 | 2026-11-16 | dsh-seedance-studio 上美影短剧工坊（dsh-seedance-studio） 把 [smy-seedance-storyboard] 这套「上美影风格短剧」skill 搬 |
| `dsh-course-studio` | 7 | 2026-11-21 | dsh-course-studio · 课程工坊 基于 [Mathigon]交互教科书方法论的 dsh 插件：**用户提课程需求.dsh plugin: author Mathigon-st |
| `dsh-amazon-skills` | 6 | 2026-11-16 | dsh-amazon-skills · 亚马逊卖家工具箱 DeepSeek Harness（dsh）插件：54 个亚马逊运营技能随包分发（选品调研、Listing 优化、FBA 计算、PPC |
| `dsh-ecom-image` | 4 | 2026-11-16 | dsh-ecom-image · 电商视觉创作 DeepSeek Harness（dsh）插件：电商视觉创作技能——25 个场景模板（主图/场景/平铺/详情页/UGC/直播 等）、Campa |
| `dsh-geogebra-assistant` | 4 | 2026-11-16 | dsh-geogebra-assistant · GeoGebra 数学画板 DeepSeek Harness（dsh）插件：在侧栏里用自然语言画数学图形——模型生成 GeoGebra 命令 |
| `dsh-amazon-voc` | 3 | 2026-11-16 | dsh-amazon-voc · Amazon 评论智能分析（VOC） DeepSeek Harness（dsh）插件：Amazon 评论智能分析（VOC）——四维价值模型（人群场景/功能价 |
| `dsh-whiteboard-video` | 3 | 2026-11-16 | dsh-whiteboard-video · 手绘讲解视频 DeepSeek Harness（dsh）插件：图文讲解视频技能——把讲解稿变成「手绘会动的画面」讲解视频。图形由代码逐笔绘出、文 |
| `dsh-geo-analyzer` | 2 | 2026-11-16 | GEO 品牌雷达 · dsh 插件：六大 AI 搜索品牌可见度分析（提及率/排名/情绪/信源/竞品 + HTML 报告 + 侧栏看板）。向豆包、Kimi、DeepSeek、元宝、千问、百度六 |
| `dsh-geo-optimizer` | 2 | 2026-11-16 | dsh-geo-optimizer · GEO 工具箱 DeepSeek Harness（dsh）插件：生成式引擎优化（GEO）三个技能——让 ChatGPT、豆包、Perplexity、文 |
| `dsh-sorftime-research` | 2 | 2026-11-16 | dsh-sorftime-research · Amazon 选品研究 9 套 Amazon 选品分析方法技能（Sorftime / 卖家精灵 / Sif / 西柚）+ 一本「研究记录」：  |
| `dsh-seekword` | 2 | 2026-11-19 | 捕获英语生词 · AI 驱动的生词预习与闪卡学习 dsh 插件：多来源捕获（粘贴/YouTube 字幕/本地字幕/网页）→ agent 筛选制卡 → 单词本面板。移植自 SeekWord。d |
| `dsh-liang-publish` | 2 | 2026-11-20 | 梁工发布中控：视频发四平台（B站/小红书/抖音/视频号），bsk 驱动本机 Chrome，只填写不发布，采数据出复盘。dsh 插件。自媒体自动化神器：梁工发布中控（dsh-liang-pub |
| `dsh-atelier` | 1 | 2026-11-10 | 母题工作台 — DeepSeek Harness 0.2.x 创作插件：Agent 原生链路 + TikHub 信息来源与数据反馈双通道 + apiz 生图 |
| `dsh-cn30` | 1 | 2026-11-16 | 社媒雷达 CN30 · dsh 插件：小红书/抖音/公众号近30天话题研究，跨平台舆情对比 + agent 研究报告内嵌 HTML + 侧栏看板 |
| `dsh-ks-ai-feed` | 1 | 2026-11-16 | dsh 插件：AI 快手日报 — 多关键词批量扫描 + 六步智能聚类 + AI 情报洞察 + 深色快手橙 HTML 日报 |
| `dsh-news-brief` | 1 | 2026-11-16 | 全球 AI 新闻简报 · dsh 插件：一个关键词并行搜索 11 大平台，跨平台聚合标准化，agent 按四大板块生成情报报告 + 交互式 HTML + 侧栏看板 |
| `dsh-overseas-trending` | 1 | 2026-11-16 | 海外跨平台热文搜索 dsh 插件：X/TikTok/YouTube 三平台关键词搜索+语言优先分层+深色主题交互式HTML报告。TikTok 接口变更已适配。 |
| `dsh-voxel-forge` | 1 | 2026-11-16 | dsh 插件：体素切片工坊 — 面板上传 GLB 真切片成逐层可拼的乐高体素（洪泛保空腔+面积加权取色），程序化生成，装配可拼搭检查与 LDraw 导出 |
| `dsh-xhs-darkhorse` | 1 | 2026-11-16 | 小红书黑马爆文榜 dsh 插件：darkhorse_rank 工具 + 爆款规律分析 + 小红书风格 HTML 导出 + 侧栏看板。RedFox API 驱动的单日黑马榜（25 分类/近30 |
| `dsh-xhs-validator` | 1 | 2026-11-16 | dsh-xhs-validator · 小红书商业验证 DeepSeek Harness（dsh）插件：小红书商业创意验证——5 阶段流程（关键词生成 → 数据抓取 → 痛点分析 → 竞争分 |
| `dsh-brick-mosaic` | 1 | 2026-11-16 | DeepSeek Harness 插件：乐高 Art 马赛克像素画生成器（面板内本地计算不上传、AI 风格优化、PDF 说明书、跨作品颗粒采购清单） |
| `dsh-gzh-ai-feed` | 1 | 2026-11-16 | AI公众号信息源 dsh 插件：扫描AI公众号按互动总量发现爆款文章+智能聚类+深色主题HTML日报。自定义关键词分页扫描。 |
| `dsh-stock-research` | 1 | 2026-11-16 | dsh-stock-research · 股票投资尽调 DeepSeek Harness（dsh）插件：8 阶段投资尽调研究框架——公司事实底座、行业周期分析、业务拆解、财务质量、股权治理、 |
| `dsh-ecom-visual-copy` | 1 | 2026-11-18 | DeepSeek Harness plugin: e-commerce visual planning desk (evidence ledger, Style Lock, storyboa |
| `dsh-comic-story-video` | 1 | 2026-11-20 | 漫画故事片场 · dsh-comic-story-video 把任意选题做成 110–135 秒竖屏「图片在讲故事」的漫画短视频：生成式线稿.comic-story-video dsh pl |
| `dsh-image-prompt-studio` | 1 | 2026-11-20 | dsh-image-prompt-studio · 提示词工作台 复刻图片风格，模仿风格生图！用户只要两步：**① 导入一张风格图 → ② 描述想画的画面 → 出图**。 提示词工作台：结构 |
| `dsh-redfox-api` | 1 | 2026-11-20 | RedFoxHub API research workbench dsh plugin: 201 endpoints search (free) + GET/POST calls with  |
| `dsh-bili-ai-feed` | 0 | 2026-11-16 | B站AI信息源 dsh 插件：扫描B站AI爆款视频+智能聚类+深色主题HTML日报+AI情报调查报告。15:00数据更新纪律+自定义关键词批量查询。 |
| `dsh-bookwriter` | 0 | 2026-11-16 | dsh-bookwriter · 双风格长文写作 刘润风格（商业洞察/方法论/案例拆解）+ 罗振宇风格（认知/启发/演讲）两个长文写作技能，外加一个「书稿工作台」： 先立章节骨架，再逐章写正 |
| `dsh-data-analysis` | 0 | 2026-11-16 | DeepSeek Harness 插件 |
| `dsh-seedance-prompt` | 0 | 2026-11-16 | Seedance 2.0 prompt expert dsh plugin: 5 methodology tracks, zero API key |
| `dsh-seekmoney` | 0 | 2026-11-16 | dsh-seekmoney · 用户痛点发现器 DeepSeek Harness（dsh）插件：从社交媒体找商机，发现用户核心痛点——5 阶段流程（多平台采集 → 语义聚类 → 深度分析 → |
| `dsh-storyboard-director` | 0 | 2026-11-16 | Seedance 2.0 genre-neutral short-drama studio dsh plugin: skill snapshot + drama_check format v |
| `dsh-xhs-weeklytop` | 0 | 2026-11-16 | 小红书七日爆款雷达 · dsh 插件：近7天热门笔记 TOP50，24 分类关键词匹配、19:00 日期规则、互动/新增双行榜单、小红书风 HTML 报告（导出 PDF/图片）+ 侧栏看板 |
| `dsh-a-stock-analysis` | 0 | 2026-11-16 | dsh-a-stock-analysis · A股投资研究 DeepSeek Harness（dsh）插件：A股投资研究方法论——四大视角（市场分析/财务分析/市场情绪/投资策略）+ AKS |
| `dsh-douyin-ai-feed` | 0 | 2026-11-16 | AI 抖音日报 · dsh 插件：每日扫描抖音热门作品，type/topic 两轮自动聚类、互动量排序、深色青风 HTML 日报（封面图/作品直链）+ 侧栏看板 |
| `dsh-intel-investigator` | 0 | 2026-11-16 | A股情报调查员 dsh 插件：五种调查模式三轮搜索方法论 + 可信度标注 + 报告存证（本地+RedFox 平台）+ 档案看板。 |
| `dsh-tikhub-api` | 0 | 2026-11-16 | TikHub API helper dsh plugin |
| `dsh-tiktok-topic` | 0 | 2026-11-16 | TikTok 话题雷达 · dsh 插件：按 TikTok 话题 ID 查询话题作品列表（播放/点赞/评论/分享+完整链接），排序切换与游标翻页 + 侧栏看板。无 SNI TLS 传输。 |
| `dsh-ecom-video-seedance` | 0 | 2026-11-18 | dsh-ecom-video-seedance · 带货视频拆解 DeepSeek Harness（dsh）插件：**带货视频反向拆解与 Seedance 复刻提示词生成**——把带货爆款视 |

## 谁适合用

- 已经在用 DeepSeek Harness 的人。
- 想把现有 Skill 装进侧栏工作台的开发者。
- 想按主题挑插件试用、而不是逐个仓库翻的人。

## 一点说明 / 小提示

这是**一篇索引文章**，不是 49 篇独立长文：每个插件的详细玩法请看各自仓库。插件能否运行取决于 dsh 版本和外部服务配置；star 数与推送日期为本次检查（2026-12-20）抓取的快照。
