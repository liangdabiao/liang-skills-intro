#!/usr/bin/env python3
"""在 liangdabiao.com 首页「我的 AI 工具集」上方，插入 7 大分类 + 全部项目的导航区块。

用法：
    python wp_home_nav.py --preview          # 只生成 HTML 到本地，不动线上
    python wp_home_nav.py --apply            # 插入并更新首页（page id=2）
"""
import argparse, json, os, re, sys
from collections import OrderedDict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wp_publish as w

PAGE_ID = 2          # 首页「WooCommerce学堂」
ANCHOR = 'class="saas-tools-grid"'   # 「我的 AI 工具集」区块，用它做插入锚点

BLUE = "#16325c"
GREY = "#5b6b84"
BORDER = "#e2e8f0"
BG = "#f6f8fa"


def build_nav(items, state):
    """items: [{category, slug, title}]; state: _wp_state.json"""
    cats = OrderedDict()
    for it in items:
        cats.setdefault(it["category"], []).append(it)

    post_id = state.get("posts", {})
    total = len(items)

    L = []
    a = L.append
    a('<!-- wp:html -->')
    a('<div class="ai-skill-nav" style="margin:28px 0;padding:24px 20px;background:#f6f8fa;border:1px solid #e2e8f0;border-radius:12px">')
    a(f'  <h2 style="font-size:22px;font-weight:700;color:{BLUE};margin:0 0 4px">AI 技能导航</h2>')
    a(f'  <p style="font-size:14px;color:{GREY};margin:0 0 18px">{len(cats)} 大分类 · {total} 个项目 · 全部免费开源</p>')

    # 分类卡片：每张卡链到该分类的归档页
    a(f'  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:12px;margin:0 0 22px">')
    for name, lst in cats.items():
        cid = state.get("categories", {}).get(name)
        href = f"https://liangdabiao.com/?cat={cid}" if cid else "#"
        a(f'    <a href="{href}" style="display:block;padding:14px 16px;background:#fff;border:1px solid {BORDER};'
          f'border-radius:10px;text-decoration:none;color:#1a2333">')
        a(f'      <div style="font-size:15px;font-weight:700;color:{BLUE}">{name}</div>')
        a(f'      <div style="font-size:12px;color:{GREY};margin-top:2px">{len(lst)} 个项目</div>')
        a('    </a>')
    a('  </div>')

    # 分类明细：每类下列出项目链接
    a('  <div style="border-top:1px solid #e2e8f0;padding-top:16px">')
    for name, lst in cats.items():
        a(f'    <div style="margin:0 0 16px">')
        a(f'      <div style="font-size:14px;font-weight:700;color:{BLUE};margin:0 0 8px">{name}'
          f'<span style="font-weight:400;color:{GREY};font-size:12px">（{len(lst)}）</span></div>')
        a(f'      <div style="display:flex;flex-wrap:wrap;gap:6px">')
        for it in lst:
            pid = post_id.get(it["slug"])
            href = f"https://liangdabiao.com/?p={pid}" if pid else "#"
            style = ("font-size:12.5px;color:#1a2333;background:#fff;border:1px solid #e2e8f0;"
                     "border-radius:14px;padding:4px 11px;text-decoration:none")
            a(f'        <a href="{href}" style="{style}" title="{it["title"]}">{it["title"]}</a>')
        a('      </div>')
        a('    </div>')
    a('  </div>')
    a('</div>')
    a('<!-- /wp:html -->')
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview", action="store_true")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--user", default="497070928@qq.com")
    ap.add_argument("--pw", default=os.environ.get("WP_APP_PASS", ""))
    a = ap.parse_args()

    items = w.parse_site()
    state = w.load_state()
    nav = build_nav(items, state)

    nopost = [it["slug"] for it in items if it["slug"] not in state.get("posts", {})]
    print(f"[nav] {len(items)} 篇文章 / {len(set(i['category'] for i in items))} 个分类")
    print(f"[nav] 尚未发布（链接会指向 #）: {len(nopost)} 篇")

    out = os.path.join(w.ROOT, "assets", "_home_nav.html")
    open(out, "w", encoding="utf-8").write(nav)
    print(f"[nav] 已生成 -> {out}  ({len(nav)} 字符)")

    if a.preview or not a.apply:
        print("[nav] preview 模式，未改动线上")
        return

    if not a.pw:
        print("✗ 缺少 WP_APP_PASS")
        sys.exit(2)

    code, body = w.curl("GET", f"{w.API}/pages/{PAGE_ID}?context=edit", a.user, a.pw, timeout=60)
    if code != 200:
        print(f"✗ 取页面失败 HTTP {code}: {body[:200]}")
        sys.exit(3)
    page = json.loads(body)
    raw = page["content"]["raw"]

    if "ai-skill-nav" in raw:
        print("! 首页已存在 ai-skill-nav 区块，先移除旧的再插入")
        raw = re.sub(r'<!-- wp:html -->\s*<div class="ai-skill-nav".*?<!-- /wp:html -->\s*',
                     "", raw, flags=re.S)

    i = raw.find(ANCHOR)
    if i < 0:
        print("✗ 找不到锚点（我的 AI 工具集区块），中止")
        sys.exit(4)
    # 回退到该区块所属的 <!-- wp:html --> 之前
    start = raw.rfind("<!-- wp:html -->", 0, i)
    if start < 0:
        start = i
    new_raw = raw[:start].rstrip() + "\n\n" + nav + "\n\n" + raw[start:]

    code, resp = w.post_json(f"/pages/{PAGE_ID}", {"content": new_raw}, a.user, a.pw)
    if code in (200, 201):
        print(f"[nav] 首页已更新 HTTP {code}")
    else:
        print(f"✗ 更新失败 HTTP {code}: {resp[:300]}")
        sys.exit(5)


if __name__ == "__main__":
    main()