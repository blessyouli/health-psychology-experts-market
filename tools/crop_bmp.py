#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""裁剪 32bpp top-down BMP 的指定区域并缩放，输出新 BMP。"""
import ctypes
import ctypes.wintypes as wt
import struct
import sys


def load_bmp(path):
    d = open(path, 'rb').read()
    off = struct.unpack_from('<I', d, 10)[0]
    w = struct.unpack_from('<i', d, 18)[0]
    h = struct.unpack_from('<i', d, 22)[0]
    top_down = h < 0
    h = abs(h)
    bpp = struct.unpack_from('<H', d, 28)[0]
    if bpp != 32:
        raise SystemExit("只支持 32bpp, got %d" % bpp)
    px = d[off:off + w * h * 4]
    return w, h, top_down, px


def row_index(y, h, top_down):
    return y if top_down else (h - 1 - y)


def crop_scale(src, dst, x0, y0, cw, ch, scale):
    w, h, td, px = load_bmp(src)
    x0 = max(0, min(x0, w - 1)); y0 = max(0, min(y0, h - 1))
    cw = min(cw, w - x0); ch = min(ch, h - y0)
    ow, oh = cw * scale, ch * scale
    out = bytearray(ow * oh * 4)
    for oy in range(oh):
        sy = y0 + oy // scale
        srow = row_index(sy, h, td) * w * 4
        drow = oy * ow * 4
        for ox in range(ow):
            sx = x0 + ox // scale
            s = srow + sx * 4
            d = drow + ox * 4
            out[d:d + 4] = px[s:s + 4]
    # out 是自上而下的行序；BMP 用正 biHeight 表示自下而上存储，
    # 因此写盘前必须把行序反转一次，否则画面会上下颠倒。
    rows = [bytes(out[y * ow * 4:(y + 1) * ow * 4]) for y in range(oh)]
    payload = b"".join(rows[::-1])
    hdr = struct.pack('<2sIHHI', b'BM', 14 + 40 + len(payload), 0, 0, 14 + 40)
    info = struct.pack('<IiiHHIIiiII', 40, ow, oh, 1, 32, 0, len(payload), 2835, 2835, 0, 0)
    open(dst, 'wb').write(hdr + info + payload)
    print("saved %s  crop=(%d,%d,%dx%d) scale=%d -> %dx%d" % (dst, x0, y0, cw, ch, scale, ow, oh))


if __name__ == "__main__":
    a = sys.argv
    crop_scale(a[1], a[2], int(a[3]), int(a[4]), int(a[5]), int(a[6]), int(a[7]))
