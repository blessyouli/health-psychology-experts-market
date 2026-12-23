#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""一次性抽取全书库文本到磁盘缓存，供多次核验复用。

PDF 解析是主要耗时点（519 本全量约 15–20 分钟）。抽一次存成 JSON 缓存，
后续所有核验任务都从缓存读取，把核验耗时从"小时级"降到"秒级"。

缓存结构:
    { "rel_path": {"title":..., "ext":..., "pages": {"1": "text", ...} } }
"""
import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import book_search as bs  # noqa: E402

CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "..", "references", ".textcache.json")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rebuild", action="store_true", help="忽略已有缓存重新抽取")
    ap.add_argument("--out", default=CACHE)
    args = ap.parse_args()
    out = os.path.abspath(args.out)

    if os.path.exists(out) and not args.rebuild:
        with open(out, encoding="utf-8") as f:
            data = json.load(f)
        print(f"已有缓存：{len(data)} 本书，{os.path.getsize(out)/1024/1024:.1f} MB")
        print(f"路径：{out}")
        return 0

    idx = bs.load_index(bs.DEFAULT_INDEX)
    idx, _ = bs.resolve_paths(idx)
    data = {}
    n = 0
    for b in idx["books"]:
        p = b.get("path")
        if not p or not os.path.exists(p):
            continue
        try:
            if b["ext"] == ".pdf":
                texts = bs.pdf_pages_text(p)
                pages = {str(i + 1): t for i, t in enumerate(texts) if t and t.strip()}
            else:
                docs = bs.epub_docs_text(p)
                pages = {nm: t for nm, t in docs if t and t.strip()}
        except Exception as e:
            print(f"[跳过] {b['title'][:40]}: {e}", file=sys.stderr)
            continue
        if not pages:
            continue
        data[b["rel"]] = {
            "title": b["title"],
            "author": b.get("author", ""),
            "ext": b["ext"],
            "domain": b.get("domain", ""),
            "pages": pages,
        }
        n += 1
        if n % 50 == 0:
            print(f"  已抽取 {n} 本...", file=sys.stderr)

    with open(out, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    total_chars = sum(len(t) for v in data.values() for t in v["pages"].values())
    print(f"✓ 抽取完成：{n} 本书，{total_chars/1e6:.1f} 百万字符")
    print(f"  缓存：{out}  ({os.path.getsize(out)/1024/1024:.1f} MB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
