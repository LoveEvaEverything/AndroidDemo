"""EasyGUI 口算：电脑出两个数，学生填和。

还是 ？ + ？ = ？，只是问号换了位置。
"""

import random

import easygui

from logic.plus import add


def new_pair() -> tuple[int, int]:
    return random.randint(1, 20), random.randint(1, 20)


def main() -> None:
    correct = 0
    while True:
        left, right = new_pair()
        guess = easygui.integerbox(
            f"{left}  +  {right}  =  ？",
            title="口算",
            lowerbound=-99999,
            upperbound=99999,
        )
        if guess is None:
            break

        total = add(left, right)
        if guess == total:
            correct += 1
            message = f"对了！已经对 {correct} 题。"
        else:
            message = f"再算一遍。这题是 {left} + {right} = {total}。"

        again = easygui.ynbox(f"{message}\n\n再来一题？", title="口算")
        if not again:
            break


if __name__ == "__main__":
    main()
