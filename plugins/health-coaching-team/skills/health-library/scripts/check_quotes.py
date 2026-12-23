#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""逐字校验参考文件中的英文引文是否真实存在于书库缓存中。

复核中发现：子代理可能把书中内容**改写**后放进引号——形式上像原文，
实则查无实据。这是最危险的一类错误：引用看起来规范，但无法回溯。

做法（v2：字符序列匹配，取代 v1 的逐窗口词比对）：
  1. 页面文本先做「PDF 断词还原」——行尾连字符 `-\n` 与软连字符 `\xad`
     一律去掉并把两段单词接回（incor-\\nporates -> incorporates）。
  2. 每页生成两种字符序列：P1（词间保留空格）与 P2（词间不留空格）。
     引文同理生成 Q1 / Q2。
  3. 判定顺序：Q1 命中 P1 = 完全逐字；否则 Q2 命中 P2 = 仅断词/分词差异，
     原文属实；否则按省略号切片段做部分命中。
  4. 全书库单次遍历完成全部引文与片段的匹配。

用法: python3 check_quotes.py
"""
import glob
import json
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "..", "references", ".textcache.json")
REFS = os.path.join(HERE, "..", "references")

# 量表条目本身即逐字条目（表格形式），不做逐字校验
SKIP_MARKERS = [
    "I control my emotions by", "I am confident that I can", "I am certain that",
    "I feel motivated to be active", "Others encourage me", "I motivate myself",
    "Just before I start physical", "When I'm in my local supermarket",
    "If I'm shopping and tempted",
]

# 行尾断词：'-' 后可跟空白再换行；软连字符 \xad
_EOL_HYPHEN = re.compile(r"-\s*\n\s*")
_TOKEN = re.compile(r"[A-Za-z0-9]+")


def page_tokens(raw):
    """页面原文 -> 词序列。还原 PDF 行尾断词与软连字符。"""
    s = raw.lower()
    s = s.replace("\xad", "")
    s = _EOL_HYPHEN.sub("", s)
    s = s.replace("\n", " ")
    return _TOKEN.findall(s)


def quote_tokens(q):
    """引文 -> 词序列（引文自身无换行，不做断词还原）。"""
    s = unicodedata.normalize("NFKC", q).lower()
    s = s.replace("\xad", "")
    s = s.replace("\n", " ")
    return _TOKEN.findall(s)


def variants(toks):
    """返回 (带空格序列, 无空格序列)。"""
    return " ".join(toks), "".join(toks)


def collect_quotes():
    """从参考文件抽取英文引文。"""
    pat = re.compile(r'"([^"]{25,600})"')
    rows = []
    for f in sorted(glob.glob(os.path.join(REFS, "*.md"))):
        s = open(f, encoding="utf-8").read()
        for m in pat.finditer(s):
            q = m.group(1)
            if q.count(" ") < 6 or any(k in q for k in SKIP_MARKERS):
                continue
            if re.search(r"[\u4e00-\u9fff`]", q):
                continue
            if len(re.findall(r"[A-Za-z]{2,}", q)) < 8:
                continue
            if "--" in q or "/" in q:
                continue
            ln = s[:m.start()].count("\n") + 1
            rows.append({"file": os.path.basename(f), "line": ln,
                         "quote": q, "qw": quote_tokens(q)})
    return rows


def main():
    if not os.path.exists(CACHE):
        print("ERROR: 无缓存，请先运行 build_textcache.py", file=sys.stderr)
        return 2
    with open(CACHE, encoding="utf-8") as f:
        data = json.load(f)

    rows = collect_quotes()
    # 构造查询集合：整条引文 + 省略号切出的片段
    queries = []   # (kind, row_idx, frag_idx, q1, q2)
    for i, r in enumerate(rows):
        r["hits_exact"] = []
        r["hits_loose"] = []
        r["frag_hits"] = [0] * 99
        r["frag_tot"] = 0
        q1, q2 = variants(r["qw"])
        queries.append(("full", i, -1, q1, q2))
        frags = [quote_tokens(x) for x in
                 re.split(r"\s*\.{2,}\s*|\s*…\s*", r["quote"])]
        frags = [f for f in frags if len(f) >= 6]
        r["frag_tot"] = len(frags)
        for j, ft in enumerate(frags):
            f1, f2 = variants(ft)
            queries.append(("frag", i, j, f1, f2))
    print(f"待校验引文 {len(rows)} 条 | 查询串 {len(queries)} 个\n")

    # 单次遍历全书库
    n_pages = 0
    for rel, v in data.items():
        title = v.get("title", "")
        for pg, raw in v.get("pages", {}).items():
            n_pages += 1
            toks = page_tokens(raw)
            p1, p2 = variants(toks)
            for kind, ri, fi, q1, q2 in queries:
                if not q1:
                    continue
                if kind == "full":
                    r = rows[ri]
                    if len(r["hits_exact"]) >= 3:
                        continue
                    if q1 in p1:
                        r["hits_exact"].append((title, pg))
                    elif q2 in p2:
                        r["hits_loose"].append((title, pg))
                else:
                    r = rows[ri]
                    if r["frag_hits"][fi]:
                        continue
                    if q1 in p1 or q2 in p2:
                        r["frag_hits"][fi] = 1
    print(f"扫描 {n_pages} 页\n")

    exact, loose, partial, bad = [], [], [], []
    for r in rows:
        if r["hits_exact"]:
            exact.append(r)
        elif r["hits_loose"]:
            loose.append(r)
        elif r["frag_tot"]:
            ratio = sum(r["frag_hits"][:r["frag_tot"]]) / r["frag_tot"]
            r["ratio"] = round(ratio, 2)
            (partial if ratio >= 0.7 else bad).append(r)
        else:
            bad.append(r)

    print(f"逐字校验：{len(rows)} 条引文 | 完全通过 {len(exact)} | "
          f"断词差异通过 {len(loose)} | 片段可验 {len(partial)} | "
          f"查无实据 {len(bad)}\n")
    if loose:
        print("── ◐ 断词差异通过（原文属实，仅 PDF 行尾断词） ──")
        for r in loose:
            t, pg = r["hits_loose"][0]
            print(f"  {r['file']} L{r['line']}: 《{t[:44]}》 缓存页 {pg}")
    if partial:
        print("── ◐ 片段可验 ──")
        for r in partial:
            print(f"  {r['file']} L{r['line']}: 片段命中 {r['ratio']}")
    if bad:
        print("── ✗ 查无实据（须改写或撤下） ──")
        for r in bad:
            print(f"  {r['file']} L{r['line']}: {r['quote'][:160]}")
    if exact:
        print("── ✓ 完全通过 ──")
        for r in exact:
            t, pg = r["hits_exact"][0]
            print(f"  {r['file']} L{r['line']}: 《{t[:44]}》 缓存页 {pg}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
