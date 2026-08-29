"""课堂小 App 共用外观。"""

from __future__ import annotations

import platform

import customtkinter as ctk


def setup_theme() -> None:
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")


def ui_font(size: int = 16, weight: str = "normal") -> ctk.CTkFont:
    system = platform.system()
    if system == "Windows":
        family = "Microsoft YaHei"
    elif system == "Darwin":
        family = "PingFang SC"
    else:
        family = "WenQuanYi Micro Hei"
    return ctk.CTkFont(family=family, size=size, weight=weight)
