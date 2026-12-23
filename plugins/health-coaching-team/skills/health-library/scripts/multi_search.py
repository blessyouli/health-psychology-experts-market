#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""一次性加载 textcache，对多个正则做全库/指定书检索。

用法:
  python3 multi_search.py --pattern "Cannon.Bard" --maxhits 5
  python3 multi_search.py --pattern "Panksepp" --book "Emotion" --maxhits 3
  python3 multi_search.py --file patterns.txt
"""
import argparse
import json
import os
import re
import sys

CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "..", "references", ".textcache.json")

# 书末索引/参考文献等噪声页特征
INDEX_HINT = re.compile(r"^\s*(Index|References|Bibliography|Notes)\s*$", re.I)
TOC_HINT = re.compile(r"^\s*(Contents|List of (figures|tables|illustrations)|Index)\s*$", re.I)


def load():
    if not os.path.exists(CACHE):
        print("CACHE_MISS: 未找到书库全文缓存。", file=sys.stderr)
        print("请先运行: python3 build_textcache.py（需本机装有书库）", file=sys.stderr)
        sys.exit(2)
    with open(CACHE, encoding="utf-8") as f:
        return json.load(f)


def clean(t):
    return re.sub(r"[ \t]+", " ", t)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pattern", action="append", default=[])
    ap.add_argument("--file", default=None)
    ap.add_argument("--book", default=None, help="书名子串过滤")
    ap.add_argument("--maxhits", type=int, default=4)
    ap.add_argument("--ctx", type=int, default=700)
    ap.add_argument("--maxbooks", type=int, default=0, help="最多报告多少本书")
    args = ap.parse_args()

    pats = list(args.pattern)
    if args.file:
        with open(args.file, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line and not line.startswith("#"):
                    pats.append(line)
    if not pats:
        print("no patterns", file=sys.stderr)
        return 1

    data = load()
    compiled = [(p, re.compile(p, re.I)) for p in pats]
    books = {}
    for rel, v in data.items():
        title = v.get("title", "")
        if args.book and args.book.lower() not in title.lower() and args.book.lower() not in rel.lower():
            continue
        books[rel] = v

    print(f"# 载入 {len(books)} 本书\n")
    for p, rx in compiled:
        print(f"\n{'='*100}\n### PATTERN: {p}\n{'='*100}")
        nbooks = 0
        nhit = 0
        for rel, v in books.items():
            pages = v.get("pages", {})
            bhit = []
            for pg in sorted(pages, key=lambda x: int(x) if str(x).isdigit() else 0):
                txt = pages[pg]
                if not txt:
                    continue
                # 跳过纯索引页/目录页
                head = clean(txt).strip()[:40]
                if TOC_HINT.match(head) or INDEX_HINT.match(head):
                    continue
                ms = list(rx.finditer(txt))
                if ms:
                    bhit.append((pg, txt, ms))
            if not bhit:
                continue
            nbooks += 1
            nhit += len(bhit)
            if args.maxbooks and nbooks > args.maxbooks:
                continue
            print(f"\n-- 《{v.get('title','')}》 ({v.get('author','')}) rel={rel} hits={len(bhit)}页")
            for pg, txt, ms in bhit[:args.maxhits]:
                print(f"\n  [p.{pg}]")
                for m in ms[:3]:
                    s = max(0, m.start() - args.ctx // 2)
                    e = min(len(txt), m.end() + args.ctx // 2)
                    seg = re.sub(r"\s+", " ", txt[s:e])
                    print(f"    …{seg}…")
        print(f"\n-- 总计: {nbooks} 本书, {nhit} 页命中")


if __name__ == "__main__":
    main()
