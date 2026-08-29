"""Windows / macOS / Linux 各用各的中文字体。"""

import platform


def family() -> str:
    system = platform.system()
    if system == "Windows":
        return "Microsoft YaHei"
    if system == "Darwin":
        return "PingFang SC"
    return "WenQuanYi Micro Hei"
