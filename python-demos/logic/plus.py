"""加法：把输入框里的文字变成数字，再相加。"""


def parse_number(text: str) -> int:
    raw = (text or "").strip()
    if raw == "":
        raise ValueError("请先填数字")
    try:
        return int(raw)
    except ValueError as exc:
        raise ValueError("只能填整数") from exc


def add(left: int, right: int) -> int:
    return left + right
