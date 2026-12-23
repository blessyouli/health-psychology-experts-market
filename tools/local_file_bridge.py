#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
本地文件桥：供浏览器页面（https://open.workbuddy.cn）通过 fetch 取本机 zip。

用法:
    python3 tools/local_file_bridge.py <zip_path> [port]

设计要点:
  * 绑定 127.0.0.1 —— Chrome 对 http://127.0.0.1 视作 potentially trustworthy，
    允许 https 页面 fetch，不受混合内容拦截（localhost 豁免）。
  * 返回 Access-Control-Allow-Origin: *，避免 CORS 阻断。
  * 只提供只读 GET，不接受任何写操作。
"""
import os
import sys
import threading
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

ZIP_PATH = ""
PORT = 8765


class Handler(BaseHTTPRequestHandler):
    def _cors(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "GET, HEAD, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "*")
        self.send_header("Cache-Control", "no-store")

    def do_OPTIONS(self):
        self.send_response(204)
        self._cors()
        self.end_headers()

    def do_HEAD(self):
        self.send_response(200)
        self._cors()
        self.send_header("Content-Type", "application/zip")
        self.send_header("Content-Length", str(os.path.getsize(ZIP_PATH)))
        self.end_headers()

    def do_GET(self):
        path = self.path.split("?")[0]
        if path in ("/", "/health-coaching-team.zip"):
            size = os.path.getsize(ZIP_PATH)
            self.send_response(200)
            self._cors()
            self.send_header("Content-Type", "application/zip")
            self.send_header("Content-Length", str(size))
            self.send_header("Content-Disposition",
                             'attachment; filename="health-coaching-team.zip"')
            self.end_headers()
            with open(ZIP_PATH, "rb") as f:
                while True:
                    chunk = f.read(262144)
                    if not chunk:
                        break
                    self.wfile.write(chunk)
            print("[bridge] served %s (%d bytes)" % (ZIP_PATH, size))
        else:
            self.send_response(404)
            self._cors()
            self.end_headers()

    def log_message(self, fmt, *args):
        pass


def main():
    global ZIP_PATH, PORT
    if len(sys.argv) < 2:
        raise SystemExit("用法: python3 tools/local_file_bridge.py <zip_path> [port]")
    ZIP_PATH = os.path.abspath(sys.argv[1])
    if len(sys.argv) > 2:
        PORT = int(sys.argv[2])
    if not os.path.isfile(ZIP_PATH):
        raise SystemExit("文件不存在: %s" % ZIP_PATH)
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print("[bridge] serving %s on http://127.0.0.1:%d/health-coaching-team.zip"
          % (ZIP_PATH, PORT))
    srv.serve_forever()


if __name__ == "__main__":
    main()
