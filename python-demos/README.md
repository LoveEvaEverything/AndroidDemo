# 课堂小 App：？ + ？ = ？

学生写了一阵 `print` / `input` 会觉得闷。不要急着上 EasyGUI 做一堆弹窗，也不要一上来做待办、番茄钟。

先做最小的一个窗口：

```text
[ 12 ]  +  [ 5 ]  =  17
```

这就是一个能在电脑上双击跑起来的小软件。

## 用 EasyGUI 吗？

**对比可以，当主力不合适。**

EasyGUI 是一个接一个弹窗：问第一个数 → 问第二个数 → 再弹结果。像考试答题，不像 App。学生玩两下就又无聊了。

更好的起点：

| 选择 | 要不要装包 | 适合课堂的原因 |
| --- | --- | --- |
| **tkinter**（推荐先用） | 不用，Python 自带 | 一个窗口、两个输入框、一个按钮 |
| CustomTkinter | `pip install customtkinter` | 同一套思路，皮肤好看一点 |
| EasyGUI | `pip install easygui` | 只用来对比「弹窗 vs 窗口」 |

## 三个 demo

在 `python-demos` 目录里打开终端：

```bash
python plus_window.py      # 主 demo：窗口里 ? + ? = ?
python plus_practice.py    # 还是加法，电脑出题，学生填答案
python plus_easygui.py     # 弹窗版，用来对比
python plus_modern.py      # 好看一点的同一窗口，需先 pip
```

Windows 上如果 `python` 不行，改成 `py plus_window.py`。

可选美化版：

```bash
pip install -r requirements.txt
python plus_modern.py
```

## 课堂上怎么带

1. 先让学生自己用 `input` 写命令行加法，约 5 行。
2. 跑 `plus_easygui.py`：还是一问一答，只是换成弹窗。
3. 跑 `plus_window.py`：两个框同时在，点按钮出结果。问学生「哪个更像软件」。
4. 把 `plus_window.py` 投影出来，对着代码改：把 `+` 换成 `-`，或加一个清空按钮。
5. 有余力再跑 `plus_practice.py`，让他们加「答对几题」或改成乘法。

## 文件

- `plus_window.py` / `plus_practice.py` / `plus_easygui.py` / `plus_modern.py`：四个界面
- `logic/plus.py`：把文字变成数字再相加，方便测试，也方便讲「界面和计算可以分开」
- `tests/test_plus.py`：`python -m unittest discover -s tests`

学生电脑没装过包时，只用前两个 tkinter 文件就够。
