#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""加载一次缓存，执行一批 (pattern, book_filter, maxhits, ctx) 检索任务。"""
import json
import os
import re
import sys

CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                     "..", "references", ".textcache.json")

TOC_HINT = re.compile(r"^\s*(Contents|List of (figures|tables|illustrations|chapters)|Index|Table of Contents)\s*$", re.I)


def main():
    jobs_file = sys.argv[1]
    with open(jobs_file, encoding="utf-8") as f:
        jobs = [json.loads(l) for l in f if l.strip() and not l.startswith("#")]
    if not os.path.exists(CACHE):
        print("CACHE_MISS: 未找到书库全文缓存。", file=sys.stderr)
        print("请先运行: python3 build_textcache.py（需本机装有书库）", file=sys.stderr)
        sys.exit(2)
    with open(CACHE, encoding="utf-8") as f:
        data = json.load(f)
    print(f"# 载入 {len(data)} 本书", flush=True)
    books = [(rel, v) for rel, v in data.items()]
    for job in jobs:
        jid = job.get("id", job["pattern"])
        pat = job["pattern"]
        bf = (job.get("book") or "").lower()
        mx = job.get("maxhits", 3)
        ctx = job.get("ctx", 700)
        mb = job.get("maxbooks", 0)
        rx = re.compile(pat, re.I)
        print(f"\n{'='*100}\n### JOB {jid} | pattern={pat} | book={job.get('book') or '*'}\n{'='*100}", flush=True)
        nbooks = 0
        for rel, v in books:
            title = v.get("title", "")
            if bf and bf not in title.lower() and bf not in rel.lower():
                continue
            pages = v.get("pages", {})
            bhit = []
            for pg in sorted(pages, key=lambda x: int(x) if str(x).isdigit() else 0):
                txt = pages[pg]
                if not txt:
                    continue
                head = re.sub(r"[ \t]+", " ", txt).strip()[:40]
                if TOC_HINT.match(head):
                    continue
                ms = list(rx.finditer(txt))
                if ms:
                    bhit.append((pg, txt, ms))
            if not bhit:
                continue
            nbooks += 1
            if mb and nbooks > mb:
                continue
            print(f"\n-- 《{title}》 ({v.get('author','')}) rel={rel} hits={len(bhit)}页", flush=True)
            for pg, txt, ms in bhit[:mx]:
                print(f"\n  [p.{pg}]")
                for m in ms[:3]:
                    s = max(0, m.start() - ctx // 2)
                    e = min(len(txt), m.end() + ctx // 2)
                    seg = re.sub(r"\s+", " ", txt[s:e])
                    print(f"    …{seg}…", flush=True)
        print(f"\n-- JOB {jid}: {nbooks} 本书命中", flush=True)


if __name__ == "__main__":
    main()
