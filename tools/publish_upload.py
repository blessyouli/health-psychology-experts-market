#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""端到端上传 zip 到 WorkBuddy 开放平台发布页（真实鼠标 + Win32 消息）。

关键点：
  - WorkBuddy 桌面端会不断抢回前台，所以「置前 -> 点击 -> 填文件」必须
    在同一进程内连续完成，中途不留给别的进程插队的机会。
  - CDP 合成事件不算用户手势，Chrome 会拒绝打开文件选择器，
    因此必须用 SendInput 发真实鼠标事件。
  - 文件名框用 WM_SETTEXT 写入并用 WM_GETTEXT 回读校验，
    不依赖键盘焦点。

用法:
    python3 tools/publish_upload.py <edge_hwnd> <file_path> <upload_x> <upload_y>
"""
import ctypes
import ctypes.wintypes as wt
import sys
import time

u = ctypes.windll.user32
k = ctypes.windll.kernel32

MOUSE_DOWN, MOUSE_UP = 0x0002, 0x0004
WM_SETTEXT, WM_GETTEXT, WM_CLOSE, BM_CLICK = 0x000C, 0x000D, 0x0010, 0x00F5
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
    i.union.ki = KI(vk, 0, 0x0002 if up else 0, 0, None)
    _send(i)


def switch_to_publish_tab(edge, max_tabs=15):
    """用 Ctrl+Tab 循环切换标签，直到窗口标题符合发布页特征。

    平台是 SPA，标题始终是「WorkBuddy 开放平台」，无法靠标题区分；
    这里改用「标签页标题出现在地址栏下拉」不可靠，退而求其次：
    只要标题含「开放平台」即认为可用，坐标由外部校准。
    """
    for i in range(max_tabs):
        t = win_text(edge)
        if "开放平台" in t:
            print("  标签切换后标题: %r" % t[:60])
            return True
        key(0x11); key(0x09); key(0x11, up=True)
        time.sleep(0.45)
    return False


def focus(hwnd):
    fg = u.GetForegroundWindow()
    cur = k.GetCurrentThreadId()
    tgt = u.GetWindowThreadProcessId(fg, None)
    att = tgt and tgt != cur and u.AttachThreadInput(cur, tgt, True)
    try:
        if u.IsIconic(hwnd):
            u.ShowWindow(hwnd, 9)
            time.sleep(0.8)
        u.BringWindowToTop(hwnd)
        u.SetForegroundWindow(hwnd)
        u.SetActiveWindow(hwnd)
    finally:
        if att:
            u.AttachThreadInput(cur, tgt, False)
    time.sleep(0.5)


def win_text(h):
    n = u.GetWindowTextLengthW(h)
    b = ctypes.create_unicode_buffer(n + 1)
    u.GetWindowTextW(h, b, n + 1)
    return b.value


def dialogs():
    hits = []

    def cb(h, l):
        if u.IsWindowVisible(h):
            c = ctypes.create_unicode_buffer(256)
            u.GetClassNameW(h, c, 256)
            t = win_text(h)
            if c.value == "#32770" and any(x in t for x in ("打开", "Open", "选择", "另存", "Save")):
                hits.append((int(h), t))
        return True

    u.EnumWindows(EnumProc(cb), 0)
    return hits


def children(hwnd):
    out = []

    def cb(h, l):
        c = ctypes.create_unicode_buffer(256)
        u.GetClassNameW(h, c, 256)
        out.append((int(h), c.value, win_text(h)))
        return True

    u.EnumChildWindows(hwnd, EnumProc(cb), 0)
    return out


def pick_file(dlg, path):
    rows = children(dlg)
    edit = btn = None
    for h, c, t in rows:
        if c == "Edit" and not t and edit is None:
            edit = h
        if c == "Button" and btn is None and any(x in t for x in ("打开", "Open", "确定", "OK")):
            btn = h
    if not edit:
        for h, c, t in rows:
            if c == "ComboBox":
                for hh, cc, tt in children(h):
                    if cc == "Edit":
                        edit = hh
                        break
    if not edit or not btn:
        print("  控件定位失败 edit=%s btn=%s" % (edit, btn))
        print("  子控件:", [(c, t[:14]) for _, c, t in rows][:18])
        return False

    u.SendMessageW(edit, WM_SETTEXT, 0, ctypes.c_wchar_p(path))
    time.sleep(0.3)
    buf = ctypes.create_unicode_buffer(600)
    u.SendMessageW(edit, WM_GETTEXT, 600, buf)
    ok = path in buf.value
    print("  文件名框回读: %s" % (buf.value[:80] if ok else "不一致 %r" % buf.value[:80]))
    if not ok:
        return False
    u.PostMessageW(btn, BM_CLICK, 0, 0)
    return True


def main():
    edge = int(sys.argv[1])
    path = sys.argv[2]
    ux, uy = int(sys.argv[3]), int(sys.argv[4])

    # 1) 清理遗留对话框
    for h, t in dialogs():
        u.PostMessageW(h, WM_CLOSE, 0, 0)
        time.sleep(0.3)
    print("清理遗留对话框:", len(dialogs()))

    # 2) 置前 + 点击上传区
    focus(edge)
    print("edge title:", repr(win_text(edge)[:60]))
    u.SetCursorPos(ux, uy)
    time.sleep(0.25)
    mouse(MOUSE_DOWN); time.sleep(0.08); mouse(MOUSE_UP)

    dlg = None
    for _ in range(25):
        time.sleep(0.3)
        ds = dialogs()
        if ds:
            dlg = ds[0]
            break
    if not dlg:
        print("RESULT: no-dialog")
        return 2
    print("对话框: %r" % dlg[1])
    time.sleep(2.0)

    # 3) 填文件
    if not pick_file(dlg[0], path):
        print("RESULT: pick-failed")
        return 3

    # 4) 等对话框关闭
    h = dlg[0]
    for i in range(20):
        time.sleep(0.4)
        if not u.IsWindow(h):
            print("RESULT: submitted")
            return 0
    print("RESULT: dialog-open")
    return 4


if __name__ == "__main__":
    raise SystemExit(main())
