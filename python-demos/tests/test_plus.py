import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import plus_easygui
import plus_easygui_practice
from logic.plus import add, parse_number


class ParseNumberTests(unittest.TestCase):
    def test_reads_integer(self) -> None:
        self.assertEqual(parse_number("12"), 12)
        self.assertEqual(parse_number("  -3  "), -3)

    def test_empty(self) -> None:
        with self.assertRaisesRegex(ValueError, "请先填数字"):
            parse_number("")
        with self.assertRaisesRegex(ValueError, "请先填数字"):
            parse_number("   ")

    def test_not_a_number(self) -> None:
        with self.assertRaisesRegex(ValueError, "只能填整数"):
            parse_number("十二")
        with self.assertRaisesRegex(ValueError, "只能填整数"):
            parse_number("3.5")


class AddTests(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(add(2, 3), 5)
        self.assertEqual(add(-1, 4), 3)
        self.assertEqual(add(0, 0), 0)


class EasyGuiPlusTests(unittest.TestCase):
    @patch("plus_easygui.easygui")
    def test_one_round_then_stop(self, gui) -> None:
        gui.integerbox.side_effect = [12, 5]
        gui.ynbox.return_value = False
        plus_easygui.main()
        self.assertEqual(gui.integerbox.call_count, 2)
        message = gui.ynbox.call_args.args[0]
        self.assertIn("12 + 5 = 17", message)

    @patch("plus_easygui.easygui")
    def test_cancel_on_first_box(self, gui) -> None:
        gui.integerbox.return_value = None
        plus_easygui.main()
        gui.ynbox.assert_not_called()


class EasyGuiPracticeTests(unittest.TestCase):
    @patch("plus_easygui_practice.easygui")
    @patch("plus_easygui_practice.new_pair", return_value=(7, 8))
    def test_correct_answer(self, _pair, gui) -> None:
        gui.integerbox.return_value = 15
        gui.ynbox.return_value = False
        plus_easygui_practice.main()
        self.assertIn("对了", gui.ynbox.call_args.args[0])

    @patch("plus_easygui_practice.easygui")
    @patch("plus_easygui_practice.new_pair", return_value=(7, 8))
    def test_wrong_answer_shows_total(self, _pair, gui) -> None:
        gui.integerbox.return_value = 10
        gui.ynbox.return_value = False
        plus_easygui_practice.main()
        self.assertIn("7 + 8 = 15", gui.ynbox.call_args.args[0])


if __name__ == "__main__":
    unittest.main()
