#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""枚举所有顶层窗口（含不可见），用于定位原生文件对话框。"""
import ctypes
import ctypes.wintypes as wt

u = ctypes.windll.user32
EnumWindowsProc = ctypes.WINFUNCTYPE(ctypes.c_bool, wt.HWND, wt.LPARAM)

results = []


def _text(hwnd):
    n = u.GetWindowTextLengthW(hwnd)
    if n <= 0:
        return ""
    b = ctypes.create_unicode_buffer(n + 1)
    u.GetWindowTextW(hwnd, b, n + 1)
    return b.value


def _cls(hwnd):
    b = ctypes.create_unicode_buffer(256)
    u.GetClassNameW(hwnd, b, 256)
    return b.value


def cb(hwnd, lparam):
    title = _text(hwnd)
    cls = _cls(hwnd)
    vis = bool(u.IsWindowVisible(hwnd))
    if title or cls in ("#32770",):
        results.append((int(hwnd), vis, cls, title))
    return True


u.EnumWindows(EnumWindowsProc(cb), 0)

print("== 顶层窗口 ==")
for hwnd, vis, cls, title in results:
    if vis:
        print("  VISIBLE  %-10s %-28s %r" % (hwnd, cls[:28], title[:60]))
print()
print("== 含对话框类(#32770) ==")
for hwnd, vis, cls, title in results:
    if cls == "#32770":
        print("  %-10s vis=%-5s %r" % (hwnd, vis, title[:60]))
print()
fg = u.GetForegroundWindow()
print("foreground hwnd:", fg, repr(_text(fg)))
