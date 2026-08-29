"""课堂小 App 共用外观。"""

from __future__ import annotations

import customtkinter as ctk

from fonts import family


def setup_theme() -> None:
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")


def ui_font(size: int = 16, weight: str = "normal") -> ctk.CTkFont:
    return ctk.CTkFont(family=family(), size=size, weight=weight)
