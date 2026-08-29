"""EasyGUI 版：一问一答的弹窗。

课堂上可以先跑这个，再跑 plus_window.py。
学生立刻能感觉到：弹窗不像一个真正的小软件。
"""

import easygui

from logic.plus import add

left = easygui.integerbox("第一个数字？", title="加法", lowerbound=-99999, upperbound=99999)
if left is None:
    raise SystemExit

right = easygui.integerbox("第二个数字？", title="加法", lowerbound=-99999, upperbound=99999)
if right is None:
    raise SystemExit

easygui.msgbox(f"{left} + {right} = {add(left, right)}", title="结果")
