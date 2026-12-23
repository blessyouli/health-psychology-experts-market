#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
向当前前台窗口注入按键（Win32 SendInput + KEYEVENTF_UNICODE）。

用途：浏览器原生文件选择对话框弹出后，用它直接敲入完整文件路径并回车，
      从而绕过"无法操作原生文件对话框"的限制，实现无人值守上传。

用法:
    python3 tools/type_to_foreground.py "C:\\path\\to\\file.zip" [--enter] [--delay 1.0]
"""
import ctypes
import sys
import time
from ctypes import wintypes

user32 = ctypes.windll.user32

INPUT_KEYBOARD = 1
KEYEVENTF_UNICODE = 0x0004
KEYEVENTF_KEYUP = 0x0002
VK_RETURN = 0x0D


class KEYBDINPUT(ctypes.Structure):
    _fields_ = [("wVk", wintypes.WORD),
                ("wScan", wintypes.WORD),
                ("dwFlags", wintypes.DWORD),
                ("time", wintypes.DWORD),
                ("dwExtraInfo", ctypes.POINTER(ctypes.c_ulong))]


class INPUT_UNION(ctypes.Union):
    _fields_ = [("ki", KEYBDINPUT), ("pad", ctypes.c_byte * 24)]


class INPUT(ctypes.Structure):
    _fields_ = [("type", wintypes.DWORD),
                ("union", INPUT_UNION)]


def _send(text):
    """逐字符发送 Unicode 文本（不受键盘布局影响）。"""
    for ch in text:
        for flags in (KEYEVENTF_UNICODE, KEYEVENTF_UNICODE | KEYEVENTF_KEYUP):
            inp = INPUT()
            inp.type = INPUT_KEYBOARD
            inp.union.ki = KEYBDINPUT(0, ord(ch), flags, 0, None)
            user32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))


def _tap(vk):
    """发送一次普通按键（如回车）。"""
    for flags in (0, KEYEVENTF_KEYUP):
        inp = INPUT()
        inp.type = INPUT_KEYBOARD
        inp.union.ki = KEYBDINPUT(vk, 0, flags, 0, None)
        user32.SendInput(1, ctypes.byref(inp), ctypes.sizeof(INPUT))


def foreground_title():
    hwnd = user32.GetForegroundWindow()
    if not hwnd:
        return ""
    n = user32.GetWindowTextLengthW(hwnd)
    buf = ctypes.create_unicode_buffer(n + 1)
    user32.GetWindowTextW(hwnd, buf, n + 1)
    return buf.value


def wait_for_dialog(timeout=20.0, keywords=("打开", "选择", "Open", "Save As", "另存为")):
    """等待原生文件对话框成为前台窗口，返回其标题。"""
    end = time.time() + timeout
    last = ""
    while time.time() < end:
        t = foreground_title()
        if t != last:
            print("  fg: %r" % t)
            last = t
        if t and any(k in t for k in keywords):
            return t
        time.sleep(0.4)
    return ""


def main():
    if len(sys.argv) < 2:
        raise SystemExit("用法: python3 tools/type_to_foreground.py <text> [--enter] [--delay N]")
    text = sys.argv[1]
    press_enter = "--enter" in sys.argv
    delay = 0.6
    if "--delay" in sys.argv:
        delay = float(sys.argv[sys.argv.index("--delay") + 1])
    wait = "--wait" in sys.argv

    if wait:
        print("waiting for file dialog...")
        title = wait_for_dialog()
        if not title:
            print("对话框未出现，放弃输入（避免误打到别的窗口）")
            return
        print("dialog: %r" % title)
    else:
        title = foreground_title()
        print("foreground: %r" % title)

    time.sleep(delay)
    _send(text)
    time.sleep(0.3)
    if press_enter:
        _tap(VK_RETURN)
    print("sent %d chars (enter=%s)" % (len(text), press_enter))


if __name__ == "__main__":
    main()
