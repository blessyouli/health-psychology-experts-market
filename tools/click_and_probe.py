#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
在指定屏幕坐标做真实鼠标点击（SendInput，真实用户手势），
并检测是否弹出了原生文件选择对话框。

用法:
    python3 tools/click_and_probe.py "x1,y1" "x2,y2" ...
"""
import ctypes
import ctypes.wintypes as wt
import sys
import time

u = ctypes.windll.user32
INPUT_MOUSE = 0
MOUSEEVENTF_MOVE = 0x0001
MOUSEEVENTF_LEFTDOWN = 0x0002
MOUSEEVENTF_LEFTUP = 0x0004
MOUSEEVENTF_ABSOLUTE = 0x8000


class MOUSEINPUT(ctypes.Structure):
    _fields_ = [("dx", ctypes.c_long), ("dy", ctypes.c_long),
                ("mouseData", wt.DWORD), ("dwFlags", wt.DWORD),
                ("time", wt.DWORD), ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong))]


class INPUT_UNION(ctypes.Union):
    _fields_ = [("mi", MOUSEINPUT), ("pad", ctypes.c_byte * 32)]


class INPUT(ctypes.Structure):
    _fields_ = [("type", wt.DWORD), ("union", INPUT_UNION)]


def _mouse(flags, x=0, y=0):
    inp = INPUT()
    inp.type = INPUT_MOUSE
    inp.union.mi = MOUSEINPUT(x, y, 0, flags, 0, None)
    u.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))


def real_click(x, y):
    u.SetCursorPos(int(x), int(y))
    time.sleep(0.15)
    _mouse(MOUSEEVENTF_LEFTDOWN)
    time.sleep(0.06)
    _mouse(MOUSEEVENTF_LEFTUP)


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


EnumProc = ctypes.WINFUNCTYPE(ctypes.c_bool, wt.HWND, wt.LPARAM)


def find_dialog():
    """找可见的原生文件对话框（#32770 或标题含打开/Open）。"""
    found = []

    def cb(h, l):
        if u.IsWindowVisible(h):
            c, t = _cls(h), _text(h)
            if c == "#32770" and any(k in t for k in ("打开", "Open", "选择", "另存")):
                found.append((int(h), t))
        return True

    u.EnumWindows(EnumProc(cb), 0)
    return found


def main():
    coords = []
    for a in sys.argv[1:]:
        x, y = a.split(",")
        coords.append((int(x), int(y)))
    for x, y in coords:
        real_click(x, y)
        time.sleep(1.2)
        dlg = find_dialog()
        if dlg:
            print("HIT at (%d,%d) -> dialog %s" % (x, y, dlg))
            return 0
        print("miss at (%d,%d)" % (x, y))
    print("no dialog found")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
