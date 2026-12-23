#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
书库全文检索 —— 健康心理学专家团的知识取证工具。

对本地书库（PDF/EPUB）做全文检索，返回「命中片段 + 书名 + 页码/章节」，
使专家的每一条结论都能落到具体出处，而不是凭记忆编造。

子命令：
  find    关键词检索书名/作者/标签（元数据级，秒级）
  grep    全文检索 PDF/EPUB 正文（页级，带上下文片段）
  read    读取某本书指定页码/章节的原文（用于深入取证）
  list    按学科域列出书目

用法示例：
  python3 book_search.py find 情绪调节 --domain emotion --limit 20
  python3 book_search.py grep "FITT" --domain exercise --limit 30
  python3 book_search.py read --book "ACSM Guidelines" --pages 31-45
  python3 book_search.py list --domain nutrition --limit 15
"""

import os
import re
import sys
import json
import argparse
import zipfile
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_INDEX = os.path.join(HERE, "..", "references", "library_index.json")


# ----------------------------------------------------------------- 工具函数
def load_index(index_path):
    if not os.path.exists(index_path):
        print(f"ERROR: 索引不存在 {index_path}\n请先运行: python3 build_index.py",
              file=sys.stderr)
        sys.exit(2)
    with open(index_path, encoding="utf-8") as f:
        return json.load(f)


NO_LIBRARY_HINT = """
────────────────────────────────────────────────────────────
当前机器未检测到本地书库，全文检索不可用。

本专家自带**自包含的知识参考**（无需书库即可工作）：
  skills/health-library/references/
    exercise-prescription.md    ACSM 运动处方：筛查/FITT-VP/强度/测试/人群调整
    emotion-science.md          情绪理论模型/Gross调节模型/PNI/正念/评估工具
    health-behavior-change.md   行为改变理论/MI/教练实务/习惯/睡眠节律
    nutrition-metabolism.md      能量宏量营养素/糖尿病营养/全周期/进食障碍
    psychometrics-assessment.md 信效度/MMPI/MBTI/投射/临床量表/施测规范
    urban-public-health.md      建成环境/城市热环境/绿地效应/健康城市
    library-catalog.md          书库总览与核心权威教材定位

若要启用**页码级原文取证**，需在本机放置书库并重建索引：
  1. 把书库放到任意目录，例如 D:\\我的心理学书库
  2. 运行：python3 build_index.py --root "D:\\我的心理学书库"
  3. 或设置环境变量：HEALTH_BOOK_LIBRARY=D:\\我的心理学书库
