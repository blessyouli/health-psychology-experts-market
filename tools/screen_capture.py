#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""抓取屏幕（或指定窗口区域）并存为 BMP。

注意：GetDIBits 传 biHeight=-height 时返回的已是自上而下的行序，
     不要再翻转，否则画面会上下颠倒。
用法: python3 tools/screen_capture.py <out.bmp> [x y w h]
"""
import ctypes
import ctypes.wintypes as wt
import struct
import sys
import time

u = ctypes.windll.user32
g = ctypes.windll.gdi32


class BIH(ctypes.Structure):
    _fields_ = [("biSize", wt.DWORD), ("biWidth", ctypes.c_long), ("biHeight", ctypes.c_long),
                ("biPlanes", wt.WORD), ("biBitCount", wt.WORD), ("biCompression", wt.DWORD),
                ("biSizeImage", wt.DWORD), ("biX", ctypes.c_long), ("biY", ctypes.c_long),
                ("biClrUsed", wt.DWORD), ("biClrImportant", wt.DWORD)]


def grab(x, y, w, h):
    hdc = u.GetDC(0)
    memdc = g.CreateCompatibleDC(hdc)
    bmp = g.CreateCompatibleBitmap(hdc, w, h)
    g.SelectObject(memdc, bmp)
    g.BitBlt(memdc, 0, 0, w, h, hdc, x, y, 0x00CC0020)
    buf = ctypes.create_string_buffer(w * h * 4)
    bi = BIH()
    bi.biSize = ctypes.sizeof(BIH)
    bi.biWidth = w
    bi.biHeight = -h          # 自上而下
    bi.biPlanes = 1
    bi.biBitCount = 32
    bi.biCompression = 0
    g.GetDIBits(memdc, bmp, 0, h, buf, ctypes.byref(bi), 0)
    g.DeleteObject(bmp)
    g.DeleteDC(memdc)
    u.ReleaseDC(0, hdc)
    return bytes(buf)


def save(path, data, w, h):
    # GetDIBits 用 biHeight=-h 返回的行序已经是自上而下；
    # BMP 用正 biHeight 存储（自下而上），因此写盘时反转一次行序。
    rows = [data[y * w * 4:(y + 1) * w * 4] for y in range(h)]
    out = b"".join(rows[::-1])
    hdr = b"BM" + struct.pack("<IHHI", 14 + 40 + len(out), 0, 0, 54)
    info = struct.pack("<IiiHHIIiiII", 40, w, h, 1, 32, 0, len(out), 2835, 2835, 0, 0)
    with open(path, "wb") as f:
        f.write(hdr + info + out)


if __name__ == "__main__":
    out = sys.argv[1]
    if len(sys.argv) >= 6:
        x, y, w, h = (int(v) for v in sys.argv[2:6])
    else:
        x, y = 0, 0
        w, h = u.GetSystemMetrics(0), u.GetSystemMetrics(1)
    d = grab(x, y, w, h)
    save(out, d, w, h)
    print("saved %s  %dx%d at (%d,%d)" % (out, w, h, x, y))
