#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""在 Edge 的平台发布页上传 zip 代码包（真实鼠标 + Win32 消息）。

与 select_file_clean.py 的差异：
  - 直接枚举对话框子控件，用 WM_SETTEXT 写文件名 + BM_CLICK 点“打开”，
    不依赖键盘焦点（WorkBuddy 会不断抢前台，键盘路径不可靠）
  - 支持用 WM_GETTEXT 回读校验写入是否成功
  - 支持多组候选坐标点击，命中上传区后立刻停止

用法:
    python3 tools/upload_zip_to_edge.py <edge_hwnd> <file_path> [x1,y1 x2,y2 ...]
"""
import ctypes
import ctypes.wintypes as wt
import sys
import time

u = ctypes.windll.user32
k = ctypes.windll.kernel32

MOUSE_DOWN, MOUSE_UP = 0x0002, 0x0004
KEYEVENTF_KEYUP = 0x0002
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


def focus(hwnd):
    """置前窗口。WorkBuddy 会不断抢前台，所以先 ShowWindow 还原再置前。"""
    fg = u.GetForegroundWindow()
    cur = k.GetCurrentThreadId()
    tgt = u.GetWindowThreadProcessId(fg, None)
    att = tgt and tgt != cur and u.AttachThreadInput(cur, tgt, True)
    try:
        if u.IsIconic(hwnd):
            u.ShowWindow(hwnd, 9)   # SW_RESTORE
            time.sleep(0.6)
        u.BringWindowToTop(hwnd)
        u.SetForegroundWindow(hwnd)
        u.SetActiveWindow(hwnd)
    finally:
        if att:
            u.AttachThreadInput(cur, tgt, False)
    time.sleep(0.4)


def win_rect(hwnd):
    r = wt.RECT()
    u.GetWindowRect(hwnd, ctypes.byref(r))
    return r.left, r.top, r.right, r.bottom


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
    """枚举子孙控件，返回 (hwnd, class, text)。"""
    out = []

    def cb(h, l):
        c = ctypes.create_unicode_buffer(256)
        u.GetClassNameW(h, c, 256)
        out.append((int(h), c.value, win_text(h)))
        return True

    u.EnumChildWindows(hwnd, EnumProc(cb), 0)
    return out


def pick_file(dlg_hwnd, path):
    """用 WM_SETTEXT 写文件名框 + BM_CLICK 点“打开”。返回方式字符串。"""
    rows = children(dlg_hwnd)
    edit = None
    btn = None
    for h, c, t in rows:
        if c == "Edit" and not t and edit is None:
            edit = h
        if c == "Button" and btn is None and any(x in t for x in ("打开", "Open", "确定", "OK")):
            btn = h
    if not edit:
        # 有些版本文件名框在 ComboBox 里
        for h, c, t in rows:
            if c == "ComboBox" and edit is None:
                for hh, cc, tt in children(h):
                    if cc == "Edit":
                        edit = hh
                        break
    if not edit or not btn:
        print("  控件定位失败: edit=%s btn=%s" % (edit, btn))
        print("  子控件:", [(c, t[:16]) for _, c, t in rows][:15])
        return "no-controls"

    u.SendMessageW(edit, WM_SETTEXT, 0, ctypes.c_wchar_p(path))
    time.sleep(0.25)
    buf = ctypes.create_unicode_buffer(512)
    u.SendMessageW(edit, WM_GETTEXT, 512, buf)
    print("  文件名框回读: %r" % buf.value[:90])
    if path not in buf.value:
        print("  回读不一致，放弃点击")
        return "verify-failed"

    u.PostMessageW(btn, BM_CLICK, 0, 0)
    return "wmsettext+bmclick"


def main():
    edge = int(sys.argv[1])
    path = sys.argv[2]
    coords = []
    for a in sys.argv[3:]:
        if "," in a:
            x, y = a.split(",")
            coords.append((int(x), int(y)))
    if not coords:
        coords = [(943, 400), (943, 370), (943, 430), (900, 400),
                  (1000, 400), (943, 350), (943, 460)]

    # 1) 清理僵尸对话框
    for h, t in dialogs():
        u.PostMessageW(h, WM_CLOSE, 0, 0)
        time.sleep(0.25)
    print("清理遗留对话框:", len(dialogs()))

    # 2) 真实点击上传区（命中即停）
    hit = None
    for x, y in coords:
        focus(edge)
        l, t, r, b = win_rect(edge)
        if l < -1000 or t < -1000:
            print("  窗口仍最小化，跳过 (%d,%d)" % (x, y))
            continue
        u.SetCursorPos(x, y)
        time.sleep(0.18)
        mouse(MOUSE_DOWN); time.sleep(0.06); mouse(MOUSE_UP)
        for _ in range(14):
            time.sleep(0.3)
            ds = dialogs()
            if ds:
                hit = ds[0]
                print("点击 (%d,%d) 命中对话框 %r" % (x, y, hit[1]))
                break
        if hit:
            break
        print("  点击 (%d,%d) 未命中" % (x, y))

    if not hit:
        print("RESULT: no-dialog")
        return 2

    time.sleep(2.0)   # 等内部控件就绪

    how = pick_file(hit[0], path)
    print("  选文件方式:", how)

    # 3) 等对话框关闭
    h = hit[0]
    for i in range(20):
        time.sleep(0.4)
        if not u.IsWindow(h):
            print("RESULT: submitted (对话框已关闭)")
            return 0
    print("RESULT: dialog-still-open")
    return 3


if __name__ == "__main__":
    raise SystemExit(main())
