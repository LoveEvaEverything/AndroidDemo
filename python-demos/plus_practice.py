"""口算练习：电脑出两个数，学生填和。

还是 ？ + ？ = ？，只是问号换了位置。
"""

import random
import tkinter as tk
from tkinter import font as tkfont

from logic.plus import add, parse_number


def new_pair() -> tuple[int, int]:
    return random.randint(1, 20), random.randint(1, 20)


def main() -> None:
    win = tk.Tk()
    win.title("口算")
    win.geometry("520x260")
    win.resizable(False, False)

    family = "Microsoft YaHei" if win.tk.call("tk", "windowingsystem") == "win32" else "TkDefaultFont"
    title_font = tkfont.Font(family=family, size=20)
    number_font = tkfont.Font(family=family, size=28)
    tip_font = tkfont.Font(family=family, size=13)

    tk.Label(win, text="口算：？ + ？ = ？", font=title_font).pack(pady=(24, 12))

    row = tk.Frame(win)
    row.pack(pady=8)

    left_n, right_n = new_pair()
    left_label = tk.Label(row, text=str(left_n), font=number_font, width=4)
    plus_label = tk.Label(row, text="+", font=number_font)
    right_label = tk.Label(row, text=str(right_n), font=number_font, width=4)
    eq_label = tk.Label(row, text="=", font=number_font)
    answer_box = tk.Entry(row, width=5, font=number_font, justify="center")

    left_label.pack(side="left", padx=6)
    plus_label.pack(side="left", padx=6)
    right_label.pack(side="left", padx=6)
    eq_label.pack(side="left", padx=6)
    answer_box.pack(side="left", padx=6)

    tip = tk.Label(win, text="算出右边的数，对了再换一题。", font=tip_font, fg="#555555")
    tip.pack(pady=(4, 8))

    score = {"ok": 0}

    def next_question() -> None:
        nonlocal left_n, right_n
        left_n, right_n = new_pair()
        left_label.config(text=str(left_n))
        right_label.config(text=str(right_n))
        answer_box.delete(0, "end")
        tip.config(text="换了一题。", fg="#555555")
        answer_box.focus_set()

    def check() -> None:
        try:
            guess = parse_number(answer_box.get())
        except ValueError as error:
            tip.config(text=str(error), fg="#b00020")
            return
        if guess == add(left_n, right_n):
            score["ok"] += 1
            tip.config(text=f"对了！已经对 {score['ok']} 题。", fg="#1b7f3a")
            win.after(700, next_question)
        else:
            tip.config(text="再算一遍。", fg="#b00020")

    buttons = tk.Frame(win)
    buttons.pack(pady=8)
    tk.Button(buttons, text="看看对不对", font=title_font, command=check, width=10).pack(
        side="left", padx=8
    )
    tk.Button(buttons, text="下一题", font=title_font, command=next_question, width=8).pack(
        side="left", padx=8
    )

    answer_box.focus_set()
    win.bind("<Return>", lambda _event: check())
    win.mainloop()


if __name__ == "__main__":
    main()
