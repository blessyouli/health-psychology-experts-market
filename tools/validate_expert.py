#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
发布前校验器：按 WorkBuddy 开放平台的实际校验规则逐项检查专家包。

规则来源（官方文档 + 实测校验器行为）：
  基础字段  name/version/description/author/agents/agentName/expertType
  展示字段  displayName/profession/displayDescription(中文 40-50 字)
            avatar(512x512, <=500KB)/categoryId/defaultInitPrompt
            plugin==name/tags(3)/quickPrompts(3)
  专家团    顶层 members 数组、成员六字段全必填、role 枚举且 lead 唯一
            settings.json 存在、settings.json.agent == plugin.json.agentName
            == 主理人 md frontmatter.name
  打包      .codebuddy-plugin/plugin.json 必须在包内（曾因打包脚本漏装被拒）

用法:
    python3 tools/validate_expert.py [包目录]
退出码: 0 = 全绿, 1 = 有 FAIL
"""
import json
import os
import re
import struct
import sys
import zipfile

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
    "plugins", "health-coaching-team")

FAILS, WARNS = [], []


def ok(cond, msg):
    if not cond:
        FAILS.append(msg)
    return "PASS" if cond else "FAIL"


def warn(cond, msg):
    if not cond:
        WARNS.append(msg)
    return "PASS" if cond else "WARN"


def read_fm(path):
    """读取 md 的 YAML frontmatter（兼容 CRLF）。"""
    try:
        txt = open(path, encoding="utf-8", newline="").read()
    except OSError:
        return []
    parts = txt.split("---")
    if len(parts) < 3:
        return []
    return [l.strip() for l in parts[1].splitlines()]


def fm_get(lines, key):
    for l in lines:
        if l.startswith(key + ":"):
            return l.split(":", 1)[1].strip().strip('"')
    return None


def png_size(path):
    with open(path, "rb") as f:
        head = f.read(24)
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return struct.unpack(">II", head[16:24])


def main():
    pj = os.path.join(ROOT, ".codebuddy-plugin", "plugin.json")
    if not os.path.exists(pj):
        print("FATAL: 找不到 %s" % pj)
        return 1
    d = json.load(open(pj, encoding="utf-8"))

    print("=" * 64)
    print("专家包发布前校验: %s" % ROOT)
    print("=" * 64)

    # ---- 基础字段 ----
    print("\n[基础字段]")
    print(" name 小写连字符      ", ok(bool(re.fullmatch(r"[a-z0-9-]+", d.get("name", ""))),
                                      "name 必须是小写字母与连字符"))
    print(" version 语义化       ", ok(bool(re.fullmatch(r"\d+\.\d+\.\d+", d.get("version", ""))),
                                      "version 必须是 x.y.z"))
    print(" plugin == name       ", ok(d.get("plugin") == d.get("name"), "plugin 必须等于 name"))
    print(" description 非空      ", ok(bool(d.get("description")), "description 必填"))
    print(" author 有 name/email ", ok(bool(d.get("author", {}).get("name")) and
                                      bool(d.get("author", {}).get("email")), "author 需含 name 与 email"))
    print(" agents 数组非空       ", ok(bool(d.get("agents")), "agents 必填"))
    print(" agentName 已声明      ", ok(bool(d.get("agentName")), "agentName 必填"))
    for a in d.get("agents", []):
        ap = os.path.join(ROOT, a.lstrip("./"))
        print("   agent 文件存在 %-52s %s" % (a, ok(os.path.exists(ap), "缺少 " + a)))

    # ---- 展示字段 ----
    print("\n[展示字段]")
    for k in ("displayName", "profession", "defaultInitPrompt"):
        v = d.get(k, {})
        print(" %-20s %s" % (k, ok(isinstance(v, dict) and "en" in v and "zh" in v,
                                  "%s 需含 en/zh" % k)))
    dd = d.get("displayDescription", {}).get("zh", "")
    cn = len(re.findall(r"[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]", dd))
    print(" displayDescription 中文 %2d 字  %s" % (cn, ok(40 <= cn <= 50, "中文须 40-50 字，实际 %d" % cn)))
    print(" displayDescription en  非空  %s" % ok(bool(d.get("displayDescription", {}).get("en")),
                                                 "英文描述必填"))
    print(" tags 恰好 3 个        ", ok(len(d.get("tags", [])) == 3, "tags 必须恰好 3 个"))
    print(" quickPrompts 恰好 3 个", ok(len(d.get("quickPrompts", [])) == 3, "quickPrompts 必须恰好 3 个"))
    qp = d.get("quickPrompts", [])
    di = d.get("defaultInitPrompt", {})
    if qp:
        print(" defaultInitPrompt==qp[0] (zh/en)", ok(di.get("zh") == qp[0].get("zh") and
                                                      di.get("en") == qp[0].get("en"),
                                                      "中英双语需各自与 quickPrompts[0] 一致"))
    print(" categoryId 非空       ", ok(bool(d.get("categoryId")), "categoryId 必填"))

    # ---- 头像 ----
    print("\n[头像]")
    avatars = [(d.get("avatar"), "team")]
    for m in d.get("members", []):
        avatars.append((m.get("avatar"), m.get("id")))
    for rel, who in avatars:
        if not rel:
            FAILS.append("头像路径缺失: %s" % who)
            print("   %-42s FAIL (路径缺失)" % who)
            continue
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p):
            FAILS.append("头像文件不存在: %s" % rel)
            print("   %-42s FAIL (文件缺失)" % who)
            continue
        dim = png_size(p)
        sz = os.path.getsize(p)
        good = dim == (512, 512) and sz <= 500 * 1024
        print("   %-42s %s %s %.0fKB" % (who, dim, ok(good, "头像须 512x512 且 <=500KB"), sz / 1024))

    # ---- 专家团 ----
    if d.get("expertType") == "team":
        print("\n[专家团]")
        ms = d.get("members")
        print(" 顶层 members 数组      ", ok(isinstance(ms, list) and len(ms) > 0,
                                         "实际校验器读顶层 members，不是 teamInfo.memberAgents"))
        if isinstance(ms, list):
            req = ["id", "name", "profession", "description", "avatar", "role"]
            for m in ms:
                miss = [k for k in req if k not in m or m[k] in (None, "", [], {})]
                print("   %-42s %s" % (m.get("id"), ok(not miss, "成员缺字段: %s" % miss)))
                if isinstance(m.get("name"), dict):
                    miss2 = [x for x in ("en", "zh") if x not in m["name"]]
                    if miss2:
                        FAILS.append("%s.name 缺 %s" % (m.get("id"), miss2))
                if m.get("role") not in ("lead", "member"):
                    FAILS.append("%s.role 非法: %r" % (m.get("id"), m.get("role")))
            leads = [m for m in ms if m.get("role") == "lead"]
            print(" lead 恰好 1 个         ", ok(len(leads) == 1, "lead 必须出现且仅出现一次，实际 %d" % len(leads)))

            # 三处一致
            sj_path = os.path.join(ROOT, "settings.json")
            if not os.path.exists(sj_path):
                FAILS.append("settings.json 缺失（包根目录必须有）")
                print(" settings.json 存在      FAIL")
                sj_agent = None
            else:
                sj = json.load(open(sj_path, encoding="utf-8"))
                sj_agent = sj.get("agent")
                print(" settings.json 存在      PASS")
            lead_id = leads[0]["id"] if leads else None
            md_name = None
            if lead_id:
                md_name = fm_get(read_fm(os.path.join(ROOT, "agents", lead_id + ".md")), "name")
            print(" 三处一致 settings/plugin/md", ok(
                sj_agent == d.get("agentName") == md_name,
                "settings.json.agent=%r plugin.agentName=%r md.name=%r" %
                (sj_agent, d.get("agentName"), md_name)))
            print(" 主理人文件名含团队前缀   ", ok(
                bool(lead_id) and d.get("agentName", "").startswith(
                    d.get("name", "").split("-")[0] + "-"),
                "主理人 md 文件名须以团队前缀开头，避免多团队安装冲突"))

    # ---- 包体 ----
    print("\n[包体]")
    for zp in sys.argv[2:] or []:
        if not os.path.exists(zp):
            continue
        z = zipfile.ZipFile(zp)
        names = z.namelist()
        has_pj = any(n.endswith(".codebuddy-plugin/plugin.json") for n in names)
        leak = [n for n in names if n.endswith(".textcache.json")]
        print(" zip %-40s plugin.json %s | 缓存泄漏 %s" % (
            os.path.basename(zp), ok(has_pj, "zip 内缺 plugin.json"),
            ok(not leak, "缓存泄漏: %s" % leak)))

    # ---- 汇总 ----
    print("\n" + "=" * 64)
    if FAILS:
        print("FAIL %d 项：" % len(FAILS))
        for f in FAILS:
            print("  - " + f)
    if WARNS:
        print("WARN %d 项：" % len(WARNS))
        for w in WARNS:
            print("  - " + w)
    if not FAILS and not WARNS:
        print("全部通过 ✓")
    print("=" * 64)
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
