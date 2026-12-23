#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
原子化完成：在 Edge 窗口里定位发布页标签 -> 真实点击上传区 -> 等待原生文件对话框
-> 用 SendInput 敲入 zip 路径并回车。

为什么要真实点击：CDP 合成的鼠标事件不算 user activation，Chrome 会直接拒绝
打开 file input 的选择器；只有 OS 级真实点击才会弹窗。

用法:
    python3 tools/inject_and_upload.py <edge_hwnd> <zip_path>
"""
import ctypes
import ctypes.wintypes as wt
import sys
import time

u = ctypes.windll.user32
k = ctypes.windll.kernel32

MOUSEEVENTF_MOVE = 0x0001
MOUSEEVENTF_LEFTDOWN = 0x0002
MOUSEEVENTF_LEFTUP = 0x0004
KEYEVENTF_KEYUP = 0x0002
KEYEVENTF_UNICODE = 0x0004
VK_CONTROL = 0x11
VK_TAB = 0x09
VK_RETURN = 0x0D
SW_RESTORE = 9


class MOUSEINPUT(ctypes.Structure):
    _fields_ = [("dx", ctypes.c_long), ("dy", ctypes.c_long),
                ("mouseData", wt.DWORD), ("dwFlags", wt.DWORD),
                ("time", wt.DWORD), ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong))]


class KEYBDINPUT(ctypes.Structure):
    _fields_ = [("wVk", wt.WORD), ("wScan", wt.WORD), ("dwFlags", wt.DWORD),
                ("time", wt.DWORD), ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong))]


class INPUT_UNION(ctypes.Union):
    _fields_ = [("mi", MOUSEINPUT), ("ki", KEYBDINPUT), ("pad", ctypes.c_byte * 32)]


class INPUT(ctypes.Structure):
    _fields_ = [("type", wt.DWORD), ("union", INPUT_UNION)]


def _send(inp):
    u.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))


def mouse(flags, x=0, y=0):
    i = INPUT(); i.type = 0
    i.union.mi = MOUSEINPUT(x, y, 0, flags, 0, None)
    _send(i)


def key(vk, up=False):
    i = INPUT(); i.type = 1
    i.union.ki = KEYBDINPUT(vk, 0, KEYEVENTF_KEYUP if up else 0, 0, None)
    _send(i)


def type_text(s):
    for ch in s:
        for fl in (KEYEVENTF_UNICODE, KEYEVENTF_UNICODE | KEYEVENTF_KEYUP):
            i = INPUT(); i.type = 1
            i.union.ki = KEYBDINPUT(0, ord(ch), fl, 0, None)
            _send(i)


def win_text(h):
    n = u.GetWindowTextLengthW(h)
    if n <= 0:
        return ""
    b = ctypes.create_unicode_buffer(n + 1)
    u.GetWindowTextW(h, b, n + 1)
    return b.value


def focus(hwnd):
    fg = u.GetForegroundWindow()
    cur = k.GetCurrentThreadId()
    tgt = u.GetWindowThreadProcessId(fg, None)
    att = False
    if tgt and tgt != cur:
        att = bool(u.AttachThreadInput(cur, tgt, True))
    try:
        if u.IsIconic(hwnd):
            u.ShowWindow(hwnd, SW_RESTORE)
        u.BringWindowToTop(hwnd)
        u.SetForegroundWindow(hwnd)
        u.SetActiveWindow(hwnd)
    finally:
        if att:
            u.AttachThreadInput(cur, tgt, False)
    time.sleep(0.35)


EnumProc = ctypes.WINFUNCTYPE(ctypes.c_bool, wt.HWND, wt.LPARAM)
WM_SETTEXT = 0x000C
BM_CLICK = 0x00F5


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


def close_all_dialogs():
    """关掉所有残留的文件对话框，避免后续点击落到对话框上。"""
    n = 0
    for h, t in find_file_dialog():
        u.PostMessageW(h, WM_CLOSE, 0, 0)
        n += 1
        time.sleep(0.2)
    if n:
        print("  closed %d stale dialog(s)" % n)
    return n


def pick_file(dlg_hwnd, path):
    """在原生文件对话框里填入文件名并确认。

    优先用真实键盘输入（等价人工操作），读回校验；失败再退回 WM_SETTEXT + BM_CLICK。
    """
    rows = _children(dlg_hwnd)
    edit = next((h for h, c, t in rows if c == "Edit" and not t), None)
    btn = next((h for h, c, t in rows if c == "Button" and ("打开" in t or "Open" in t)), None)
    if not edit:
        u.SetForegroundWindow(dlg_hwnd)
        time.sleep(0.3)
        type_text(path)
        time.sleep(0.3)
        key(VK_RETURN)
        return "keyboard-only"

    u.SetForegroundWindow(dlg_hwnd)
    time.sleep(0.3)
    u.SetFocus(edit)

    # 真实键盘输入
    type_text(path)
    time.sleep(0.4)
    buf = ctypes.create_unicode_buffer(600)
    u.GetWindowTextW(edit, buf, 600)
    got = buf.value
    if got.strip() != path:
        # 键盘输入没生效，改用消息
        u.SendMessageW(edit, WM_SETTEXT, 0, ctypes.c_wchar_p(path))
        time.sleep(0.3)
        u.GetWindowTextW(edit, buf, 600)
        got = buf.value
        method = "wmsettext"
    else:
        method = "keyboard"

    print("  edit holds: %r" % got[:70])
    time.sleep(0.2)
    key(VK_RETURN)
    time.sleep(0.8)
    if u.IsWindow(dlg_hwnd) and btn:
        print("  dialog still open, trying BM_CLICK")
        u.PostMessageW(btn, BM_CLICK, 0, 0)
    return method


def find_file_dialog():
    hits = []

    def cb(h, l):
        if u.IsWindowVisible(h):
            n = u.GetWindowTextLengthW(h)
            b = ctypes.create_unicode_buffer(n + 1)
            u.GetWindowTextW(h, b, n + 1)
            t = b.value
            c = ctypes.create_unicode_buffer(256)
            u.GetClassNameW(h, c, 256)
            if c.value == "#32770" and any(x in t for x in ("打开", "Open", "选择", "另存", "Save")):
                hits.append((int(h), t))
        return True

    u.EnumWindows(EnumProc(cb), 0)
    return hits


def ensure_publish_tab(hwnd, keyword="开放平台", max_tabs=12):
    """用 Ctrl+Tab 循环切换，直到窗口标题出现目标关键字。"""
    for i in range(max_tabs):
        t = win_text(hwnd)
        if keyword in t:
            print("  tab ok: %r" % t[:70])
            return True
        key(VK_CONTROL, up=False)
        key(VK_TAB)
        key(VK_CONTROL, up=True)
        time.sleep(0.45)
    print("  tab not found, last=%r" % win_text(hwnd)[:70])
    return False


def main():
    hwnd = int(sys.argv[1])
    zip_path = sys.argv[2]
    # 可选：额外候选坐标（屏幕像素）
    extra = []
    for a in sys.argv[3:]:
        x, y = a.split(",")
        extra.append((int(x), int(y)))

    print("focus edge %d" % hwnd)
    focus(hwnd)
    print("  fg=%r" % win_text(u.GetForegroundWindow())[:70])

    ensure_publish_tab(hwnd)
    close_all_dialogs()

    # 上传区文字在视口 (943,399)，屏幕换算 x*1.152 / y*1.178
    candidates = [(1086, 470)] + extra

    hit = None
    for x, y in candidates:
        focus(hwnd)
        close_all_dialogs()
        u.SetCursorPos(int(x), int(y))
        time.sleep(0.15)
        mouse(MOUSEEVENTF_LEFTDOWN)
        time.sleep(0.06)
        mouse(MOUSEEVENTF_LEFTUP)
        # 对话框弹出有延迟，轮询等待
        for _ in range(16):
            time.sleep(0.3)
            d = find_file_dialog()
            if d:
                hit = d
                break
        print("  click (%d,%d) -> %s" % (x, y, hit if hit else "miss"))
        if hit:
            break

    if not hit:
        print("RESULT: no file dialog")
        return 1

    h = hit[0][0]
    print("dialog %r, waiting for init..." % hit[0][1])
    time.sleep(2.5)          # 等对话框内部控件完全创建
    how = pick_file(h, zip_path)
    print("  selected via %s" % how)
    for _ in range(15):
        time.sleep(0.4)
        if not u.IsWindow(h):
            print("RESULT: file submitted, dialog closed")
            return 0
    print("RESULT: dialog did not close")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
