#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""打包 health-coaching-team 专家包为 zip。

规则：
  - 顶层目录统一为 health-coaching-team/（解压后可直接安装）
  - 排除 __pycache__ / .git / *.pyc / 隐藏文件
  - 排除全文缓存 .textcache.json（约 494MB，本机专用，绝不随包分发）
    注意：不能按 "textcache" 子串过滤，否则会误伤 build_textcache.py
  - 输出两份：仓库内 dist/ 与仓库根目录（直发用）

用法: python3 tools/build_zip.py
"""
import json
import os
import zipfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(REPO, "plugins", "health-coaching-team")
OUTS = [
    os.path.join(REPO, "dist", "health-coaching-team.zip"),
    os.path.join(os.path.dirname(REPO), "health-coaching-team.zip"),
]
SKIP_NAMES = {".DS_Store", "Thumbs.db", "desktop.ini"}
SKIP_SUB = {"__pycache__", ".git"}


def collect():
    """收集待打包文件。

    注意：不能一刀切排除所有以 "." 开头的目录——专家包的
    `.codebuddy-plugin/plugin.json` 是平台识别专家的必需文件，
    漏掉它平台将无法解析专家信息。只排除 .git 等真正不需要的目录。
    """
    files = []
    for root, dirs, fs in os.walk(SRC):
        dirs[:] = [d for d in dirs if d not in SKIP_SUB]
        for f in fs:
            if f in SKIP_NAMES or f.endswith(".pyc"):
                continue
            if f == ".textcache.json":          # 只排除缓存文件本身
                continue
            p = os.path.join(root, f)
            arc = os.path.relpath(p, os.path.join(REPO, "plugins")).replace("\\", "/")
            files.append((arc, p))
    return files


def main():
    files = collect()
    for out in OUTS:
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
            for arc, p in sorted(files):
                z.write(p, arc)
        print("%s  <- %d files, %.2f MB"
              % (out, len(files), os.path.getsize(out) / 1024 / 1024))
    # 自检：缓存不得入包，且 plugin.json 必须入包
    with zipfile.ZipFile(OUTS[0]) as z:
        names = z.namelist()
        leak = [n for n in names if n.endswith(".textcache.json")]
        assert not leak, "缓存泄漏：%s" % leak
        need = "health-coaching-team/.codebuddy-plugin/plugin.json"
        assert need in names, "缺少 plugin.json，平台无法识别专家"
        d = json.loads(z.read(need).decode("utf-8"))
        assert d.get("displayName") and d.get("members"), "plugin.json 关键字段缺失"
    print("自检：缓存未入包 ✓ / plugin.json 已入包 ✓")


if __name__ == "__main__":
    main()