────────────────────────────────────────────────────────────
"""


def has_local_library(idx):
    """判断本机是否存在可检索的书库文件。"""
    for b in idx.get("books", [])[:200]:
        p = b.get("path")
        if p and os.path.exists(p):
            return True
    return False


def require_library(idx):
    """无书库时给出可执行的降级指引而非直接崩溃。"""
    if has_local_library(idx):
        return True
    print(NO_LIBRARY_HINT)
    return False


def resolve_paths(index):
    """路径漂移自愈：索引里存的是绝对路径，书库移动或重命名后自动重定位。

    百度同步目录会改名/移动，因此每次都用相对路径 re-resolve 一次。
    portable 索引（不含绝对路径）走 auto-discovery 重新绑定。
    """
    books = index.get("books", [])
    if not books:
        return index, 0

    # portable 索引：没有绝对路径，按 root 重新拼接
    if index.get("portable") or not index.get("root"):
        root = discover_root()
        if not root:
            return index, 0
        index["root"] = root
        for b in books:
            b["path"] = os.path.join(root, b["rel"].replace("/", os.sep))
        print(f"[提示] 已绑定本地书库: {root}", file=sys.stderr)
        return index, len(books)

    root = index.get("root", "")
    if root and os.path.isdir(root):
        missing = [b for b in books
                   if b.get("path") and not os.path.exists(b["path"])]
        if not missing:
            return index, 0
        # 尝试按相对路径在 root 下重新定位
        fixed = 0
        for b in missing:
            cand = os.path.join(root, b["rel"].replace("/", os.sep))
            if os.path.exists(cand):
                b["path"] = cand
                fixed += 1
        if fixed:
            print(f"[提示] 已重新定位 {fixed} 本书的位置（书库可能移动过）",
                  file=sys.stderr)
        return index, fixed
    # root 失效：尝试自动发现
    new_root = discover_root()
    if new_root and new_root != root:
        print(f"[提示] 书库已迁移至 {new_root}，按相对路径重定位", file=sys.stderr)
        fixed = 0
        for b in books:
            cand = os.path.join(new_root, b["rel"].replace("/", os.sep))
            if os.path.exists(cand):
                b["path"] = cand
                fixed += 1
        index["root"] = new_root
        print(f"[提示] 成功重定位 {fixed} 本", file=sys.stderr)
        return index, fixed
    return index, 0


def discover_root():
    env = os.environ.get("HEALTH_BOOK_LIBRARY")
    cands = [env] if env else []
    cands += [r"D:\百度同步20261018\20260831书籍", r"D:\20260831书籍",
              os.path.expanduser("~/20260831书籍")]
    for c in cands:
        if c and os.path.isdir(c):
            return c
    return None


def norm(s):
    return unicodedata.normalize("NFKC", s).lower()


def clean_snippet(text, width=260):
    text = re.sub(r"\s+", " ", text).strip()
    return text[:width] + ("…" if len(text) > width else "")


# ----------------------------------------------------------------- find（元数据）
def query_tokens(query):
    """把查询拆成可匹配的 token。

    中文复合词（如「情绪调节」「生活方式」）需拆成「情绪」「调节」分别匹配，
    否则整串匹配几乎必然落空。英文按空格拆；中英混排按语义单元拆分。
    """
    q = norm(query)
    tokens = [t for t in re.split(r"[\s,，、/|]+", q) if t]
    # 中文连续片段再按已知词表二次切分
    zh_words = ["情绪", "调节", "行为", "改变", "健康", "运动", "处方", "营养",
                "代谢", "人格", "评估", "心理", "测量", "压力", "睡眠", "生物节律",
                "习惯", "依从", "正念", "创伤", "癌", "糖尿病", "城市", "公共",
                "慢性病", "老年", "儿童", "孕产", "临床", "干预", "教练"]
    expanded = []
    for t in tokens:
        expanded.append(t)
        if re.search(r"[\u4e00-\u9fff]", t):
            for w in zh_words:
                if w in t and w != t:
                    expanded.append(w)
    return list(dict.fromkeys(expanded))


def cmd_find(idx, args):
    tokens = query_tokens(args.query)
    rows = []
    for b in idx["books"]:
        if args.domain and b["domain"] != args.domain:
            continue
        hay = norm(" ".join([b.get("title", ""), b.get("author", ""),
                             " ".join(b.get("tags", [])), b["rel"]]))
        score = sum(1 for t in tokens if t in hay)
        if score:
            rows.append((score, b))
    rows.sort(key=lambda x: (-x[0], x[1].get("title", "")))
    print(f"匹配 {len(rows)} 本（域={args.domain or '全部'}）\n")
    for score, b in rows[:args.limit]:
        dom = idx["domains"].get(b["domain"], b["domain"])
        pages = b.get("pages") or "?"
        print(f"[{dom}] {b['title'][:70]}")
        if b.get("author"):
            print(f"    作者: {b['author'][:60]}  页数/章数: {pages}")
        else:
            print(f"    页数/章数: {pages}")
        print(f"    路径: {b['rel']}")
    return 0


# ----------------------------------------------------------------- list（按域）
def cmd_list(idx, args):
    doms = [args.domain] if args.domain else list(idx["domains"].keys())
    for d in doms:
        books = [b for b in idx["books"] if b["domain"] == d]
        print(f"\n===== {idx['domains'].get(d, d)} （{len(books)} 本） =====")
        for b in books[:args.limit]:
            print(f"  - {b['title'][:78]}  [p{b.get('pages') or '?'}]")
        if len(books) > args.limit:
            print(f"  ... 其余 {len(books) - args.limit} 本，用 find 精确查找")


# ----------------------------------------------------------------- 文本抽取
def pdf_pages_text(path):
    try:
        import pymupdf
    except ImportError:
        print("ERROR: 需要 pymupdf 库才能读取 PDF", file=sys.stderr)
        sys.exit(2)
    with pymupdf.open(path) as doc:
        return [doc[i].get_text() for i in range(len(doc))]


def epub_docs_text(path):
    try:
        with zipfile.ZipFile(path) as z:
            names = [n for n in z.namelist()
                     if n.lower().endswith((".html", ".xhtml", ".htm"))]
            names.sort()
            out = []
            for n in names:
                try:
                    raw = z.read(n).decode("utf-8", "ignore")
                except Exception:
                    continue
                txt = re.sub(r"<[^>]+>", " ", raw)
                txt = re.sub(r"&[a-z]+;|&#\d+;", " ", txt)
                out.append((n, re.sub(r"\s+", " ", txt)))
            return out
    except Exception:
        return []


def page_hits(texts, pattern, window):
    """在页文本中查找命中，返回 (页码, 片段) 列表。"""
    hits = []
    for i, t in enumerate(texts):
        if not t:
            continue
        for m in pattern.finditer(t):
            s = max(0, m.start() - window)
            e = min(len(t), m.end() + window)
            hits.append((i + 1, clean_snippet(t[s:e])))
            break  # 每页取首个命中，避免刷屏
    return hits


# ----------------------------------------------------------------- grep（全文）
def cmd_grep(idx, args):
    if not require_library(idx):
        return 0

    pattern = re.compile(re.escape(args.query), re.I)
    if args.regex:
        try:
            pattern = re.compile(args.query, re.I)
        except re.error as e:
            print(f"ERROR: 正则无效 {e}", file=sys.stderr)
            return 2

    # 1) 先做候选筛选：域过滤 + 标题/标签粗筛（不限定，减少漏召）
    cands = [b for b in idx["books"]
             if (not args.domain or b["domain"] == args.domain)]
    if args.book:
        key = norm(args.book)
        cands = [b for b in cands if key in norm(b.get("title", "")) or key in norm(b["rel"])]
        if not cands:
            print(f"ERROR: 未找到匹配图书「{args.book}」", file=sys.stderr)
            return 2
    elif not args.domain:
        cands = cands[: args.max_files]

    print(f"检索「{args.query}」于 {len(cands)} 本书...\n")
    results = []
    for b in cands:
        p = b.get("path")
        if not p or not os.path.exists(p):
            continue
        try:
            if b["ext"] == ".pdf":
                texts = pdf_pages_text(p)
                hits = page_hits(texts, pattern, args.window)
                for pageno, snip in hits:
                    results.append({
                        "book": b["title"], "author": b.get("author", ""),
                        "loc": f"p.{pageno}", "snippet": snip,
                        "domain": idx["domains"].get(b["domain"], b["domain"]),
                        "path": b["rel"],
                    })
            else:
                docs = epub_docs_text(p)
                for name, txt in docs:
                    m = pattern.search(txt)
                    if m:
                        s = max(0, m.start() - args.window)
                        e = min(len(txt), m.end() + args.window)
                        results.append({
                            "book": b["title"], "author": b.get("author", ""),
                            "loc": name, "snippet": clean_snippet(txt[s:e]),
                            "domain": idx["domains"].get(b["domain"], b["domain"]),
                            "path": b["rel"],
                        })
        except Exception as e:
            print(f"[跳过] {b['title'][:40]}: {e}", file=sys.stderr)

    # 去重：同一本书常在多个目录存有副本，按 (书名, 位置, 片段) 折叠
    seen = set()
    deduped = []
    for r in results:
        key = (norm(r["book"]), r["loc"], r["snippet"][:120])
        if key in seen:
            continue
        seen.add(key)
        deduped.append(r)
    # 保留出现次数最多的那份路径作为主出处
    path_count = {}
    for r in deduped:
        path_count.setdefault(norm(r["book"]), []).append(r)
    results = deduped
    print(f"共命中 {len(results)} 处，展示前 {min(args.limit, len(results))} 处\n")
    for r in results[:args.limit]:
        print(f"■ {r['book'][:64]}  [{r['loc']}]  ({r['domain']})")
        if r["author"]:
            print(f"  {r['author'][:60]}")
        print(f"  … {r['snippet']}")
        print(f"  ↳ {r['path']}\n")
    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(results, f, ensure_ascii=False, indent=1)
        print(f"完整结果已写入 {args.json}")
    return 0


# ----------------------------------------------------------------- read（读原文）
def cmd_read(idx, args):
    if not require_library(idx):
        return 0
    key = norm(args.book)
    cands = [b for b in idx["books"]
             if key in norm(b.get("title", "")) or key in norm(b["rel"])]
    if not cands:
        print(f"ERROR: 未找到图书「{args.book}」", file=sys.stderr)
        return 2
    b = cands[0]
    print(f"《{b['title']}》 {b.get('author','')}  ({b['rel']})\n")
    if b["ext"] == ".pdf":
        texts = pdf_pages_text(b["path"])
        lo = max(1, args.start)
        hi = min(len(texts), args.end)
        for i in range(lo - 1, hi):
            print(f"----- p.{i+1} -----")
            print(re.sub(r"\s+", " ", texts[i]).strip()[: args.chars])
    else:
        docs = epub_docs_text(b["path"])
        for name, txt in docs[: args.end]:
            print(f"----- {name} -----")
            print(txt[: args.chars])
    return 0


# ----------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description="书库全文检索")
    ap.add_argument("--index", default=DEFAULT_INDEX)
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("find", help="元数据检索（书名/作者/标签）")
    p.add_argument("query")
    p.add_argument("--domain", help="学科域过滤")
    p.add_argument("--limit", type=int, default=20)
    p.set_defaults(func=cmd_find)

    p = sub.add_parser("list", help="按域列出书目")
    p.add_argument("--domain")
    p.add_argument("--limit", type=int, default=30)
    p.set_defaults(func=cmd_list)

    p = sub.add_parser("grep", help="全文检索")
    p.add_argument("query")
    p.add_argument("--domain")
    p.add_argument("--book", help="限定在某本书内检索")
    p.add_argument("--regex", action="store_true", help="query 按正则解释")
    p.add_argument("--limit", type=int, default=25, help="展示条数")
    p.add_argument("--max-files", type=int, default=60, help="最多扫描多少本书")
    p.add_argument("--window", type=int, default=220, help="命中前后截取字符数")
    p.add_argument("--json", help="把完整结果写入该 JSON 路径")
    p.set_defaults(func=cmd_grep)

    p = sub.add_parser("read", help="读取指定书原文")
    p.add_argument("--book", required=True)
    p.add_argument("--start", type=int, default=1)
    p.add_argument("--end", type=int, default=5)
    p.add_argument("--chars", type=int, default=3000)
    p.set_defaults(func=cmd_read)

    args = ap.parse_args()
    idx = load_index(args.index)
    idx, _ = resolve_paths(idx)
    return args.func(idx, args)


if __name__ == "__main__":
    sys.exit(main())
