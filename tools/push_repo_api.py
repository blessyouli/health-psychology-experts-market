#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
用 GitHub REST API（Git Data API）把整个市场仓库推上去。

用法:
    python3 tools/push_repo_api.py <token_file> [repo_name]
"""
import base64
import json
import os
import subprocess
import sys
import tempfile
import time

REPO_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# 候选代理：本地代理软件未启动时为空，走系统直连
PX_CANDIDATES = ["http://127.0.0.1:59054"]


def pick_proxy():
    """探测可用代理：代理端口能连上就用它，否则直连。

    之前硬编码 127.0.0.1:59054，代理软件关闭后请求全部失败。
    现在按可用性自动选择，直连可用时不带 -x。
    """
    import socket
    for px in PX_CANDIDATES:
        host = px.split("//")[-1].split(":")[0]
        port = int(px.rsplit(":", 1)[-1])
        s = socket.socket()
        s.settimeout(1.5)
        try:
            s.connect((host, port))
            return px
        except OSError:
            continue
        finally:
            s.close()
    return None


PX = pick_proxy()
print("proxy: %s" % (PX or "(direct)"))


def curl(args):
    """发请求并解析 JSON。GitHub 偶发返回 malformed request 时退避重试。"""
    last = ""
    base = ["curl", "-s", "--max-time", "60"]
    if PX:
        base += ["-x", PX]
    for attempt in range(8):
        p = subprocess.run(base + args, capture_output=True, text=True)
        out = p.stdout.strip()
        if out:
            try:
                d = json.loads(out)
            except Exception:
                return out
            # GitHub 偶发 malformed：换角度重试
            if isinstance(d, dict) and d.get("message") and \
                    ("malformed" in d["message"].lower() or "invalid request" in d["message"].lower()):
                last = d["message"]
                time.sleep(1.5 + attempt)
                continue
            return d
        last = p.stderr.strip()
        time.sleep(1.0)
    raise SystemExit("请求失败: %s" % last)


def api(token, method, path, body=None):
    args = ["-X", method,
            "-H", "Authorization: Bearer %s" % token,
            "-H", "Accept: application/vnd.github+json",
            "-H", "X-GitHub-Api-Version: 2022-11-28",
            "https://api.github.com" + path]
    if body is not None:
        # Windows 命令行有 32K 长度限制，大 blob 必须从文件读载荷
        fd, tmp = tempfile.mkstemp(suffix=".json")
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(body, f, ensure_ascii=False)
        args += ["-H", "Content-Type: application/json", "--data-binary", "@" + tmp]
        try:
            return curl(args)
        finally:
            try:
                os.remove(tmp)
            except OSError:
                pass
    return curl(args)


def main():
    if len(sys.argv) < 2:
        raise SystemExit("用法: python3 tools/push_repo_api.py <token_file> [repo_name]")
    token = open(sys.argv[1], encoding="utf-8").read().strip()
    repo_name = sys.argv[2] if len(sys.argv) > 2 else "health-psychology-experts-market"

    me = api(token, "GET", "/user")
    login = me["login"]
    print("OK account: %s" % login)

    repo = api(token, "GET", "/repos/%s/%s" % (login, repo_name))
    if isinstance(repo, dict) and repo.get("html_url"):
        print("REPO exists: %s" % repo["html_url"])
    else:
        repo = api(token, "POST", "/user/repos", {
            "name": repo_name,
            "description": "WorkBuddy expert marketplace: Health Psychology Research Desk",
            "private": False,
            "auto_init": False,
        })
        print("REPO created: %s" % repo.get("html_url"))

    files = []
    for root, dirs, fs in os.walk(REPO_DIR):
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
        for f in fs:
            if f == ".textcache.json" or f.endswith(".pyc"):
                continue
            p = os.path.join(root, f)
            files.append((os.path.relpath(p, REPO_DIR).replace("\\", "/"), p))
    files.sort()
    print("FILES to push: %d" % len(files))

    tree = []
    for i, (rel, p) in enumerate(files, 1):
        with open(p, "rb") as fh:
            content = base64.b64encode(fh.read()).decode("ascii")
        blob = api(token, "POST", "/repos/%s/%s/git/blobs" % (login, repo_name),
                   {"content": content, "encoding": "base64"})
        if not isinstance(blob, dict) or "sha" not in blob:
            raise SystemExit("blob failed %s -> %s" % (rel, blob))
        tree.append({"path": rel,
                     "mode": "100755" if p.endswith((".py", ".sh")) else "100644",
                     "type": "blob", "sha": blob["sha"]})
        if i % 10 == 0 or i == len(files):
            print("  blob %d/%d" % (i, len(files)))

    tree_sha = api(token, "POST", "/repos/%s/%s/git/trees" % (login, repo_name),
                   {"tree": tree})["sha"]
    print("OK tree %s" % tree_sha[:10])

    commit = api(token, "POST", "/repos/%s/%s/git/commits" % (login, repo_name), {
        "message": ("feat: Health Psychology Research Desk v2.0.1\n\n"
                    "- 7-expert team (lead + emotion/behavior/exercise/nutrition/psychometrics/urban)\n"
                    "- 7 self-contained evidence references + optional local library skill\n"
                    "- quote verbatim checker (check_quotes.py) and text cache tooling\n"
                    "- fixes: PAR-Q version, 16PF scoring scale, 4 paraphrased-as-quote citations"),
        "tree": tree_sha,
    })["sha"]
    print("OK commit %s" % commit[:10])

    # refs 已存在时 POST 会返回 422，必须显式识别，否则会误报成功而实际没推送
    res = api(token, "POST", "/repos/%s/%s/git/refs" % (login, repo_name),
              {"ref": "refs/heads/main", "sha": commit})
    if isinstance(res, dict) and res.get("ref"):
        print("OK branch main created")
    else:
        msg = (res.get("message") if isinstance(res, dict) else str(res))
        api(token, "PATCH", "/repos/%s/%s/git/refs/heads/main" % (login, repo_name),
            {"sha": commit, "force": True})
        print("OK branch main updated (%s)" % msg)

    # 回读校验：确认远端 main 的 tree 与本地一致（recursive 含目录条目，只数 blob）
    chk = api(token, "GET",
              "/repos/%s/%s/git/trees/%s?recursive=1" % (login, repo_name, commit))
    blobs = [e for e in chk.get("tree", []) if e.get("type") == "blob"] \
        if isinstance(chk, dict) else []
    print("VERIFY blobs on main: %d (local files %d)" % (len(blobs), len(tree)))
    if len(blobs) != len(tree):
        raise SystemExit("校验失败：远端 blob 数与本地不一致")

    api(token, "PATCH", "/repos/%s/%s" % (login, repo_name),
        {"default_branch": "main", "has_issues": True})

    url = "https://github.com/%s/%s" % (login, repo_name)
    print()
    print("=" * 62)
    print("REPO: %s" % url)
    print("marketplace.json:")
    print("https://raw.githubusercontent.com/%s/%s/main/.codebuddy-plugin/marketplace.json"
          % (login, repo_name))
    print("=" * 62)
    with open(os.path.join(REPO_DIR, ".github_repo"), "w", encoding="utf-8") as f:
        f.write(url)
    print("WROTE .github_repo")


if __name__ == "__main__":
    main()
