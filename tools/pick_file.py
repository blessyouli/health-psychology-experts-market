#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
对已经弹出的原生文件对话框填入文件路径并确认打开。

单独运行（与点击动作分开）可确保对话框已完全初始化，
此时 WM_SETTEXT + BM_CLICK 的成功率最高。

用法:
    python3 tools/pick_file.py <file_path>
"""
import ctypes
import ctypes.wintypes as wt
import sys
import time

u = ctypes.windll.user32
WM_SETTEXT = 0x000C
WM_CLOSE = 0x0010
BM_CLICK = 0x00F5
EnumProc = ctypes.WINFUNCTYPE(ctypes.c_bool, wt.HWND, wt.LPARAM)


def _children(hwnd):
    rows = []

    def cb(h, l):
        cls = ctypes.create_unicode_buffer(256)
        u.GetClassNameW(h, cls, 256)
        n = u.GetWindowTextLengthW(h)
        b = ctypes.create_unicode_buffer(n + 1)
        u.GetWindowTextW(h, b, n + 1)
        rows.append((int(h), cls.value, b.value))
        return True

    u.EnumChildWindows(hwnd, EnumProc(cb), 0)
    return rows


def find_dialog():
    hits = []

    def cb(h, l):
        if u.IsWindowVisible(h):
            c = ctypes.create_unicode_buffer(256)
            u.GetClassNameW(h, c, 256)
            n = u.GetWindowTextLengthW(h)
            b = ctypes.create_unicode_buffer(n + 1)
            u.GetWindowTextW(h, b, n + 1)
            if c.value == "#32770" and any(x in b.value for x in ("打开", "Open", "选择", "另存")):
                hits.append((int(h), b.value))
        return True

    u.EnumWindows(EnumProc(cb), 0)
    return hits


def main():
    path = sys.argv[1]
    dlgs = find_dialog()
    if not dlgs:
        print("NO DIALOG")
        return 1
    dlg, title = dlgs[0]
    print("dialog %d %r" % (dlg, title))

    rows = _children(dlg)
    edits = [(h, c, t) for h, c, t in rows if c == "Edit"]
    btns = [(h, t) for h, c, t in rows if c == "Button" and ("打开" in t or "Open" in t)]
    print("  edits:", [(h, t[:20]) for h, c, t in edits])
    print("  buttons:", [(h, t) for h, t in btns])
    if not edits or not btns:
        print("MISSING CONTROLS")
        return 2

    edit = edits[0][0]
    btn = btns[0][0]

    u.SetForegroundWindow(dlg)
    time.sleep(0.4)
    u.SendMessageW(edit, WM_SETTEXT, 0, ctypes.c_wchar_p(path))
    time.sleep(0.5)

    u.PostMessageW(btn, BM_CLICK, 0, 0)
    for i in range(12):
        time.sleep(0.4)
        if not u.IsWindow(dlg):
            print("  dialog closed after %.1fs -> file submitted" % (0.4 * (i + 1)))
            return 0
    print("  dialog still open; sending WM_CLOSE")
    u.PostMessageW(dlg, WM_CLOSE, 0, 0)
    return 3


if __name__ == "__main__":
    raise SystemExit(main())
