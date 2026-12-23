#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""批量核验参考文件中的「需查证」标注。

背景：子代理提炼时把检索不到原文的条目标为「需查证」。但检索式过窄会造成误标
（已知案例：Lally 66 天实际可检索到 Positive Health 100+ p.216）。
本脚本一次性扫描书库，针对每个待查项用多组检索式尝试，找出能被原文支持的项。

用法:
    python3 verify_flags.py                 # 扫描全部，输出报告
    python3 verify_flags.py --only emotion  # 只跑某组
    python3 verify_flags.py --save out.json # 落盘完整命中
"""
import argparse
import json
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import book_search as bs  # noqa: E402

# ---------------------------------------------------------------- 待查项定义
# id: 归属文件；q: 检索式列表（逐个尝试，命中即停）；want: 期望命中的特征词
GROUPS = {
    "emotion": [
        ("emo-cannon-bard", "emotion-science.md",
         [r"Cannon.Bard", r"Cannon", r"thalamus.*simultaneous|simultaneous.*thalamus"],
         "Cannon-Bard 理论原文表述"),
        ("emo-schachter-singer", "emotion-science.md",
         [r"Schachter", r"two.factor.{0,40}(emotion|arousal)|two factor theory",
          r"adrenaline.{0,60}(inject|emotion|arousal)"],
         "Schachter-Singer 两因素 + adrenaline injection 实证"),
        ("emo-panksepp-systems", "emotion-science.md",
         [r"SEEKING", r"separation distress", r"PANIC.GRIEF", r"RAGE.SYSTEM",
          r"Panksepp.{0,80}(seven|nine|system)", r"affective neuroscience.{0,60}system"],
         "Panksepp 情感系统命名清单"),
        ("emo-plutchik-wheel", "emotion-science.md",
         [r"Plutchik", r"emotion wheel", r"primary.{0,20}(secondary|tertiary) emotion"],
         "Plutchik 情绪轮 初级/次级/三级命名"),
        ("emo-saf-six", "emotion-science.md",
         [r"Sandberg", r"Frijda", r"six affects|six basic affects",
          r"Smith,?\s+Sandberg"],
         "SAF 六种基本情绪"),
        ("emo-granularity-outcome", "emotion-science.md",
         [r"emotion granularity.{0,120}(regulat|effect|predict)",
          r"granularity.{0,80}reappraisal|reappraisal.{0,80}granularity",
          r"negative emotion.{0,60}granularity.{0,60}(inhibit|suppress)"],
         "情绪粒度与调节能力的实证方向"),
        ("emo-stress-cortisol-inflammation", "emotion-science.md",
         [r"cortisol.{0,120}(CRP|IL-6|interleukin|inflammat)",
          r"(CRP|C-reactive protein|IL-6).{0,120}cortisol",
          r"chronic stress.{0,120}(inflammat|disease susceptib)"],
         "慢性压力→皮质醇→炎症标志物完整链路"),
        ("emo-mbsr-8week", "emotion-science.md",
         [r"MBSR", r"Mindfulness-Based Stress Reduction",
          r"eight.week.{0,60}(mindful|meditat)",
          r"45.minute.{0,40}mindful|daily.{0,30}practice.{0,30}45"],
         "MBSR 8周协议结构与效应量"),
        ("emo-erq-items", "emotion-science.md",
         [r"Gross and John|Gross & John|Gross,? John",
          r"emotion regulation questionnaire", r"\bERQ\b",
          r"reappraisal.{0,60}(six|6)\s*items|reappraisal.{0,40}6.item"],
         "ERQ 重评6题/抑制4题与常模"),
    ],
    "behavior": [
        ("beh-com-b", "health-behavior-change.md",
         [r"COM-B", r"behaviour change wheel|behavior change wheel",
          r"capability.{0,30}opportunity.{0,30}motivation"],
         "COM-B 三要素与行为变化轮"),
        ("beh-howey-range", "health-behavior-change.md",
         [r"Howey", r"254 days", r"18.{0,10}254",
          r"self.reported habit strength|habit strength index|SRHI"],
         "Howey 18–254 天区间 / SRHI 量表"),
        ("beh-habit-loop", "health-behavior-change.md",
         [r"cue.{0,30}craving.{0,30}(routine|behavio|reward)",
          r"hint.{0,20}craving.{0,30}reward|cue-craving",
          r"prompts?.{0,20}cravings?.{0,30}behavio"],
         "提示—渴求—行为—奖赏循环"),
        ("beh-smart", "health-behavior-change.md",
         [r"\bSMART\b", r"specific,? measurable.{0,60}achievable",
          r"achievable.{0,40}relevant.{0,40}time"],
         "SMART 逐项定义"),
        ("beh-coaching-habit-questions", "health-behavior-change.md",
         [r"Coaching Habit", r"Bungay", r"what.{0,20}you want.{0,20}what",
          r"kick.{0,10}question|how can I help"],
         "The Coaching Habit 具体提问清单"),
        ("beh-health-and-behavior", "health-behavior-change.md",
         [r"Health and Behavior", r"biological.{0,30}behavioral.{0,30}social",
          r"three.{0,20}levels.{0,60}(biology|behavior)"],
         "Health and Behavior 三层框架具体内容"),
        ("beh-sleep-hygiene", "health-behavior-change.md",
         [r"sleep hygiene", r"sleep restriction therap",
          r"stimulus control", r"CBT-I|cognitive behavioral therapy for insomnia"],
         "睡眠卫生逐条实证与睡眠限制疗法"),
        ("beh-mi-traps", "health-behavior-change.md",
         [r"(common|classic).{0,30}traps.{0,40}MI|traps.{0,30}motivational interviewing",
          r"MI traps|interviewing traps",
          r"(giving advice|righting reflex).{0,60}(trap|warning)"],
         "MI 早期陷阱其余四项"),
    ],
    "exercise": [
        ("ex-rir", "exercise-prescription.md",
         [r"repetitions in reserve", r"\bRIR\b",
          r"reserve.{0,40}repetition|repetition.{0,30}reserve",
          r"to fatigue.{0,40}failure"],
         "RIR 术语原文"),
        ("ex-parq-items", "exercise-prescription.md",
         [r"PAR-Q\+|PARQ\+|Physical Activity Readiness Questionnaire",
          r"readiness questionnaire.{0,60}(seven|7|items|questions)",
          r"PAR-Q.{0,80}question"],
         "PAR-Q+ 逐题条目与计分"),
        ("ex-walk-test-15km", "exercise-prescription.md",
         [r"1\.5 km", r"1,5 km", r"one and a half kilometer",
          r"walk.{0,20}test.{0,60}(1\.5|1,5)|Rockport"],
         "1.5 km 走/跑测试"),
    ],
    "nutrition": [
        ("nut-thyroid-repro", "nutrition-metabolism.md",
         [r"thyroid.{0,80}(T3|T4|TSH)", r"\bTSH\b", r"hypothyroid",
          r"gonadotropin.{0,60}(LH|FSH)|\bFSH\b.{0,60}\bLH\b",
          r"estrogen.{0,60}amenorrhea|amenorrhea.{0,60}estrogen"],
         "厌食症甲功/性腺激素参考区间"),
        ("nut-binge-endocrine", "nutrition-metabolism.md",
         [r"binge eating.{0,120}(hormone|endocrine|metabolic adapt)",
          r"metabolic adaptation", r"refeeding.{0,80}binge"],
         "暴食症独立内分泌改变与代谢适应"),
        ("nut-thiamine-refeeding", "nutrition-metabolism.md",
         [r"thiamine|thiamin", r"vitamin B1",
          r"refeeding.{0,200}(thiamine|B1)",
          r"Wernicke"],
         "再喂养综合征硫胺素监测"),
        ("nut-protein-fluid-calc", "nutrition-metabolism.md",
         [r"0\.8.{0,10}1\.2\s*g/kg|0\.8-1\.2",
          r"protein.{0,60}g/kg", r"30.{0,10}35\s*mL/kg",
          r"fluid.{0,60}mL/kg", r"Estimating Protein Requirements",
          r"Estimating Fluid Requirements"],
         "蛋白 0.8–1.2 g/kg 与液体 30–35 mL/kg"),
    ],
    "psychometrics": [
        ("psy-mbti-retest", "psychometrics-assessment.md",
         [r"MBTI", r"Myers.Briggs", r"test.retest.{0,80}(MBTI|Myers)",
          r"retest reliabilit.{0,80}(MBTI|type)"],
         "MBTI 重测信度数值"),
        ("psy-16pf", "psychometrics-assessment.md",
         [r"16PF", r"sixteen personality factor",
          r"(warmth|abstractedness).{0,60}(factor|scale)",
          r"Cattell.{0,60}(16|sixteen)"],
         "16PF 16 因子名称与界值"),
        ("psy-depress-anxiety-items", "psychometrics-assessment.md",
         [r"Hamilton Depression|HAMD|HRSD",
          r"Hamilton Anxiety|HAMA",
          r"BDI-II|Beck Depression Inventory",
          r"Beck Anxiety Inventory|\bBAI\b",
          r"PCL-5|PTSD Checklist"],
         "HRSD/HAMA/BDI-II/BAI/PCL-5 条目与锚点"),
        ("psy-scl90", "psychometrics-assessment.md",
         [r"SCL-90", r"Symptom Checklist.{0,20}90",
          r"somatization.{0,30}obsessional|hostility.{0,30}paranoid",
          r"nine.{0,20}symptom dimensions|factor structure"],
         "SCL-90-R 90条目与9维度"),
        ("psy-fatigue-scales", "psychometrics-assessment.md",
         [r"Fatigue Severity Scale|\bFSS\b",
          r"Multidimensional Fatigue Inventory|\bMFI\b",
          r"Chalder Fatigue|Chalder.{0,30}fatigue",
          r"fatigue.{0,40}questionnaire"],
         "疲乏标准化测量工具条目与界值"),
        ("psy-woc", "psychometrics-assessment.md",
         [r"WOC|Way of Coping|Coping Orientation",
          r"problem.focused.{0,60}avoidant", r"coping.{0,40}orientation.{0,40}(scale|questionnaire)"],
         "WOC 分量表结构与条目"),
    ],
    "urban": [
        ("urb-gvi", "urban-public-health.md",
         [r"green view index|\bGVI\b", r"street view.{0,60}(green|vegetation)",
          r"visual green|greenness.{0,40}index"],
         "街景绿视率 GVI 原始方法学定义"),
        ("urb-hhrs-leadsafe", "urban-public-health.md",
         [r"Housing Health Rating System|\bHHRS\b",
          r"lead.safe", r"lead hazard|lead poisoning",
          r"healthy homes.{0,40}(standard|rating)"],
         "HHRS 分级与 Lead-safe 条款"),
        ("urb-china-canopy-threshold", "urban-public-health.md",
         [r"40\s*%|canopy cover.{0,80}(threshold|percent|%)",
          r"Ziter|canopy.{0,60}temperature.{0,60}(reduction|lower)"],
         "中国情境树冠覆盖率与热岛阈值"),
        ("urb-sponge-city", "urban-public-health.md",
         [r"sponge city|sponge urban|海绵城市",
          r"permeab", r"urban.{0,40}(retention|infiltrat)"],
         "海绵城市政策与效果评估"),
    ],
}


def load_cache():
    """载入文本缓存（若已构建）。"""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        "..", "references", ".textcache.json")
    if not os.path.exists(path):
        return None
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


def scan(idx, groups, max_files, window=200):
    """扫描书库，针对每个 pattern 收集命中。

    优先使用文本缓存（build_textcache.py 产出），无缓存时回退到直接解析。

    关键：必须排除目录/索引页造成的假阳性——书末的 "Index"、"List of figures"、
    参考文献条目里出现检索词并不代表正文有论述。因此对每个命中做正文密度检验：
    命中页必须有成句的叙述性文字，而非仅是条目名或页码索引。
    """
    pats = []
    meta = []
    for gid, items in groups.items():
        for iid, fname, queries, want in items:
            for qi, q in enumerate(queries):
                pats.append(re.compile(q, re.I))
                meta.append((gid, iid, fname, qi, q, want))
    hits = {m[1]: [] for m in meta}

    cache = load_cache()
    if cache:
        books = [(rel, v) for rel, v in cache.items()]
        print(f"使用文本缓存：{len(books)} 本", file=sys.stderr)
    else:
        books = []
        for b in idx["books"]:
            p = b.get("path")
            if not p or not os.path.exists(p):
                continue
            try:
                if b["ext"] == ".pdf":
                    texts = bs.pdf_pages_text(p)
                    pages = {str(i + 1): t for i, t in enumerate(texts) if t and t.strip()}
                else:
                    pages = {nm: t for nm, t in bs.epub_docs_text(p) if t and t.strip()}
            except Exception:
                continue
            if not pages:
                continue
            books.append((b["rel"], {"title": b["title"], "author": b.get("author", ""),
                                     "ext": b["ext"], "domain": b.get("domain", ""),
                                     "pages": pages}))

    nfiles = 0
    # 目录/索引页特征
    TOC_PAT = re.compile(r"(list of (figures|tables|abbreviations|illustrations)"
                         r"|^\s*index\s*$|^\s*contents\s*$|chapter \d+\s+\.{2,}\s*\d+"
                         r"|^\s*[A-Z][A-Za-z ,'-]{2,40}\s+\.{2,}\s*\d+\s*$)",
                         re.I | re.M)

    def prose_score(txt):
        """正文密度：句子型文字占比；排除索引式条目与目录页。"""
        if not txt or len(txt.strip()) < 250:
            return 0.0
        if TOC_PAT.search(txt):
            return 0.0
        sents = re.findall(r"[A-Za-z][^.!?]{25,}?[.!?]", txt)
        words = re.findall(r"[A-Za-z]{2,}", txt)
        if len(words) < 40:
            return 0.0
        idx_like = len(re.findall(r"[A-Za-z]{3,}\s*,?\s*\d{1,4}\s*$", txt, re.M))
        if idx_like > 10:
            return 0.0
        return min(1.0, len(sents) / max(1.0, len(words) / 10))

    for rel, v in books:
        nfiles += 1
        pagemap = [(nm, t) for nm, t in v["pages"].items()]
        blob = "\n".join(t for _, t in pagemap)
        if not blob or len(blob.strip()) < 200:
            continue
        if len(re.findall(r"[A-Za-z]{3,}", blob)) < 50:
            continue
        for pi, pat in enumerate(pats):
            gid, iid, fname, qi, q, want = meta[pi]
            if hits[iid] and hits[iid][-1].get("_q") == qi:
                continue
            if not pat.search(blob):
                continue
            best = None
            for nm, t in pagemap:
                mm = pat.search(t)
                if not mm:
                    continue
                sc = prose_score(t)
                if sc < 0.3:
                    continue
                s = max(0, mm.start() - window)
                e = min(len(t), mm.end() + window)
                cand = (sc, nm, bs.clean_snippet(t[s:e], 420))
                if best is None or cand[0] > best[0]:
                    best = cand
                break
            if best is None:
                continue
            hits[iid].append({
                "_q": qi,
                "query": q,
                "book": v["title"],
                "author": v.get("author", ""),
                "loc": str(best[1]),
                "prose": round(best[0], 2),
                "path": rel,
                "snippet": best[2],
            })
    return hits, nfiles


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only", default=None, help="只跑某一组")
    ap.add_argument("--max-files", type=int, default=10000)
    ap.add_argument("--save", default=None)
    args = ap.parse_args()

    idx = bs.load_index(bs.DEFAULT_INDEX)
    idx, _ = bs.resolve_paths(idx)
    groups = {k: v for k, v in GROUPS.items()
              if args.only is None or k == args.only}
    print(f"待查项 {sum(len(v) for v in groups.values())} 个，"
          f"扫描书库（上限 {args.max_files} 本）...", file=sys.stderr)
    hits, nfiles = scan(idx, groups, args.max_files)
    print(f"扫描完成，共 {nfiles} 本。\n")

    rows = []
    for gid, items in groups.items():
        for iid, fname, queries, want in items:
            hh = hits.get(iid, [])
            status = "FOUND" if hh else "MISS"
            print(f"[{status}] {iid}  ({fname})")
            print(f"        待查内容: {want}")
            if hh:
                for h in hh[:3]:
                    print(f"        → 《{h['book'][:52]}》 [{h['loc']}]")
                    print(f"          {h['snippet'][:230]}")
                    print(f"          (检索式: {h['query']})")
            print()
            rows.append({
                "id": iid, "group": gid, "file": fname, "want": want,
                "status": status, "hits": hh,
            })
    if args.save:
        with open(args.save, "w", encoding="utf-8") as f:
            json.dump(rows, f, ensure_ascii=False, indent=1)
        print(f"完整结果已写入 {args.save}")


if __name__ == "__main__":
    main()
