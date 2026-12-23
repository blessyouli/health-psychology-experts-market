#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
压缩专家包头像：512x512 PNG 保持不变，用调色板量化把体积压到 ~100KB 以内。
目的：让整包解压后体积远低于平台 3MB 上限，同时缩短上传耗时（降低超时概率）。

用法:
    python3 tools/shrink_avatars.py <avatars_dir>
"""
import os
import sys
from PIL import Image

MAX_KB = 120          # 每张目标上限
COLORS_TRY = [256, 128, 64, 48, 32]


def shrink_one(path, out_path):
    orig = os.path.getsize(path)
    im = Image.open(path).convert("RGBA")
    if im.size != (512, 512):
        print("  SKIP %s (size %s != 512x512)" % (os.path.basename(path), im.size))
        return None
    # 量化需要 RGB；带 alpha 的头图先合成到白底再量化（头像展示为圆角卡片，白底安全）
    bg = Image.new("RGB", im.size, (255, 255, 255))
    bg.paste(im, mask=im.split()[3])
    best = None
    for colors in COLORS_TRY:
        q = bg.quantize(colors=colors, method=Image.MEDIANCUT, dither=Image.FLOYDSTEINBERG)
        q.save(out_path, "PNG", optimize=True)
        size = os.path.getsize(out_path)
        best = (colors, size, out_path)
        if size <= MAX_KB * 1024:
            break
    colors, size, _ = best
    print("  %-42s %7.1fKB -> %6.1fKB (%d colors)"
          % (os.path.basename(path), orig / 1024, size / 1024, colors))
    return size


def main():
    d = sys.argv[1]
    total_before = total_after = 0
    for fn in sorted(os.listdir(d)):
        if not fn.lower().endswith(".png"):
            continue
        p = os.path.join(d, fn)
        total_before += os.path.getsize(p)
        sz = shrink_one(p, p)
        total_after += sz or os.path.getsize(p)
    print("avatars total: %.2f MB -> %.2f MB" % (total_before / 1048576, total_after / 1048576))


if __name__ == "__main__":
    main()
