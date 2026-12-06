"""
Tests for lesson 1. Run from inside this folder:

    python -m unittest -f     stop at the first problem
    python -m unittest -v     show every test

You do not need to edit this file.
"""

import math
import unittest

import exercises as ex
import questions as q

# Hides this file's own lines from failure reports so you only see the message.
__unittest = True


class Test1Questions(unittest.TestCase):
    def check(self, name, expected, hint):
        answer = getattr(q, name)
        if answer is ...:
            self.fail(f"{name} is not answered yet (it is still ...)")
        if type(answer) is type(expected) and answer == expected:
            return
        if type(answer) is not type(expected) and answer == expected:
            self.fail(
                f"{name}: {answer!r} has the right value but the wrong type. {hint}"
            )
        self.fail(f"{name}: {answer!r} is not correct. {hint}")

    def test_q01(self):
        self.check("q1", 7 / 2, "Lesson section 2: what does / do?")

    def test_q02(self):
        self.check("q2", 7 // 2, "Lesson section 2: // rounds down.")

    def test_q03(self):
        self.check("q3", 7 % 2, "Lesson section 2: % is the remainder.")

    def test_q04(self):
        self.check("q4", 10 / 2, "Lesson section 2: what type does / always give?")

    def test_q05(self):
        self.check("q5", 2 ** 3, "Lesson section 2: ** is power, not times.")

    def test_q06(self):
        self.check("q6", "ab" * 3, "Lesson section 3: * repeats a string.")

    def test_q07(self):
        self.check("q7", "5" + "5", "Lesson section 3: these are strings, not numbers.")

    def test_q08(self):
        self.check("q8", int("5") + 5, "Lesson section 4: int() turns text into a number.")

    def test_q09(self):
        self.check(
            "q9",
            "Python"[0] + "Python"[-1],
            "Lesson section 3: index 0 is the first character, -1 is the last.",
        )

    def test_q10(self):
        self.check(
            "q10",
            "Python"[1:4],
            "Lesson section 3: counting starts at 0 and the end is not included.",
        )

    def test_q11(self):
        self.check(
            "q11",
            "  Hi  ".strip().lower(),
            "Lesson section 3: apply the methods one after another, left to right.",
        )

    def test_q12(self):
        self.check(
            "q12",
            bool("0"),
            "Lesson section 5: is \"0\" an empty string?",
        )

    def test_q13(self):
        self.check(
            "q13",
            5 > 3 and not 2 == 2,
            "Lesson section 5: work out each side of `and` separately.",
        )

    def test_q14(self):
        def double(x):
            pass

        self.check(
            "q14",
            double(4),
            "Lesson section 7: what does a function give back when it has no return?",
        )

    def test_q15(self):
        def label(n):
            if n > 10:
                return "big"
            elif n > 5:
                return "medium"
            return "small"

        self.check(
            "q15",
            label(10),
            "Lesson section 6: is 10 > 10? Then check the next branch.",
        )

    def test_q16(self):
        def power(base, exponent=2):
            return base ** exponent

        self.check(
            "q16",
            power(3) + power(2, 3),
            "Lesson section 7: when the second argument is missing, the default is used.",
        )


class Test2Exercises(unittest.TestCase):
    def expect(self, func, *args, returns):
        call = f"{func.__name__}({', '.join(repr(a) for a in args)})"
        result = func(*args)

        expected_is_number = isinstance(returns, (int, float)) and not isinstance(returns, bool)
        if expected_is_number:
            result_is_number = isinstance(result, (int, float)) and not isinstance(result, bool)
            ok = result_is_number and math.isclose(result, returns)
        else:
            ok = type(result) is type(returns) and result == returns

        if ok:
            return
        note = ""
        if result is None:
            note = " (None means the function did not `return` anything)"
        self.fail(f"{call} returned {result!r}, but it should return {returns!r}{note}")

    def test_01_calculate_total(self):
        self.expect(ex.calculate_total, 5, 3, returns=15)
        self.expect(ex.calculate_total, 10, 0, returns=0)
        self.expect(ex.calculate_total, 2.5, 4, returns=10.0)

    def test_02_full_name(self):
        self.expect(ex.full_name, "Ada", "Lovelace", returns="Ada Lovelace")
        self.expect(ex.full_name, "Alan", "Turing", returns="Alan Turing")

    def test_03_shout(self):
        self.expect(ex.shout, "hello", returns="HELLO!")
        self.expect(ex.shout, "  watch out ", returns="WATCH OUT!")
        self.expect(ex.shout, "Stop", returns="STOP!")

    def test_04_initials(self):
        self.expect(ex.initials, "Ada", "Lovelace", returns="A.L.")
        self.expect(ex.initials, "alan", "turing", returns="A.T.")

    def test_05_celsius_to_fahrenheit(self):
        self.expect(ex.celsius_to_fahrenheit, 0, returns=32.0)
        self.expect(ex.celsius_to_fahrenheit, 100, returns=212.0)
        self.expect(ex.celsius_to_fahrenheit, 37, returns=98.6)
        self.expect(ex.celsius_to_fahrenheit, -40, returns=-40.0)

    def test_06_is_even(self):
        self.expect(ex.is_even, 4, returns=True)
        self.expect(ex.is_even, 7, returns=False)
        self.expect(ex.is_even, 0, returns=True)
        self.expect(ex.is_even, -3, returns=False)

    def test_07_grade(self):
        self.expect(ex.grade, 95, returns="A")
        self.expect(ex.grade, 90, returns="A")
        self.expect(ex.grade, 89, returns="B")
        self.expect(ex.grade, 80, returns="B")
        self.expect(ex.grade, 70, returns="C")
        self.expect(ex.grade, 69, returns="F")
        self.expect(ex.grade, 12, returns="F")

    def test_08_apply_discount(self):
        self.expect(ex.apply_discount, 200, 25, returns=150.0)
        self.expect(ex.apply_discount, 80, 10, returns=72.0)
        self.expect(ex.apply_discount, 50, returns=50)
        self.expect(ex.apply_discount, 60, 100, returns=0)

    def test_09_fizzbuzz(self):
        self.expect(ex.fizzbuzz, 9, returns="Fizz")
        self.expect(ex.fizzbuzz, 10, returns="Buzz")
        self.expect(ex.fizzbuzz, 30, returns="FizzBuzz")
        self.expect(ex.fizzbuzz, 15, returns="FizzBuzz")
        self.expect(ex.fizzbuzz, 7, returns="7")
        self.expect(ex.fizzbuzz, 1, returns="1")

    def test_10_describe_order(self):
        self.expect(ex.describe_order, "Coffee", 2.5, 3, returns="3 x Coffee = $7.50")
        self.expect(ex.describe_order, "Book", 12, 1, returns="1 x Book = $12.00")
        self.expect(ex.describe_order, "Pen", 0.99, 10, returns="10 x Pen = $9.90")


if __name__ == "__main__":
    unittest.main()
