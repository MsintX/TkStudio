"""Capability probe for decorated Toplevel embedding."""
import os
import sys

def current_session():
    if sys.platform.startswith("linux"):
        return os.environ.get("XDG_SESSION_TYPE", "unknown").lower()
    return "windows" if sys.platform == "win32" else sys.platform

def embedding_status():
    session = current_session()
    messages = {
        "x11": "X11 重父化后保留窗口管理器装饰尚未验证",
        "wayland": "Wayland 没有通用的顶层窗口嵌入接口",
        "windows": "Win32 子窗口与非客户区适配尚未实现",
    }
    return False, messages.get(session, f"暂未支持平台：{session}")
