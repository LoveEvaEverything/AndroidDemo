"""一个窗口里完成：? + ? = ?

不需要 pip，Python 自带的 tkinter 就能跑。
课堂主 demo 用这个就够。
"""

import tkinter as tk
from tkinter import font as tkfont

from logic.plus import add, parse_number


def main() -> None:
    win = tk.Tk()
    win.title("加法")
    win.geometry("520x240")
    win.resizable(False, False)

    family = "Microsoft YaHei" if win.tk.call("tk", "windowingsystem") == "win32" else "TkDefaultFont"
    title_font = tkfont.Font(family=family, size=20)
    number_font = tkfont.Font(family=family, size=28)
    tip_font = tkfont.Font(family=family, size=13)

    tk.Label(win, text="数字  ？ + ？ = ？", font=title_font).pack(pady=(24, 12))

    row = tk.Frame(win)
    row.pack(pady=8)

    left_box = tk.Entry(row, width=5, font=number_font, justify="center")
    plus_label = tk.Label(row, text="+", font=number_font)
    right_box = tk.Entry(row, width=5, font=number_font, justify="center")
    eq_label = tk.Label(row, text="=", font=number_font)
    answer = tk.Label(row, text="？", font=number_font, width=6)

    left_box.pack(side="left", padx=6)
    plus_label.pack(side="left", padx=6)
    right_box.pack(side="left", padx=6)
    eq_label.pack(side="left", padx=6)
    answer.pack(side="left", padx=6)

    tip = tk.Label(win, text="两个框里填整数，再点「算一下」", font=tip_font, fg="#555555")
    tip.pack(pady=(4, 8))

    def calc() -> None:
        try:
            left = parse_number(left_box.get())
            right = parse_number(right_box.get())
        except ValueError as error:
            answer.config(text="？")
            tip.config(text=str(error), fg="#b00020")
            return
        answer.config(text=str(add(left, right)))
        tip.config(text="算对了，换两个数字再试。", fg="#1b7f3a")

    tk.Button(win, text="算一下", font=title_font, command=calc, width=8).pack(pady=8)

    left_box.focus_set()
    win.bind("<Return>", lambda _event: calc())
    win.mainloop()


if __name__ == "__main__":
    main()
