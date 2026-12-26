# AGENT.md — skill-intros 项目维护说明

## 项目定位

- **站点**：https://skills.liangdabiao.com/ —— 逐个 skill 的白话介绍页。
- **本地根目录**：`F:/all-skill-t0/skill-intros`（注意是 F 盘，不是 E 盘）。
- **GitHub**：`https://github.com/liangdabiao/liang-skills-intro.git`（`main`）。
- **内容规模**：177 篇 md + 177 篇 html，8 大分类，每篇至少一张 `assets/<slug>/01.png` 封面。

## 关键文件

| 文件 | 作用 |
|---|---|
| `*.md` | 文章源文件，唯一真源；改内容只改 md，再跑构建。 |
| `build_site.py` | 从 md 生成 html、README.md、index.html；顶部 `NEW_SKILLS` 字典登记新文章 slug→分类。 |
| `index.html` | 首页，由构建脚本生成；分类卡片数必须等于 md 数。 |
| `README.md` | 由构建脚本生成，含项目路径与统计；不要手改。 |
| `assets/<slug>/01.png` | 封面。原有 138 篇是小黑手绘风，2026-12 新增用统一版式封面。 |
| `MISSING-DOCS.md` | 待补文档清单；历史内容里路径可能是旧的 E 盘，以本文件为准。 |

## 新增文章标准流程

1. 数据源：`https://github.com/liangdabiao` 自有仓库（非 fork），用 `SKILL.md` 判断是不是 skill。
2. 收录阈值：新独立 skill 需 **star ≥ 3**；`dsh-*` 插件只写 1 篇总览 + 索引表，不逐篇长文。
3. 文章结构：标题 → 代码仓库 → 一句话简介 → 封面 → `## 它到底能做什么` → `## 怎么用` → `## 谁适合用` → `## 一点说明 / 小提示`。
4. 生成脚本：`F:/all-skill-t0/_audit/gen_articles.py`（数据+封面+注册一次完成）；审计原始数据在同目录 `_gh_owned.json`、`_trees.json`、`_docs_scan.json`。
5. 注册：在 `build_site.py` 的 `NEW_SKILLS` 加 `"slug": "分类名",`。
6. 构建：`python build_site.py`。
7. 校验：md 数 == html 数 == 首页卡片数；每篇有 `assets/<slug>/01.png`；0 个本地死链。

## 已修复的失真点（2026-12-20）

- `tikhub-api-helper.md` 仓库链接改指独立仓库 `tikhub_api_skill`。
- `perler-beads-ai.md` star 326 → 361。
- README 生成模板路径 `E:\all-skill-t0` → `F:\all-skill-t0`。
- 7 篇无仓库链接文章补了「当前账号下无对应公开仓库」说明。

## 提交与推送

```bash
cd F:/all-skill-t0/skill-intros
git add -A
git commit -m "docs: 更新说明"
git push origin main
```

推送后站点由 Cloudflare Pages / 托管服务自动部署。

## 注意事项

- 不要删除 `_audit/`、`_work/` 等审计与工作目录；它们是复查依据。
- `assets/wp_*.py`、`assets/_wp_state.json` 等是 WordPress 发布用工作文件，保留本地、不进 git（已忽略）。
- 每次批量更新后重新跑一次校验，避免 md/html/卡片数量漂移。

## 飞书文档发布（B 方案：文档集合）

- 位置：飞书云盘文件夹 `AI Skill 开源工具集 · 白话介绍（181 篇）`（token `GGoGfDMG2lza98dTKxbc4M6nnpP`），内含 181 篇独立文档 + 1 篇总目录。
- 总目录：https://gzn3awouny.feishu.cn/docx/FQindUzdIobd92xeTFpcyGgonHg （`anyone_readable` + `external_access`）。
- 发布脚本：`F:/all-skill-t0/_audit/feishu_publish/publish.py`（增量，状态在 `state.json`）；总目录脚本：`build_index.py`。
- 增量发布：改完 md 后重跑 `publish.py`，刷新总目录需删除 `index_state.json` 或直接重跑 `build_index.py`（会覆盖更新）。
- 发布前需 `lark-cli auth status` 为已登录状态；图片引用已改写为 `https://skills.liangdabiao.com/assets/...`。
