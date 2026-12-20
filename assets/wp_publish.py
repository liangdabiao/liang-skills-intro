#!/usr/bin/env python3
"""把 skill-intros 的 138 篇文章 + 216 张插图发布到 WordPress。

流程：
  1. ensure_categories —— 按 index.html 的 7 个分类创建 WP 分类（已存在则复用）
  2. upload_media      —— 把 assets/<slug>/0N.png 传进媒体库，记录 id/source_url 映射
  3. publish_posts     —— 逐篇建文章，把正文里的 assets/... 换成 WP 图床地址

支持断点续传：本地 state.json 记录已完成的分类/媒体/文章，中断后重跑自动跳过。

用法：
    export WP_APP_PASS='xxxx xxxx xxxx'
    python wp_publish.py --stage all --limit 3 --status draft
    python wp_publish.py --stage all                  # 全量
    python wp_publish.py --report                     # 只看统计，不发
"""
import argparse, glob, json, os, re, subprocess, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STATE = os.path.join(ROOT, "assets", "_wp_state.json")
API = "https://liangdabiao.com/wp-json/wp/v2"
UA = "skill-intros-publisher/1.0"


# ---------- 低层 HTTP（走 curl，Windows 下更稳） ----------
def curl(method, url, user, pw, data_file=None, content_type=None, filename=None, timeout=180):
    cmd = ["curl", "-sk", "-m", str(timeout), "-X", method, url,
           "-u", f"{user}:{pw}", "-A", UA, "-w", "\n__HTTP__%{http_code}"]
    if data_file:
        cmd += ["-H", f"Content-Type: {content_type}"]
        if filename:
            # WP 媒体上传强制要求 Content-Disposition（缺了报 rest_upload_no_content_disposition）
            cmd += ["-H", f'Content-Disposition: attachment; filename="{filename}"']
        cmd += ["--data-binary", "@" + data_file]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = r.stdout
    if "__HTTP__" not in out:
        raise RuntimeError(f"no status: {out[:200]} {r.stderr[:200]}")
    body, code = out.rsplit("__HTTP__", 1)
    return int(code.strip()), body.strip()


