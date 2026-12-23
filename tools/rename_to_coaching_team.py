#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把专家包重命名为「健康教练团队 / health-coaching-team」。

改名映射：
  中文名  健康心理学研究台  ->  健康教练团队
  英文名  Health Psychology Research Desk -> Health Coaching Team
  标识符  health-psychology-team -> health-coaching-team

需要处理的位置：
  1. plugin.json: name / plugin / displayName / profession / agentName /
     teamInfo.leadAgent / agents[] 路径 / members[0] 的 id+name+displayName+
     profession+description+avatar
  2. 主理人 md: 文件名 + frontmatter.name + frontmatter displayName/profession
     + 正文中的中文名
  3. 主理人头像文件名
  4. settings.json 的 agent 字段
  5. README.md 的标题与表格

用法: python3 tools/rename_to_coaching_team.py <插件根目录>
"""
import json
import os
import shutil
import sys

OLD_ZH = "健康心理学研究台"
NEW_ZH = "健康教练团队"
OLD_EN = "Health Psychology Research Desk"
NEW_EN = "Health Coaching Team"
OLD_ID = "health-psychology-team"
NEW_ID = "health-coaching-team"

OLD_LEAD = OLD_ID + "-team-lead"
NEW_LEAD = NEW_ID + "-team-lead"


def replace_in_file(path, pairs):
    """在文本文件里做定点替换，返回替换次数。"""
    with open(path, encoding="utf-8", newline="") as f:
        txt = f.read()
    orig = txt
    n = 0
    for a, b in pairs:
        n += txt.count(a)
        txt = txt.replace(a, b)
    if txt != orig:
        # 保持 CRLF 风格不被改写
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(txt)
    return n


def main():
    if len(sys.argv) < 2:
        raise SystemExit("用法: python3 tools/rename_to_coaching_team.py <插件根目录>")
    root = os.path.abspath(sys.argv[1])
    if not os.path.isdir(root):
        raise SystemExit("目录不存在: %s" % root)
    print("插件根目录: %s" % root)

    # ---- 1. plugin.json ----
    pj_path = os.path.join(root, ".codebuddy-plugin", "plugin.json")
    with open(pj_path, encoding="utf-8") as f:
        pj = json.load(f)

    pj["name"] = NEW_ID
    pj["plugin"] = NEW_ID
    pj["displayName"] = {"en": NEW_EN, "zh": NEW_ZH}
    pj["profession"] = {"en": NEW_EN, "zh": NEW_ZH}
    pj["agentName"] = NEW_LEAD
    pj["agents"] = [a.replace(OLD_LEAD, NEW_LEAD) for a in pj.get("agents", [])]
    if "teamInfo" in pj:
        pj["teamInfo"]["leadAgent"] = NEW_LEAD
    for m in pj.get("members", []):
        if m.get("id") == OLD_LEAD or m.get("role") == "lead":
            m["id"] = NEW_LEAD
            m["name"] = {"en": NEW_EN, "zh": NEW_ZH}
            m["displayName"] = {"en": NEW_EN, "zh": NEW_ZH}
            m["profession"] = {"en": NEW_EN, "zh": NEW_ZH}
            m["avatar"] = m.get("avatar", "").replace(OLD_LEAD, NEW_LEAD)
            if OLD_ZH in m.get("description", ""):
                m["description"] = m["description"].replace(OLD_ZH, NEW_ZH)

    with open(pj_path, "w", encoding="utf-8", newline="") as f:
        json.dump(pj, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("✓ plugin.json 已更新")

    # ---- 2. 主理人 md：文件改名 + 内容 ----
    agents_dir = os.path.join(root, "agents")
    old_md = os.path.join(agents_dir, OLD_LEAD + ".md")
    new_md = os.path.join(agents_dir, NEW_LEAD + ".md")
    if os.path.exists(old_md):
        n = replace_in_file(old_md, [
            (OLD_ZH, NEW_ZH), (OLD_EN, NEW_EN), (OLD_LEAD, NEW_LEAD),
        ])
        os.rename(old_md, new_md)
        print("✓ 主理人 md 改名并替换 %d 处" % n)

    # ---- 3. 主理人头像改名 ----
    av_dir = os.path.join(root, "avatars")
    old_png = os.path.join(av_dir, OLD_LEAD + ".png")
    new_png = os.path.join(av_dir, NEW_LEAD + ".png")
    if os.path.exists(old_png):
        os.rename(old_png, new_png)
        print("✓ 主理人头像已改名")

    # ---- 4. settings.json ----
    sj_path = os.path.join(root, "settings.json")
    if os.path.exists(sj_path):
        n = replace_in_file(sj_path, [(OLD_LEAD, NEW_LEAD)])
        print("✓ settings.json 替换 %d 处" % n)

    # ---- 5. README.md ----
    rd_path = os.path.join(root, "README.md")
    if os.path.exists(rd_path):
        n = replace_in_file(rd_path, [
            (OLD_ZH, NEW_ZH), (OLD_EN, NEW_EN), (OLD_ID, NEW_ID),
        ])
        print("✓ README.md 替换 %d 处" % n)

    # ---- 6. 其余文件兜底（references / skills 中的提及）----
    leftover = 0
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in ("__pycache__", ".git")]
        for fn in files:
            if fn.endswith((".md", ".json", ".py", ".txt")):
                p = os.path.join(dirpath, fn)
                if p in (pj_path, sj_path):
                    continue
                leftover += replace_in_file(p, [
                    (OLD_ZH, NEW_ZH), (OLD_EN, NEW_EN), (OLD_ID, NEW_ID),
                ])
    if leftover:
        print("✓ 其他文件兜底替换 %d 处" % leftover)

    # ---- 7. 残留检查 ----
    print("\n=== 残留检查 ===")
    bad = []
    for dirpath, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in ("__pycache__", ".git")]
        for fn in files:
            p = os.path.join(dirpath, fn)
            if fn.endswith((".md", ".json", ".py", ".txt")):
                with open(p, encoding="utf-8", errors="ignore") as f:
                    t = f.read()
                for pat in (OLD_ZH, OLD_EN, OLD_ID):
                    if pat in t:
                        bad.append((os.path.relpath(p, root), pat))
    if bad:
        for rel, pat in bad:
            print("  ✗ %s 仍含 %s" % (rel, pat))
        raise SystemExit("仍有残留，需人工确认")
    print("  ✓ 无旧标识残留")


if __name__ == "__main__":
    main()
