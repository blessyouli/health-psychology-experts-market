#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""在系统文件对话框中选文件（新式 Shell 对话框）。

为什么不用 WM_SETTEXT：新版 Windows 文件对话框的「文件名」框由 Shell 内部
托管，程序化设置文本不会真正生效（回读会被规范化甚至丢弃）。
可靠做法是「剪贴板 + 真实 Ctrl+V」。

流程：
  1. 定位真正的文件对话框（窗口类 #32770 且含「打开(&O)」按钮）
  2. 按几何位置锁定「文件名(&N):」标签右侧的 Edit 框
  3. 剪贴板写入绝对路径 -> 聚焦该框 -> Ctrl+V -> 回读校验
  4. 校验通过才回车提交

用法: python3 tools/pick_file_by_clipboard.py <file_path>
"""
import ctypes
import ctypes.wintypes as wt
import time

u = ctypes.windll.user32
k = ctypes.windll.kernel32

k.GlobalAlloc.restype = ctypes.c_void_p
k.GlobalAlloc.argtypes = [ctypes.c_uint, ctypes.c_size_t]
k.GlobalLock.restype = ctypes.c_void_p
k.GlobalLock.argtypes = [ctypes.c_void_p]
k.GlobalUnlock.argtypes = [ctypes.c_void_p]
k.GlobalUnlock.restype = ctypes.c_bool
u.SetClipboardData.argtypes = [ctypes.c_uint, ctypes.c_void_p]
u.SetClipboardData.restype = ctypes.c_void_p
u.GetClipboardData.argtypes = [ctypes.c_uint]
u.GetClipboardData.restype = ctypes.c_void_p

CF_UNICODETEXT = 13
WM_GETTEXT, WM_CLOSE, BM_CLICK = 0x000D, 0x0010, 0x00F5
KEYEVENTF_KEYUP = 0x0002
VK_CONTROL, VK_V, VK_RETURN = 0x11, 0x56, 0x0D
EnumProc = ctypes.WINFUNCTYPE(ctypes.c_bool, wt.HWND, wt.LPARAM)


class KI(ctypes.Structure):
    _fields_ = [("wVk", wt.WORD), ("wScan", wt.WORD), ("dwFlags", wt.DWORD),
                ("time", wt.DWORD), ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong))]


class IU(ctypes.Union):
    _fields_ = [("ki", KI), ("pad", ctypes.c_byte * 32)]


class IN(ctypes.Structure):
    _fields_ = [("type", wt.DWORD), ("union", IU)]


def _send(i):
    u.SendInput(1, ctypes.byref(i), ctypes.sizeof(IN))


def key(vk, up=False):
    i = IN(); i.type = 1
    i.union.ki = KI(vk, 0, KEYEVENTF_KEYUP if up else 0, 0, None)
    _send(i)


def wtext(h):
    n = u.GetWindowTextLengthW(h)
    b = ctypes.create_unicode_buffer(n + 1)
    u.GetWindowTextW(h, b, n + 1)
    return b.value


def cls(h):
    c = ctypes.create_unicode_buffer(256)
    u.GetClassNameW(h, c, 256)
    return c.value


def set_clipboard(text):
    if not u.OpenClipboard(None):
        return False
    try:
        u.EmptyClipboard()
        data = (text + "\0").encode("utf-16-le")
        gm = k.GlobalAlloc(0x0002, len(data))
        ptr = k.GlobalLock(gm)
        ctypes.memmove(ptr, data, len(data))
        k.GlobalUnlock(gm)
        return bool(u.SetClipboardData(CF_UNICODETEXT, gm))
    finally:
        u.CloseClipboard()


def child_rows(hwnd):
    rows = []

    def cb(h, l):
        r = wt.RECT()
        u.GetWindowRect(h, ctypes.byref(r))
        rows.append((int(h), cls(h), wtext(h), r.left, r.top))
        return True

    u.EnumChildWindows(hwnd, EnumProc(cb), 0)
    return rows


def find_file_dialog():
    """返回 (dlg_hwnd, filename_edit_hwnd, open_button_hwnd)。"""
    found = []

    def cb(h, l):
        if not u.IsWindowVisible(h) or cls(h) != "#32770":
            return True
        if not any(x in wtext(h) for x in ("打开", "Open", "选择", "另存")):
            return True
        rows = child_rows(h)
        btn = next((r[0] for r in rows if r[1] == "Button" and
                    any(x in r[2] for x in ("打开", "Open"))), None)
        if not btn:
            return True
        label = next((r for r in rows if r[2].startswith("文件名")), None)
        edits = [r for r in rows if r[1] == "Edit"]
        edit = None
        if label:
            lx, ly = label[3], label[4]
            cand = [e for e in edits if e[4] > ly - 25 and e[3] >= lx]
            if cand:
                edit = min(cand, key=lambda e: (e[4] - ly) ** 2 + (e[3] - lx) ** 2)[0]
        found.append((int(h), edit, btn, len(rows)))
        return True

    u.EnumWindows(EnumProc(cb), 0)
    if not found:
        return None
    # 取控件最多的那个（最像真正的文件对话框）
    found.sort(key=lambda t: -t[3])
    return found[0]


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else None
    if not path:
        raise SystemExit("用法: python3 tools/pick_file_by_clipboard.py <file_path>")
    path = path.rstrip('"')

    fd = find_file_dialog()
    if not fd:
        print("RESULT: no-file-dialog")
        return 2
    dlg, edit, btn, n = fd
    print("文件对话框 %d (控件 %d)" % (dlg, n))
    if not edit:
        print("RESULT: no-edit-box")
        return 3

    print("剪贴板写入:", set_clipboard(path))

    # 置前对话框并聚焦文件名框
    fg = u.GetForegroundWindow()
    cur = k.GetCurrentThreadId()
    tgt = u.GetWindowThreadProcessId(fg, None)
    att = tgt and tgt != cur and u.AttachThreadInput(cur, tgt, True)
    try:
        u.SetForegroundWindow(dlg)
    finally:
        if att:
            u.AttachThreadInput(cur, tgt, False)
    time.sleep(0.5)
    u.SetFocus(edit)
    time.sleep(0.3)

    key(VK_CONTROL); key(VK_V); key(VK_CONTROL, up=True)
    time.sleep(1.0)

    buf = ctypes.create_unicode_buffer(600)
    u.SendMessageW(edit, WM_GETTEXT, 600, buf)
    got = buf.value
    print("粘贴后回读: %r" % got[:90])
    norm = path.replace("\\", "/")
    if got.replace("\\", "/") != norm and norm not in got.replace("\\", "/"):
        print("RESULT: paste-failed")
        return 4

    key(VK_RETURN)
    time.sleep(3.0)
    alive = bool(u.IsWindow(dlg))
    print("RESULT: %s" % ("submitted" if not alive else "dialog-open"))
    return 0 if not alive else 5


if __name__ == "__main__":
    import sys
    raise SystemExit(main())
