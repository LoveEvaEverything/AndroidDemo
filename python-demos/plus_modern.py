"""和 plus_window.py 同一件事，只是用 CustomTkinter 好看一点。

需要先：pip install customtkinter
"""

import customtkinter as ctk

from logic.plus import add, parse_number
from theme import setup_theme, ui_font


def main() -> None:
    setup_theme()
    win = ctk.CTk()
    win.title("加法")
    win.geometry("560x280")
    win.resizable(False, False)

    ctk.CTkLabel(win, text="数字  ？ + ？ = ？", font=ui_font(22, "bold")).pack(pady=(28, 16))

    row = ctk.CTkFrame(win, fg_color="transparent")
    row.pack(pady=8)

    left_box = ctk.CTkEntry(row, width=90, height=56, font=ui_font(28), justify="center")
    plus_label = ctk.CTkLabel(row, text="+", font=ui_font(32, "bold"))
    right_box = ctk.CTkEntry(row, width=90, height=56, font=ui_font(28), justify="center")
    eq_label = ctk.CTkLabel(row, text="=", font=ui_font(32, "bold"))
    answer = ctk.CTkLabel(row, text="？", font=ui_font(32, "bold"), width=90)

    left_box.pack(side="left", padx=8)
    plus_label.pack(side="left", padx=8)
    right_box.pack(side="left", padx=8)
    eq_label.pack(side="left", padx=8)
    answer.pack(side="left", padx=8)

    tip = ctk.CTkLabel(win, text="两个框里填整数，再点「算一下」", font=ui_font(14))
    tip.pack(pady=(10, 8))

    def calc() -> None:
        try:
            left = parse_number(left_box.get())
            right = parse_number(right_box.get())
        except ValueError as error:
            answer.configure(text="？")
            tip.configure(text=str(error), text_color="#f07178")
            return
        answer.configure(text=str(add(left, right)))
        tip.configure(text="算对了，换两个数字再试。", text_color="#9ece6a")

    ctk.CTkButton(win, text="算一下", font=ui_font(18), width=140, height=40, command=calc).pack(
        pady=12
    )

    left_box.focus_set()
    win.bind("<Return>", lambda _event: calc())
    win.mainloop()


if __name__ == "__main__":
    main()
