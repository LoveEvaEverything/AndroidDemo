"""学校常用 EasyGUI：问两个数，弹出 ？ + ？ = ？

很多机房已经装好 easygui。学生只要会 input / int / print，
换成弹窗几乎不用新概念。
"""

import easygui

from logic.plus import add


def main() -> None:
    while True:
        left = easygui.integerbox(
            "第一个数字？",
            title="加法  ？ + ？ = ？",
            lowerbound=-99999,
            upperbound=99999,
        )
        if left is None:
            break

        right = easygui.integerbox(
            "第二个数字？",
            title="加法  ？ + ？ = ？",
            lowerbound=-99999,
            upperbound=99999,
        )
        if right is None:
            break

        again = easygui.ynbox(
            f"{left} + {right} = {add(left, right)}\n\n再算一题？",
            title="结果",
        )
        if not again:
            break


if __name__ == "__main__":
    main()
