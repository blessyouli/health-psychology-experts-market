#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
轮询 GitHub 设备码流程换取 access_token，然后建仓并推送整个专家市场仓库。

为什么不用 gh CLI / git push：
  本机 github.com 的下载链路会随机断流（15MB 分批失败），且 git 凭据管理器
  的弹窗在此环境会被拦截。但 api.github.com 与 github.com 的 OAuth 端点
  经本地代理（127.0.0.1:59054）稳定可达，故改用 REST API 走完全流程：
      device/code -> 用户在浏览器确认 -> access_token
      -> POST /user/repos -> blobs -> tree -> commit -> ref

用法:
    python3 tools/poll_and_push.py <user_code> [repo_name]
"""
import base64
import json
import os
import subprocess
import sys
import time

REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLIENT_ID = "0120e057bd645470c1ed"
SCOPE = "repo read:org workflow"


def curl(args, tries=6):
    """经本地代理发请求，失败自动重试（网络偶发断流）。"""
    last = ""
    for i in range(tries):
        p = subprocess.run(
            ["curl", "-s", "--max-time", "25", "-x", "http://127.0.0.1:59054"] + args,
            capture_output=True, text=True)
        out = p.stdout.strip()
        if out:
            return out
        last = p.stderr.strip()
        time.sleep(1.5)
    raise SystemExit("请求失败: %s" % last)


def main():
    if len(sys.argv) < 2:
        raise SystemExit("用法: python3 tools/poll_and_push.py <user_code> [repo_name]")
    user_code = sys.argv[1].strip().upper()
    repo_name = sys.argv[2] if len(sys.argv) > 2 else "health-psychology-experts-market"

    # 1. 用 user_code 换 device_code（GitHub 允许用 user_code 再换一次）
    flow = json.loads(curl([
        "-X", "POST", "-H", "Accept: application/json",
        "-d", "client_id=%s&scope=%s" % (CLIENT_ID, SCOPE.replace(" ", "%20")),
        "https://github.com/login/device/code",
    ]))
    device_code = flow["device_code"]
    print("• 设备码已就绪（%s）" % flow["user_code"])

    # 2. 轮询等待用户授权
    print("• 等待你在浏览器确认授权 ...")
    token = None
    for _ in range(110):
        body = curl([
            "-X", "POST", "-H", "Accept: application/json",
            "-d", "client_id=%s&device_code=%s&grant_type=urn:ietf:params:oauth:grant-type:device_code"
                 % (CLIENT_ID, device_code),
            "https://github.com/login/oauth/access_token",
        ], tries=3)
        try:
            d = json.loads(body)
        except Exception:
            continue
        if d.get("access_token"):
            token = d["access_token"]
            break
        if d.get("error") in ("authorization_pending", "slow_down"):
            time.sleep(d.get("interval", 5))
            continue
        raise SystemExit("授权失败: %s %s" % (d.get("error"), d.get("error_description", "")))
    if not token:
        raise SystemExit("授权超时（设备码 15 分钟过期）")
    print("✓ 已取得 access_token")

    # 3. 验证 + 建仓
    me = json.loads(curl(["-H", "Authorization: Bearer %s" % token,
                          "-H", "Accept: application/vnd.github+json",
                          "https://api.github.com/user"]))
    login = me["login"]
    print("✓ 账号: %s (%s)" % (login, me.get("name") or "-"))

    try:
        repo = json.loads(curl(["-H", "Authorization: Bearer %s" % token,
                                "-H", "Accept: application/vnd.github+json",
                                "https://api.github.com/repos/%s/%s" % (login, repo_name)]))
        print("• 仓库已存在: %s" % repo["html_url"])
    except SystemExit:
        repo = json.loads(curl([
            "-X", "POST", "-H", "Authorization: Bearer %s" % token,
            "-H", "Accept: application/vnd.github+json",
            "-H", "Content-Type: application/json",
            "-d", json.dumps({
                "name": repo_name,
                "description": "WorkBuddy 专家市场：健康教练团队（7 人专家团 + 自包含循证健康书库技能）",
                "private": False,
                "auto_init": False,
            }),
            "https://api.github.com/user/repos",
        ]))
        print("✓ 已创建仓库: %s" % repo["html_url"])

    # 4. 收集文件
    files = []
    for root, dirs, fs in os.walk(REPO_DIR):
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
        for f in fs:
            if f == ".textcache.json" or f.endswith(".pyc"):
                continue
            p = os.path.join(root, f)
            files.append((os.path.relpath(p, REPO_DIR).replace("\\", "/"), p))
    files.sort()
    print("• 待推送 %d 个文件" % len(files))

    # 5. 建 blob
    tree = []
    for i, (rel, p) in enumerate(files, 1):
        with open(p, "rb") as fh:
            content = base64.b64encode(fh.read()).decode("ascii")
        blob = json.loads(curl([
            "-X", "POST", "-H", "Authorization: Bearer %s" % token,
            "-H", "Accept: application/vnd.github+json",
            "-H", "Content-Type: application/json",
            "-d", json.dumps({"content": content, "encoding": "base64"}),
            "https://api.github.com/repos/%s/%s/git/blobs" % (login, repo_name),
        ]))
        tree.append({
            "path": rel,
            "mode": "100755" if p.endswith((".py", ".sh")) else "100644",
            "type": "blob",
            "sha": blob["sha"],
        })
        if i % 10 == 0 or i == len(files):
            print("  blob %d/%d" % (i, len(files)))

    # 6. tree -> commit -> ref
    tree_sha = json.loads(curl([
        "-X", "POST", "-H", "Authorization: Bearer %s" % token,
        "-H", "Accept: application/vnd.github+json",
        "-H", "Content-Type: application/json",
        "-d", json.dumps({"tree": tree}),
        "https://api.github.com/repos/%s/%s/git/trees" % (login, repo_name),
    ]))["sha"]
    print("✓ tree %s" % tree_sha[:10])

    commit = json.loads(curl([
        "-X", "POST", "-H", "Authorization: Bearer %s" % token,
        "-H", "Accept: application/vnd.github+json",
        "-H", "Content-Type: application/json",
        "-d", json.dumps({
            "message": "feat: 健康教练团队专家包 v2.1.0\n\n"
                       "- 7 人专家团（主理人 + 情绪/行为/运动/营养/测量/城市）\n"
                       "- 7 份自包含循证知识参考 + 可选本地书库检索技能\n"
                       "- 引文逐字校验器 check_quotes.py 与全文缓存工具\n"
                       "- 修正 PAR-Q 版本、16PF 计分口径、4 处改写冒充原文的引文",
            "tree": tree_sha,
        }),
        "https://api.github.com/repos/%s/%s/git/commits" % (login, repo_name),
    ]))
    print("✓ commit %s" % commit["sha"][:10])

    try:
        curl(["-X", "POST", "-H", "Authorization: Bearer %s" % token,
              "-H", "Accept: application/vnd.github+json",
              "-H", "Content-Type: application/json",
              "-d", json.dumps({"ref": "refs/heads/main", "sha": commit["sha"]}),
              "https://api.github.com/repos/%s/%s/git/refs" % (login, repo_name)])
        print("✓ 分支 main 已创建")
    except SystemExit:
        curl(["-X", "PATCH", "-H", "Authorization: Bearer %s" % token,
              "-H", "Accept: application/vnd.github+json",
              "-H", "Content-Type: application/json",
              "-d", json.dumps({"sha": commit["sha"], "force": True}),
              "https://api.github.com/repos/%s/%s/git/refs/heads/main" % (login, repo_name)])
        print("✓ 分支 main 已更新")

    curl(["-X", "PATCH", "-H", "Authorization: Bearer %s" % token,
          "-H", "Accept: application/vnd.github+json",
          "-H", "Content-Type: application/json",
          "-d", json.dumps({"default_branch": "main", "has_issues": True}),
          "https://api.github.com/repos/%s/%s" % (login, repo_name)])

    url = "https://github.com/%s/%s" % (login, repo_name)
    print()
    print("=" * 60)
    print("仓库: %s" % url)
    print("marketplace.json 原始地址:")
    print("https://raw.githubusercontent.com/%s/%s/main/.codebuddy-plugin/marketplace.json"
          % (login, repo_name))
    print("=" * 60)
    # 供后续步骤复用
    with open(os.path.join(REPO_DIR, ".github_repo"), "w") as f:
        f.write(url)
    print("已写入 .github_repo")


if __name__ == "__main__":
    main()
