#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
干净的单次文件选择流程：
  清理僵尸对话框 -> 真实点击上传区 -> 等对话框 -> Alt+N 聚焦“文件名”框
  -> 真实键盘输入完整路径 -> 回车 -> 验证对话框关闭。

端到端校验以“对话框关闭 + 页面出现文件名”为准。
用法:
    python3 tools/select_file_clean.py <edge_hwnd> <x> <y> <file_path>
"""
import ctypes
import ctypes.wintypes as wt
import sys
import time

u = ctypes.windll.user32
k = ctypes.windll.kernel32

MOUSE_DOWN, MOUSE_UP = 0x0002, 0x0004
KEYEVENTF_KEYUP = 0x0002
KEYEVENTF_UNICODE = 0x0004
VK_MENU, VK_N, VK_RETURN = 0x12, 0x4E, 0x0D
EnumProc = ctypes.WINFUNCTYPE(ctypes.c_bool, wt.HWND, wt.LPARAM)


class MI(ctypes.Structure):
    _fields_ = [("dx", ctypes.c_long), ("dy", ctypes.c_long),
                ("mouseData", wt.DWORD), ("dwFlags", wt.DWORD),
                ("time", wt.DWORD), ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong))]


class KI(ctypes.Structure):
    _fields_ = [("wVk", wt.WORD), ("wScan", wt.WORD), ("dwFlags", wt.DWORD),
                ("time", wt.DWORD), ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong))]


class IU(ctypes.Union):
    _fields_ = [("mi", MI), ("ki", KI), ("pad", ctypes.c_byte * 32)]


class IN(ctypes.Structure):
    _fields_ = [("type", wt.DWORD), ("union", IU)]


def _send(i):
    u.SendInput(1, ctypes.byref(i), ctypes.sizeof(IN))


def mouse(flags):
    i = IN(); i.type = 0
    i.union.mi = MI(0, 0, 0, flags, 0, None)
    _send(i)


def key(vk, up=False):
    i = IN(); i.type = 1
    i.union.ki = KI(vk, 0, KEYEVENTF_KEYUP if up else 0, 0, None)
    _send(i)


def type_text(s):
    for ch in s:
        for fl in (KEYEVENTF_UNICODE, KEYEVENTF_UNICODE | KEYEVENTF_KEYUP):
            i = IN(); i.type = 1
            i.union.ki = KI(0, ord(ch), fl, 0, None)
            _send(i)


def focus(hwnd):
    fg = u.GetForegroundWindow()
    cur = k.GetCurrentThreadId()
    tgt = u.GetWindowThreadProcessId(fg, None)
    att = tgt and tgt != cur and u.AttachThreadInput(cur, tgt, True)
    try:
        u.BringWindowToTop(hwnd)
        u.SetForegroundWindow(hwnd)
        u.SetActiveWindow(hwnd)
    finally:
        if att:
            u.AttachThreadInput(cur, tgt, False)
    time.sleep(0.4)


def dialogs():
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
    edge, x, y = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    path = sys.argv[4]

    # 1) 清理所有僵尸对话框
    for h, t in dialogs():
        u.PostMessageW(h, 0x0010, 0, 0)   # WM_CLOSE
        time.sleep(0.25)
    print("cleared dialogs:", len(dialogs()))

    # 2) 切到发布页标签
    focus(edge)
    for i in range(12):
        n = ctypes.create_unicode_buffer(256)
        u.GetWindowTextW(edge, n, 256)
        if "开放平台" in n.value:
            break
        key(0x11); key(0x09); key(0x11, up=True)
        time.sleep(0.45)
    n = ctypes.create_unicode_buffer(256)
    u.GetWindowTextW(edge, n, 256)
    print("edge title:", repr(n.value[:60]))
    if "开放平台" not in n.value:
        print("NOT on publish tab")
        return 1

    # 3) 真实点击上传区
    focus(edge)
    u.SetCursorPos(x, y)
    time.sleep(0.2)
    mouse(MOUSE_DOWN); time.sleep(0.06); mouse(MOUSE_UP)

    dlg = None
    for _ in range(20):
        time.sleep(0.3)
        ds = dialogs()
        if ds:
            dlg = ds[0]
            break
    if not dlg:
        print("no dialog appeared")
        return 2
    print("dialog:", dlg)
    time.sleep(2.0)   # 等内部控件就绪

    # 4) Alt+N 聚焦“文件名”编辑框 -> 输入路径 -> 回车
    #    注意：WorkBuddy 会不断抢回前台，必须确认对话框真的在前台再输入，
    #    并做多轮重试。
    h = dlg[0]
    for attempt in range(4):
        u.SetForegroundWindow(h)
        time.sleep(0.35)
        fg = u.GetForegroundWindow()
        fb = ctypes.create_unicode_buffer(256)
        u.GetWindowTextW(fg, fb, 256)
        print("  attempt %d: fg=%d %r" % (attempt + 1, fg, fb.value[:40]))
        if fg != h:
            # 用 Alt hack 强制前台
            key(VK_MENU)
            u.SetForegroundWindow(h)
            key(VK_MENU, up=True)
            time.sleep(0.35)
            fg = u.GetForegroundWindow()
            print("    after alt-hack fg=%d" % fg)
            if fg != h:
                continue

        key(VK_MENU); key(VK_N); key(VK_MENU, up=True)
        time.sleep(0.3)
        key(0x11); key(0x41); key(0x11, up=True)   # Ctrl+A 清空
        time.sleep(0.12)
        type_text(path)
        time.sleep(0.45)
        key(VK_RETURN)
        time.sleep(1.2)
        if not u.IsWindow(h):
            print("dialog closed on attempt %d -> submitted" % (attempt + 1))
            return 0

    print("dialog still open after retries")
    return 3


if __name__ == "__main__":
    raise SystemExit(main())
