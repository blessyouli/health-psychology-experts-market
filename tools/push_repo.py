#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
用 GitHub REST API 建仓并推送整个专家市场仓库。

为什么不用 gh CLI：本机 github.com 下载链路易断（15MB 分批失败），
而 api.github.com 全程可达。GitHub 的 Git Data API
（blob -> tree -> commit -> ref）只需这几个端点，纯 Python 即可完成全量推送。

用法：
    python3 push_repo.py <TOKEN> [repo_name]
"""
import base64
import json
import os
import sys
import urllib.error
import urllib.request

API = "https://api.github.com"
REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO_DIR = os.path.join(REPO_DIR, "health-psychology-experts-market")
API_VER = "application/vnd.github+json"
GH_VER = "2022-11-28"


def call(token, method, path, body=None, raw=False):
    """调用 GitHub API。返回解析后的 JSON 文本或原始字节。"""
    url = API + path
    data = None
    headers = {
        "Authorization": "Bearer " + token,
        "Accept": API_VER,
        "X-GitHub-Api-Version": GH_VER,
        "User-Agent": "workbuddy-expert-publisher",
    }
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            payload = r.read()
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")
        try:
            msg = json.loads(detail).get("message", detail)
        except Exception:
            msg = detail
        raise SystemExit("HTTP %s %s -> %s" % (e.code, path, msg))
    if raw:
        return payload
    return json.loads(payload.decode("utf-8")) if payload else {}


def collect_files():
    """收集仓库内需要推送的文件（跳过 .git 与缓存）。"""
    out = []
    for root, dirs, files in os.walk(REPO_DIR):
        dirs[:] = [d for d in dirs if d != ".git" and d != "__pycache__"]
        for f in files:
            if f == ".textcache.json" or f.endswith(".pyc"):
                continue
            p = os.path.join(root, f)
            rel = os.path.relpath(p, REPO_DIR).replace("\\", "/")
            out.append((rel, p))
    return sorted(out)


def main():
    if len(sys.argv) < 2:
        raise SystemExit("用法: python3 push_repo.py <TOKEN> [repo_name]")
    token = sys.argv[1].strip()
    repo_name = sys.argv[2] if len(sys.argv) > 2 else "health-psychology-experts-market"

    # 1. 验证 token
    user = call(token, "GET", "/user")
    print("✓ Token 有效，账号: %s (%s)" % (user.get("login"), user.get("name") or "-"))

    # 2. 建仓（已存在则复用）
    try:
        repo = call(token, "GET", "/repos/%s/%s" % (user["login"], repo_name))
        print("• 仓库已存在: %s" % repo["html_url"])
    except SystemExit as e:
        if "404" not in str(e):
            raise
        repo = call(token, "POST", "/user/repos", {
            "name": repo_name,
            "description": "WorkBuddy 专家市场：健康教练团队（7 人专家团 + 可自包含的健康书库技能）",
            "private": False,
            "auto_init": False,
        })
        print("✓ 已创建仓库: %s" % repo["html_url"])

    owner = user["login"]

    # 3. 写 blob
    files = collect_files()
    print("• 待推送文件: %d 个" % len(files))
    tree_entries = []
    for i, (rel, p) in enumerate(files, 1):
        with open(p, "rb") as fh:
            content = fh.read()
        blob = call(token, "POST", "/repos/%s/%s/git/blobs" % (owner, repo_name), {
            "content": base64.b64encode(content).decode("ascii"),
            "encoding": "base64",
        })
        tree_entries.append({
            "path": rel,
            "mode": "100755" if p.endswith(".py") or p.endswith(".sh") else "100644",
            "type": "blob",
            "sha": blob["sha"],
        })
        if i % 10 == 0 or i == len(files):
            print("  blob %d/%d" % (i, len(files)))

    # 4. 建 tree
    tree = call(token, "POST", "/repos/%s/%s/git/trees" % (owner, repo_name), {
        "tree": tree_entries,
    })
    print("✓ tree 创建完成")

    # 5. 建 commit
    commit = call(token, "POST", "/repos/%s/%s/git/commits" % (owner, repo_name), {
        "message": "feat: 健康教练团队专家包 v2.1.0\n\n"
                   "- 7 人专家团（主理人 + 情绪/运动/行为/营养/测量/城市）\n"
                   "- 自包含 7 份知识参考 + 可选本地书库检索技能\n"
                   "- 引文逐字校验器（check_quotes.py）与全文缓存工具\n"
                   "- 修正 PAR-Q 版本、16PF 计分口径、4 处改写冒充原文的引文",
        "tree": tree["sha"],
    })
    print("✓ commit: %s" % commit["sha"][:10])

    # 6. 更新/创建 main 分支
    try:
        call(token, "POST", "/repos/%s/%s/git/refs" % (owner, repo_name), {
            "ref": "refs/heads/main",
            "sha": commit["sha"],
        })
        print("✓ 分支 main 已创建")
    except SystemExit:
        call(token, "PATCH", "/repos/%s/%s/git/refs/heads/main" % (owner, repo_name), {
            "sha": commit["sha"],
            "force": True,
        })
        print("✓ 分支 main 已更新")

    # 7. 设默认分支 + 打开 Issues（WorkBuddy 自建市场依赖仓库内容，非 GitHub Release）
    call(token, "PATCH", "/repos/%s/%s" % (owner, repo_name), {
        "default_branch": "main",
        "has_issues": True,
    })
    print("✓ 默认分支设为 main")

    final = "https://github.com/%s/%s" % (owner, repo_name)
    print()
    print("=" * 60)
    print("仓库地址: %s" % final)
    print("raw   : https://raw.githubusercontent.com/%s/%s/main/.codebuddy-plugin/marketplace.json"
          % (owner, repo_name))
    print("=" * 60)


if __name__ == "__main__":
    main()
