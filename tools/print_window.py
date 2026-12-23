#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""用 PrintWindow 把指定窗口截成 BMP（1:1 屏幕像素，便于换算点击坐标）。"""
import ctypes
import ctypes.wintypes as wt
import sys

u = ctypes.windll.user32
g = ctypes.windll.gdi32

PW_RENDERFULLCONTENT = 0x00000002
SRCCOPY = 0x00CC0020


class BITMAPINFOHEADER(ctypes.Structure):
    _fields_ = [("biSize", wt.DWORD), ("biWidth", ctypes.c_long),
                ("biHeight", ctypes.c_long), ("biPlanes", wt.WORD),
                ("biBitCount", wt.WORD), ("biCompression", wt.DWORD),
                ("biSizeImage", wt.DWORD), ("biXPelsPerMeter", ctypes.c_long),
                ("biYPelsPerMeter", ctypes.c_long), ("biClrUsed", wt.DWORD),
                ("biClrImportant", wt.DWORD)]


class BITMAPINFO(ctypes.Structure):
    _fields_ = [("bmiHeader", BITMAPINFOHEADER), ("bmiColors", wt.DWORD * 3)]


def capture(hwnd, out_path):
    r = wt.RECT()
    u.GetWindowRect(hwnd, ctypes.byref(r))
    w, h = r.right - r.left, r.bottom - r.top
    hdc = u.GetWindowDC(hwnd)
    memdc = g.CreateCompatibleDC(hdc)
    bmp = g.CreateCompatibleBitmap(hdc, w, h)
    g.SelectObject(memdc, bmp)
    ok = u.PrintWindow(hwnd, memdc, PW_RENDERFULLCONTENT)
    if not ok:
        g.BitBlt(memdc, 0, 0, w, h, hdc, 0, 0, SRCCOPY)

    bi = BITMAPINFO()
    bi.bmiHeader.biSize = ctypes.sizeof(BITMAPINFOHEADER)
    bi.bmiHeader.biWidth = w
    bi.bmiHeader.biHeight = -h          # 负数 = 自上而下
    bi.bmiHeader.biPlanes = 1
    bi.bmiHeader.biBitCount = 32
    bi.bmiHeader.biCompression = 0       # BI_RGB

    buf = ctypes.create_string_buffer(w * h * 4)
    got = g.GetDIBits(memdc, bmp, 0, h, buf, ctypes.byref(bi), 0)
    if got == 0:
        raise SystemExit("GetDIBits failed")

    # 手写文件头：ctypes 结构体会按 4 字节对齐，bfType 后会多出 2 字节 padding
    import struct
    hdr = struct.pack('<2sIHHI', b'BM', 14 + 40 + len(buf), 0, 0, 54)
    info = struct.pack('<IiiHHIIiiII', 40, w, -h, 1, 32, 0, len(buf),
                       2835, 2835, 0, 0)
    with open(out_path, "wb") as f:
        f.write(hdr)
        f.write(info)
        f.write(buf)

    g.DeleteObject(bmp)
    g.DeleteDC(memdc)
    u.ReleaseDC(hwnd, hdc)
    print("saved %s  (%dx%d, window at %d,%d)" % (out_path, w, h, r.left, r.top))


if __name__ == "__main__":
    capture(int(sys.argv[1]), sys.argv[2])
