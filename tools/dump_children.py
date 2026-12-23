#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""枚举指定顶层窗口的子控件（含文本），用于点击原生对话框按钮。"""
import ctypes
import ctypes.wintypes as wt
import sys

u = ctypes.windll.user32
EnumProc = ctypes.WINFUNCTYPE(ctypes.c_bool, wt.HWND, wt.LPARAM)


def _text(h):
    n = u.GetWindowTextLengthW(h)
    if n <= 0:
        return ""
    b = ctypes.create_unicode_buffer(n + 1)
    u.GetWindowTextW(h, b, n + 1)
    return b.value


def _cls(h):
    b = ctypes.create_unicode_buffer(256)
    u.GetClassNameW(h, b, 256)
    return b.value


def dump(hwnd, depth=0):
    rows = []

    def cb(h, l):
        rows.append((int(h), _cls(h), _text(h), bool(u.IsWindowVisible(h))))
        return True

    u.EnumChildWindows(hwnd, EnumProc(cb), 0)
    for h, c, t, v in rows:
        print("  %s%-10s vis=%-5s %-22s %r" % ("  " * depth, h, v, c[:22], t[:60]))
    return rows


if __name__ == "__main__":
    hwnd = int(sys.argv[1])
    print("target:", hwnd, repr(_text(hwnd)), _cls(hwnd))
    dump(hwnd)
