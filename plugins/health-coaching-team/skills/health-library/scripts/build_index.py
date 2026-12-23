#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
书库索引生成器 —— 为健康心理学专家团构建可检索的知识底座。

扫描本地书库中的 PDF/EPUB，提取：
  - 相对路径、绝对路径、文件类型、页数(章数)
  - 从文件名解析书名与作者
  - 依据目录结构 + 文件名关键词归入学科域
  - 关键词标签（用于按主题定位书籍）

产出：library_index.json（专家与检索脚本共用的唯一数据源）
用法：python3 build_index.py [--root 书库根目录] [--out 输出路径]
"""

import os
import re
import sys
import json
import argparse
import zipfile
import unicodedata
from collections import Counter

# ---------------------------------------------------------------- 学科域定义
# 6 个互不重叠的分析域 + 通用心理学基础域
DOMAINS = {
    "emotion": {
        "zh": "情绪科学与心理健康",
        "dirs": ["情绪", "心理神经免疫学", "身体的智慧", "正念教练"],
        "kw": ["emotion", "affect", "mood", "stress", "anxiety", "psychoneuroimmunolog",
               "trauma", "emotional", "resilience", "mindful", "coping", "情绪", "心理神经免疫",
               "正念", "压力", "创伤"],
    },
    "health_behavior": {
        "zh": "健康行为与生活方式医学",
        "dirs": ["健康行为", "生活方式医学", "生物节律", "气功"],
        "kw": ["health behavior", "lifestyle", "coaching", "habit", "adherence", "circumadian",
               "chronobiology", "sleep", "wellness", "prevention", "健康行为", "生活方式", "健康教练",
               "生物节律", "睡眠", "习惯", "循证"],
    },
    "exercise": {
        "zh": "运动科学与运动处方",
        "dirs": ["ACSM专著", "运动科学"],
        "kw": ["exercise", "fitness", "training", "acsm", "cardiorespiratory", "resistance",
               "prescription", "workout", "mobility", "flexibility", "运动", "锻炼", "处方", "体适能"],
    },
    "nutrition": {
        "zh": "营养与代谢管理",
        "dirs": ["营养学", "糖尿病", "life cycle nutrition"],
        "kw": ["nutrition", "diet", "diabet", "metabol", "carb", "protein", "micronutrient",
               "obesity", "glycemic", "eat", "feeding", "营养", "膳食", "糖尿病", "代谢", "肥胖"],
    },
    "psychometrics": {
        "zh": "心理测量与人格评估",
        "dirs": ["心理测量手册", "personality"],
        "kw": ["personality", "assessment", "psychometric", "scale", "test", "mmpi", "mbti",
               "projective", "validity", "reliability", "personality disorder", "人格", "评估",
               "心理测量", "量表", "信度", "效度"],
    },
    "urban_public_health": {
        "zh": "城市环境与公共健康",
        "dirs": ["城市环境分析与公共健康"],
        "kw": ["urban", "city", "public health", "planning", "built environment", "heat",
               "green", "housing", "equity", "社区", "城市", "公共健康", "规划", "健康城市"],
    },
    "psychology_core": {
        "zh": "心理学基础与方法",
        "dirs": ["20251007心理学手册", "健康心理学", "健康行为"],
        "kw": ["handbook of psychology", "research method", "experimental", "developmental",
               "clinical", "educational", "social", "cognitive", "neuropsychology",
               "健康心理学", "心理学手册", "研究方法", "实验", "认知"],
    },
}

# 目录名 -> 域 的直连映射（优先级高于关键词）
DIR_TO_DOMAIN = {}
for d, meta in DOMAINS.items():
    for sub in meta["dirs"]:
        DIR_TO_DOMAIN[sub] = d

# 顶层散落书籍的领域判定
LOOSE_FILE_RULES = [
    ("正念教练", "emotion"),
    ("Oxford Handbook of Evolution and the Emotions", "emotion"),
    ("Oxford Companion to Emotion", "emotion"),
    ("Philosophy of Emotion", "emotion"),
    ("Psychology of Emotion", "emotion"),
    ("Emotion and Value", "emotion"),
    ("Emotional Intelligence", "emotion"),
    ("Emotional Geographies", "emotion"),
    ("Emotional Design", "emotion"),
    ("Promoting Emotional Resilience", "emotion"),
    ("Psychopath", "emotion"),
    ("Evolutionary Psychology and Parenting", "emotion"),
    ("Mindful Coaching", "emotion"),
]

SKIP_DIR_PARTS = ("中英对照", "ebook", "__pycache__", ".workbuddy", "_build_", "tools", "src")

# 明显的分章/碎片文件
FRAGMENT_PAT = re.compile(
    r"^(chapter|chap|unit|section|part)\s*[-_]?\d*", re.I)
CHAPTER_CN_PAT = re.compile(r"^第\s*\d+\s*[章節节]")
PURE_NUM_PAT = re.compile(r"^\d{1,4}$")

# 扫描版逐页切分碎片：如 "1997-97129-001[1].pdf"、"2004-16280-003[2].pdf"
# 形态：<年份>-<数字>-<序号>[n]，同一前缀下的大量文件属于同一部书
SCAN_SPLIT_PAT = re.compile(r"^(\d{4})[-_](\d{4,6})[-_](\d{2,4})(?:\[\d+\])?$")


def is_fragment(path: str) -> bool:
    """判断是否为分章碎片而非独立书籍。"""
    stem = os.path.splitext(os.path.basename(path))[0].strip()
    if PURE_NUM_PAT.match(stem):
        return True
    if CHAPTER_CN_PAT.match(stem):
        return True
    if FRAGMENT_PAT.match(stem):
        return True
    if SCAN_SPLIT_PAT.match(stem):
        return True
    return False


def work_key(relpath: str):
    """把同一作品的切分碎片归并到一个 work_key。

    扫描版书籍常被切成上百个 pdf（如 personality/.../1997-97129-001[1].pdf），
    它们同属一本著作。归并后统计口径才准确，检索时也能指向同一部书。
    """
    parts = relpath.replace("\\", "/").split("/")
    fname = os.path.basename(parts[-1])
    stem = os.path.splitext(fname)[0].strip()
    m = SCAN_SPLIT_PAT.match(stem)
    if m:
        # 同目录下、同一 年份-编号 前缀的碎片归为一部作品
        prefix = f"{m.group(1)}-{m.group(2)}"
        return "/".join(parts[:-1] + [prefix])
    return "/".join(parts[:-1] + [stem])


def norm(text: str) -> str:
    return unicodedata.normalize("NFKC", text).lower()


def parse_title_author(fname: str):
    """从文件名解析书名与作者。"""
    stem = os.path.splitext(fname)[0]
    stem = re.sub(r"\s*\((?:z-?library|z-lib|1lib)[^)]*\)\s*", " ", stem, flags=re.I)
    stem = re.sub(r"\s*\((?:Z-Library)\)\s*", " ", stem, flags=re.I)
    stem = stem.strip(" _-")

    author = ""
    # 形态 A: "Title (Author Surname, First ...) (...)"
    m = re.match(r"^(.*?)\s*\(([A-Z][^()]{2,80}?)\)\s*(?:\(.*\))*$", stem)
    if m and "," in m.group(2):
        title, author = m.group(1).strip(), m.group(2).strip()
    else:
        # 形态 B: "Title - Author" / "Title (中文译名) (Author)"
        parts = re.split(r"\s+-\s+", stem, maxsplit=1)
        if len(parts) == 2 and 2 < len(parts[1]) < 60:
            title, author = parts[0].strip(), parts[1].strip()
        else:
            title = stem
            # 中文书名常带 "作者 著"
            m2 = re.match(r"^(.*?)\s*(.+?)\s*著\s*$", stem)
            if m2:
                title, author = m2.group(1).strip(), m2.group(2).strip()
    return title, author


def classify(relpath: str, fname: str):
    """返回 (domain, tags)。"""
    parts = relpath.replace("\\", "/").split("/")
    top = parts[0] if len(parts) > 1 else ""

    domain = DIR_TO_DOMAIN.get(top)
    if domain is None:
        for sub in parts[1:-1]:
            if sub in DIR_TO_DOMAIN:
                domain = DIR_TO_DOMAIN[sub]
                break

    if domain is None:
        low = norm(fname)
        for token, dom in LOOSE_FILE_RULES:
            if norm(token) in low:
                domain = dom
                break

    # 关键词兜底
    if domain is None:
        low = norm(fname)
        best, best_hits = None, 0
        for d, meta in DOMAINS.items():
            hits = sum(1 for k in meta["kw"] if norm(k) in low)
            if hits > best_hits:
                best, best_hits = d, hits
        domain = best or "psychology_core"

    # 标签：文件名关键词
    low = norm(fname)
    tags = []
    for d, meta in DOMAINS.items():
        for k in meta["kw"]:
            if norm(k) in low:
                tags.append(k)
    tags = list(dict.fromkeys(tags))[:12]
    return domain, tags


def pdf_pages(path: str):
    try:
        import pymupdf
        with pymupdf.open(path) as doc:
            return len(doc)
    except Exception:
        return None


def epub_chapters(path: str):
    try:
        with zipfile.ZipFile(path) as z:
            return len([n for n in z.namelist()
                        if n.lower().endswith((".html", ".xhtml", ".htm", ".opf"))])
    except Exception:
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=None, help="书库根目录")
    ap.add_argument("--out", default=None, help="输出 JSON 路径")
    ap.add_argument("--no-pages", action="store_true", help="跳过页数统计（更快）")
    ap.add_argument("--portable", action="store_true",
                    help="输出可分发版本：不含本机绝对路径，仅保留相对路径")
    args = ap.parse_args()

    root = args.root
    if not root:
        # 自动发现：优先环境变量，其次常见路径
        env = os.environ.get("HEALTH_BOOK_LIBRARY")
        cands = [env] if env else []
        cands += [
            r"D:\百度同步20261018\20260831书籍",
            r"D:\20260831书籍",
            os.path.expanduser("~/20260831书籍"),
        ]
        root = next((c for c in cands if c and os.path.isdir(c)), None)
        if not root:
            print("ERROR: 未找到书库根目录，请用 --root 指定", file=sys.stderr)
            return 1
    root = os.path.abspath(root)
    print(f"书库根目录: {root}")

    out_path = args.out or os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                        "..", "references", "library_index.json")
    out_path = os.path.abspath(out_path)

    records = []
    total_files = 0
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames
                       if not any(p in d for p in SKIP_DIR_PARTS) and not d.startswith("__")]
        for fn in filenames:
            low = fn.lower()
            if not low.endswith((".pdf", ".epub")):
                continue
            total_files += 1
            full = os.path.join(dirpath, fn)
            rel = os.path.relpath(full, root).replace("\\", "/")
            if is_fragment(rel):
                continue
            title, author = parse_title_author(fn)
            domain, tags = classify(rel, fn)
            ext = ".pdf" if low.endswith(".pdf") else ".epub"
            pages = None
            if not args.no_pages:
                pages = pdf_pages(full) if ext == ".pdf" else epub_chapters(full)
            records.append({
                "path": full,
                "rel": rel,
                "title": title,
                "author": author,
                "ext": ext,
                "pages": pages,
                "domain": domain,
                "tags": tags,
            })
            if len(records) % 100 == 0:
                print(f"  已索引 {len(records)} 本...")

    print(f"扫描文件 {total_files} 个，识别为独立书籍 {len(records)} 本")

    counter = Counter(r["domain"] for r in records)
    for d, cnt in counter.most_common():
        print(f"  {DOMAINS.get(d, {}).get('zh', d):<22} {cnt}")

    # 作品级归并：扫描版切分碎片合并为一部著作
    works = {}
    for r in records:
        wk = work_key(r["rel"])
        if wk not in works:
            works[wk] = {
                "work_key": wk,
                "title": r["title"],
                "author": r["author"],
                "domain": r["domain"],
                "ext": r["ext"],
                "tags": r["tags"],
                "files": [],
                "pages": 0,
            }
        w = works[wk]
        w["files"].append(r["rel"])
        w["pages"] += (r.get("pages") or 0)
        if not w["author"] and r["author"]:
            w["author"] = r["author"]
    print(f"归并后独立著作 {len(works)} 部"
          f"（扫描版切分碎片合并 {len(records) - len(works)} 个）")

    if args.portable:
        # 可分发版本：剥离本机绝对路径，仅保留相对路径
        for r in records:
            r.pop("path", None)
        index = {
            "root": "",                       # 不泄露本机路径
            "portable": True,
            "generated_at": __import__("datetime").datetime.now().isoformat(timespec="seconds"),
            "book_count": len(records),
            "work_count": len(works),
            "domains": {k: v["zh"] for k, v in DOMAINS.items()},
            "books": records,
        }
    else:
        index = {
            "root": root,
            "portable": False,
            "generated_at": __import__("datetime").datetime.now().isoformat(timespec="seconds"),
            "book_count": len(records),
            "work_count": len(works),
            "domains": {k: v["zh"] for k, v in DOMAINS.items()},
            "books": records,
        }
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False, indent=1)
    print(f"索引已写入: {out_path}  ({os.path.getsize(out_path)/1024:.0f} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
