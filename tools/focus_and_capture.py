#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把指定窗口切到前台（跨进程需 AttachThreadInput 技巧），可选抓取屏幕。"""
import ctypes
import ctypes.wintypes as wt
import struct
import sys
import time

u = ctypes.windll.user32
g = ctypes.windll.gdi32
k = ctypes.windll.kernel32

SW_RESTORE = 9
SRCCOPY = 0x00CC0020


def set_foreground(hwnd):
    fg = u.GetForegroundWindow()
    cur_tid = k.GetCurrentThreadId()
    fg_tid = u.GetWindowThreadProcessId(fg, None)
    attached = False
    if fg_tid and fg_tid != cur_tid:
        attached = bool(u.AttachThreadInput(cur_tid, fg_tid, True))
    try:
        if u.IsIconic(hwnd):
            u.ShowWindow(hwnd, SW_RESTORE)
        u.BringWindowToTop(hwnd)
        u.SetForegroundWindow(hwnd)
        u.SetActiveWindow(hwnd)
    finally:
        if attached:
            u.AttachThreadInput(cur_tid, fg_tid, False)
    time.sleep(0.4)
    return u.GetForegroundWindow() == hwnd


def capture_screen(path, region=None):
    """抓取整屏（或指定区域）写 BMP（top-down，方向正确）。"""
    sw = u.GetSystemMetrics(0)
    sh = u.GetSystemMetrics(1)
    x0, y0, x1, y1 = region or (0, 0, sw, sh)
    w, h = x1 - x0, y1 - y0
    hdc = u.GetDC(0)
    memdc = g.CreateCompatibleDC(hdc)
    bmp = g.CreateCompatibleBitmap(hdc, w, h)
    g.SelectObject(memdc, bmp)
    g.BitBlt(memdc, 0, 0, w, h, hdc, x0, y0, SRCCOPY)

    buf = ctypes.create_string_buffer(w * h * 4)
    class BIH(ctypes.Structure):
        _fields_ = [("biSize", wt.DWORD), ("biWidth", ctypes.c_long),
                    ("biHeight", ctypes.c_long), ("biPlanes", wt.WORD),
                    ("biBitCount", wt.WORD), ("biCompression", wt.DWORD),
                    ("biSizeImage", wt.DWORD), ("biXPelsPerMeter", ctypes.c_long),
                    ("biYPelsPerMeter", ctypes.c_long), ("biClrUsed", wt.DWORD),
                    ("biClrImportant", wt.DWORD)]

    bi = BIH()
    bi.biSize = ctypes.sizeof(BIH)
    bi.biWidth = w
    bi.biHeight = -h          # top-down
    bi.biPlanes = 1
    bi.biBitCount = 32
    bi.biCompression = 0
    got = g.GetDIBits(memdc, bmp, 0, h, buf, ctypes.byref(bi), 0)
    if not got:
        raise SystemExit("GetDIBits failed")

    hdr = struct.pack('<2sIHHI', b'BM', 14 + 40 + len(buf), 0, 0, 54)
    info = struct.pack('<IiiHHIIiiII', 40, w, -h, 1, 32, 0, len(buf), 2835, 2835, 0, 0)
    open(path, 'wb').write(hdr + info + bytes(buf))
    g.DeleteObject(bmp); g.DeleteDC(memdc); u.ReleaseDC(0, hdc)
    print("saved %s (%dx%d) region=%s" % (path, w, h, (x0, y0, x1, y1)))
    return w, h


if __name__ == "__main__":
    hwnd = int(sys.argv[1])
    ok = set_foreground(hwnd)
    print("set_foreground(%d) -> %s" % (hwnd, ok))
    _b = ctypes.create_unicode_buffer(256)
    u.GetWindowTextW(u.GetForegroundWindow(), _b, 256)
    print("now foreground:", _b.value[:80])
    time.sleep(0.8)
    capture_screen(sys.argv[2])