def post_json(path, payload, user, pw, timeout=120):
    f = os.path.join(ROOT, "assets", "_wp_tmp.json")
    os.makedirs(os.path.dirname(f), exist_ok=True)
    with open(f, "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False)
    try:
        return curl("POST", API + path, user, pw, f, "application/json", timeout)
    finally:
        if os.path.exists(f):
            os.remove(f)


# ---------- 状态 ----------
def load_state():
    if os.path.exists(STATE):
        return json.load(open(STATE, encoding="utf-8"))
    return {"categories": {}, "media": {}, "posts": {}, "uploaded_files": {}}


def save_state(st):
    with open(STATE, "w", encoding="utf-8") as f:
        json.dump(st, f, ensure_ascii=False, indent=1)


# ---------- 站点解析 ----------
def parse_site():
    """返回 [(category, slug, title, content_html, cover_src), ...]"""
    html = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    secs = re.findall(r'<h2>(.*?)</h2>(.*?)(?=<h2>|\Z)', html, re.S)
    items = []
    for cat, body in secs:
        cat = cat.strip()
        for m in re.finditer(
            r'<a class="card" href="([^"]+)\.html">\s*'
            r'<img class="thumb"[^>]*src="(assets/[^"]+)"[^>]*alt="([^"]*)"',
            body):
            slug, cover, alt = m.group(1), m.group(2), m.group(3)
            items.append({"category": cat, "slug": slug, "title": alt,
                          "cover": cover})
    return items


def post_content(slug):
    """从 <slug>.html 抽出正文 HTML。"""
    p = os.path.join(ROOT, f"{slug}.html")
    if not os.path.exists(p):
        return ""
    html = open(p, encoding="utf-8").read()
    m = re.search(r'<div class="content">(.*?)\n  </div>', html, re.S)
    return m.group(1).strip() if m else ""


def md_intro(slug):
    """取 md 第一段，作为文章摘要/excerpt。"""
    p = os.path.join(ROOT, f"{slug}.md")
    if not os.path.exists(p):
        return ""
    for line in open(p, encoding="utf-8"):
        s = line.strip()
        if s and not s.startswith(("#", "!", ">", "代码仓库", "仓库", "http")):
            return s
    return ""


# ---------- Stage 1: 分类 ----------
def stage_categories(items, user, pw, st, dry=False):
    names = list(dict.fromkeys(i["category"] for i in items))
    code, body = curl("GET", f"{API}/categories?per_page=100", user, pw)
    existing = {}
    if code == 200:
        for c in json.loads(body):
            existing[c["name"]] = c["id"]

    for name in names:
        if name in existing:
            st["categories"][name] = existing[name]
            continue
        if dry:
            print(f"  [dry] would create category: {name}")
            continue
        code, body = post_json("/categories", {"name": name, "slug": re.sub(r"\W+", "-", name)}, user, pw)
        if code in (200, 201):
            cid = json.loads(body)["id"]
            st["categories"][name] = cid
            print(f"  [OK] category created: {name} -> id={cid}")
        else:
            print(f"  [FAIL] category {name}: {code} {body[:200]}")
    save_state(st)


# ---------- Stage 2: 媒体 ----------
def stage_media(items, user, pw, st, dry=False):
    slugs = {i["slug"] for i in items}
    files = []
    for s in sorted(slugs):
        for f in sorted(glob.glob(os.path.join(ROOT, "assets", s, "0*.png"))):
            files.append(f)
    print(f"  待上传图片: {len(files)} 张")

    ok = fail = skip = 0
    for idx, path in enumerate(files, 1):
        rel = os.path.relpath(path, ROOT).replace("\\", "/")
        if rel in st["media"]:
            skip += 1
            continue
        if dry:
            print(f"  [dry] {rel}")
            continue
        slug = os.path.basename(os.path.dirname(path))
        # 文件名必须唯一：216 张图里有大量 01.png / 02.png 同名，
        # 直接用原名 WP 会自动追加 -1/-2 后缀，图床地址对不上本地映射。
        stem = os.path.splitext(os.path.basename(path))[0]
        fname = f"{slug}-{stem}.png"
        code, body = curl("POST", f"{API}/media", user, pw, path, "image/png", fname, timeout=180)
        if code in (200, 201):
            j = json.loads(body)
            st["media"][rel] = {"id": j["id"], "url": j["source_url"]}
            ok += 1
            if idx % 20 == 0:
                save_state(st)
                print(f"    ... {idx}/{len(files)} (ok={ok} fail={fail})")
        else:
            fail += 1
            print(f"  [FAIL] {rel}: {code} {body[:160]}")
    save_state(st)
    print(f"  上传完成: 成功 {ok} / 跳过 {skip} / 失败 {fail} / 共 {len(files)}")


# ---------- Stage 3: 文章 ----------
def stage_posts(items, user, pw, st, status, limit, dry=False):
    todo = [i for i in items if i["slug"] not in st["posts"]]
    if limit:
        todo = todo[:limit]
    print(f"  待发布文章: {len(todo)} 篇（已发过 {len(items) - len(todo)}）")

    ok = fail = 0
    for idx, it in enumerate(todo, 1):
        slug = it["slug"]
        body = post_content(slug)
        # 本地 assets 路径 -> WP 图床地址
        for rel, meta in st["media"].items():
            body = body.replace(rel, meta["url"])
        # 残留的本地路径兜底去掉（避免裂图）
        body = re.sub(r'src="assets/[^"]+"', "", body)

        payload = {
            "title": it["title"],
            "content": body,
            "status": status,
            "categories": [st["categories"][it["category"]]] if it["category"] in st["categories"] else [],
            "slug": slug,
            "excerpt": md_intro(slug)[:300],
        }
        cover = st["media"].get(it["cover"].replace("\\", "/"))
        if cover:
            payload["featured_media"] = cover["id"]

        if dry:
            print(f"  [dry] {slug} | {it['category']} | {it['title'][:28]}")
            continue
        code, resp = post_json("/posts", payload, user, pw)
        if code in (200, 201):
            j = json.loads(resp)
            st["posts"][slug] = j["id"]
            ok += 1
            print(f"  [OK] {slug} -> id={j['id']} {j.get('link','')}")
        else:
            fail += 1
            print(f"  [FAIL] {slug}: {code} {resp[:200]}")
        if idx % 10 == 0:
            save_state(st)
            print(f"    ... {idx}/{len(todo)} (ok={ok} fail={fail})")
    save_state(st)
    print(f"  发布完成: 成功 {ok} / 失败 {fail}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--user", default="497070928@qq.com")
    ap.add_argument("--pass", dest="pw", default=os.environ.get("WP_APP_PASS", ""))
    ap.add_argument("--stage", default="all", choices=["categories", "media", "posts", "all"])
    ap.add_argument("--status", default="draft", choices=["draft", "publish"])
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--reset", action="store_true")
    a = ap.parse_args()

    items = parse_site()
    print(f"[site] 解析到 {len(items)} 篇文章 / {len(set(i['category'] for i in items))} 个分类")

    if a.report:
        from collections import Counter
        for c, n in Counter(i["category"] for i in items).most_common():
            print(f"   {c}: {n}")
        print(f"   合计 {len(items)}")
        return

    if not a.pw:
        print("✗ 缺少应用密码。请先设置环境变量 WP_APP_PASS，或用 --pass 传入。\n"
              "  获取路径：wp-admin → 个人资料 → 应用程序密码 → 添加新的")
        sys.exit(2)

    st = {"categories": {}, "media": {}, "posts": {}} if a.reset else load_state()
    print(f"[state] 已有 分类{len(st['categories'])} 媒体{len(st['media'])} 文章{len(st['posts'])}")

    code, body = curl("GET", f"{API}/users/me", a.user, a.pw)
    if code != 200:
        print(f"✗ 认证失败 HTTP {code}: {body[:300]}")
        sys.exit(3)
    me = json.loads(body)
    print(f"[auth] OK — 登录为 {me.get('name')} ({me.get('slug')})")

    dry = bool(os.environ.get("WP_DRY_RUN"))
    t0 = time.time()
    if a.stage in ("categories", "all"):
        print("\n[1/3] 分类 ...")
        stage_categories(items, a.user, a.pw, st, dry)
    if a.stage in ("media", "all"):
        print("\n[2/3] 媒体 ...")
        stage_media(items, a.user, a.pw, st, dry)
    if a.stage in ("posts", "all"):
        print("\n[3/3] 文章 ...")
        stage_posts(items, a.user, a.pw, st, a.status, a.limit, dry)
    print(f"\n[done] {time.time()-t0:.1f}s")


if __name__ == "__main__":
    main()