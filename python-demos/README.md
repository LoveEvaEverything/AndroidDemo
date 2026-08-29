# 课堂小 App：？ + ？ = ？

很多学校用 **EasyGUI**。机房熟、教材熟、学生装一次就能跑，这套 demo 就按它来。

先做最小的一件事：问两个整数，弹出和。

```text
12  +  5  =  17
```

学生本来就会的 `input` / `int` / `print`，换成 `integerbox` / `msgbox` 就行。

## 课堂主线（EasyGUI）

先装一次（有的机房已经装过）：

```bash
pip install easygui
```

在 `python-demos` 目录里：

```bash
python plus_easygui.py            # 主 demo：你出两个数
python plus_easygui_practice.py   # 电脑出题，学生填答案
```

Windows 上如果 `python` 不行，改成 `py plus_easygui.py`。

带法：

1. 先用命令行写加法，大约 5 行。
2. 打开 `plus_easygui.py`，对照：`input` 变成 `integerbox`，`print` 变成 `ynbox`。
3. 让学生把 `+` 改成 `-` 或 `*`。
4. 再跑口算版，加「答对几题」。

点弹窗的「取消」就会退出，不用再教关程序。

## 下一节（可选）：一个窗口

如果学生问「能不能两个框同时看见」，再看 tkinter。不是必须，也不用先否定 EasyGUI。

```bash
python plus_window.py      # 一个窗口：? + ? = ?
python plus_practice.py    # 窗口口算
python plus_modern.py      # 好看一点，需 pip install customtkinter
```

| 选择 | 学校里常见吗 | 什么时候用 |
| --- | --- | --- |
| **EasyGUI** | 很多学校、教材都用 | 这节课的主力 |
| tkinter | Python 自带 | 学生想要一个不关的窗口 |
| CustomTkinter | 较少 | 想把窗口做得好看一点 |

## 文件

- `plus_easygui.py` / `plus_easygui_practice.py`：学校主线
- `plus_window.py` / `plus_practice.py` / `plus_modern.py`：可选窗口
- `logic/plus.py`：相加，界面和计算分开
- `tests/test_plus.py`：`python -m unittest discover -s tests`
