#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从文本缓存中提取指定书指定页的完整原文，用于人工逐条判定。

用法:
    python3 read_cache.py "Emotion (Charlie Kurth)" 32 117 73
    python3 read_cache.py --grep "COM-B" "Health Psychology A Textboo" 46
"""
import argparse
import json
import os
import re
import sys

CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "..", "references", ".textcache.json")


def load():
    if not os.path.exists(CACHE):
        print("CACHE_MISS: 未找到书库全文缓存。", file=sys.stderr)
        print("请先运行: python3 build_textcache.py（需本机装有书库）", file=sys.stderr)
        sys.exit(2)
    with open(CACHE, encoding="utf-8") as f:
        return json.load(f)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("book", help="书名关键词")
    ap.add_argument("pages", nargs="+", help="页码（页码即 key，可用 '?' 表示全部）")
    ap.add_argument("--grep", default=None, help="仅显示含该词的段落")
    ap.add_argument("--chars", type=int, default=1800)
    args = ap.parse_args()

    data = load()
    key = None
    for rel, v in data.items():
        if args.book.lower() in v["title"].lower() or args.book.lower() in rel.lower():
            key = rel
            break
    if key is None:
        cand = [v["title"] for v in data.values() if args.book.lower() in v["title"].lower()]
        print(f"未找到。可选近似标题：")
        for c in cand[:8]:
            print("  ", c)
        return 1
    v = data[key]
    print(f"《{v['title']}》  ({v.get('author','')})\n")
    for pg in args.pages:
        if pg not in v["pages"]:
            print(f"----- p.{pg} (无此页) -----")
            continue
        txt = v["pages"][pg]
        print(f"----- p.{pg} -----")
        if args.grep:
            pat = re.compile(args.grep, re.I)
            for m in pat.finditer(txt):
                s = max(0, m.start() - args.chars // 2)
                e = min(len(txt), m.end() + args.chars // 2)
                seg = re.sub(r"\s+", " ", txt[s:e])
                print(f"  …{seg}…\n")
        else:
            print(re.sub(r"\s+", " ", txt)[:args.chars])
        print()
    return 0


if __name__ == "__main__":
    sys.exit(main())
