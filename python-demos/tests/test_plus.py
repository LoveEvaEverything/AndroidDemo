import unittest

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


if __name__ == "__main__":
    unittest.main()
