"""
Tests for lesson 4. Run from inside this folder:

    python -m unittest -f     stop at the first problem
    python -m unittest -v     show every test

You do not need to edit this file.
"""

import copy
import math
import os
import tempfile
import unittest

import exercises as ex
import questions as q
import shop

# Hides this file's own lines from failure reports so you only see the message.
__unittest = True


def is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def shown(value):
    return value.__name__ if isinstance(value, type) else repr(value)


def error_of(action):
    try:
        action()
    except Exception as error:
        return type(error)
    raise RuntimeError("the code was expected to raise an error")


def write_file(name, text):
    with open(name, "w", encoding="utf-8") as file:
        file.write(text)


def read_file(name):
    with open(name, encoding="utf-8") as file:
        return file.read()


class LessonTest(unittest.TestCase):
    def use_empty_folder(self):
        """Work in an empty temporary folder until the test ends."""
        folder = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        self.addCleanup(folder.cleanup)
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(folder.name)


class Test1Questions(LessonTest):
    def check(self, name, expected, hint):
        answer = getattr(q, name)
        if answer is ...:
            self.fail(f"{name} is not answered yet (it is still ...)")
        if type(answer) is type(expected) and answer == expected:
            return
        if isinstance(expected, type):
            if answer == expected.__name__:
                self.fail(
                    f"{name}: write the error itself, without quotes: "
                    f"{expected.__name__}"
                )
            self.fail(f"{name}: {shown(answer)} is not correct. {hint}")
        if type(answer) is not type(expected) and answer == expected:
            self.fail(
                f"{name}: {shown(answer)} has the right value but the wrong type. {hint}"
            )
        self.fail(f"{name}: {shown(answer)} is not correct. {hint}")

    def test_q01(self):
        self.check(
            "q1",
            error_of(lambda: int("abc")),
            "Lesson section 1: a string is the right type for int(), but this value is bad.",
        )

    def test_q02(self):
        self.check(
            "q2",
            error_of(lambda: {"a": 1}["b"]),
            "Lesson section 1: the dictionary has no key \"b\".",
        )

    def test_q03(self):
        self.check(
            "q3",
            error_of(lambda: "5" + 5), # type: ignore
            "Lesson section 1: a string and a number are different types.",
        )

    def test_q04(self):
        self.use_empty_folder()
        self.check(
            "q4",
            error_of(lambda: open("no_such_file.txt")),
            "Lesson section 1: which error means that the file does not exist?",
        )

    def test_q05(self):
        try:
            result = int("12")
        except ValueError:
            result = 0
        self.check(
            "q5",
            result,
            "Lesson section 2: does int(\"12\") raise an error?",
        )

    def test_q06(self):
        try:
            result = int("12a")
        except ValueError:
            result = 0
        self.check(
            "q6",
            result,
            "Lesson section 2: int(\"12a\") raises ValueError, so the except block runs.",
        )

    def test_q07(self):
        steps = []
        try:
            steps.append("a")
            number = 10 / 0
            steps.append("b")
        except ZeroDivisionError:
            steps.append("c")
        steps.append("d")
        self.check(
            "q7",
            steps,
            "Lesson section 2: after the error, the rest of the try block is skipped.",
        )

    def test_q08(self):
        def half(n):
            if n % 2 != 0:
                raise ValueError("odd number")
            return n // 2

        try:
            result = half(7)
        except ValueError as error:
            result = str(error)
        self.check(
            "q8",
            result,
            "Lesson section 3: half(7) raises, and str(error) is the message of the error.",
        )

    def test_q09(self):
        def run():
            try:
                value = int("7") / 0
            except ValueError:
                value = -1

        self.check(
            "q9",
            error_of(run),
            "Lesson section 2: `except ValueError` catches only a ValueError. "
            "Which error does dividing by zero raise?",
        )

    def test_q10(self):
        self.use_empty_folder()
        with open("notes.txt", "w", encoding="utf-8") as file:
            file.write("one")
            file.write("two")
        with open("notes.txt", encoding="utf-8") as file:
            text = file.read()
        self.check(
            "q10",
            text,
            "Lesson section 4: does write add anything between the two strings?",
        )

    def test_q11(self):
        self.use_empty_folder()
        with open("notes.txt", "w", encoding="utf-8") as file:
            file.write("one\ntwo\n")
        with open("notes.txt", encoding="utf-8") as file:
            lines = file.read().splitlines()
        self.check(
            "q11",
            lines,
            "Lesson section 5: splitlines gives a list of the lines, without the \\n.",
        )

    def test_q12(self):
        self.use_empty_folder()
        with open("notes.txt", "w", encoding="utf-8") as file:
            file.write("first")
        with open("notes.txt", "w", encoding="utf-8") as file:
            file.write("second")
        with open("notes.txt", encoding="utf-8") as file:
            text = file.read()
        self.check(
            "q12",
            text,
            "Lesson section 4: what does mode \"w\" do to a file that already exists?",
        )

    def test_q13(self):
        self.use_empty_folder()
        with open("notes.txt", "w", encoding="utf-8") as file:
            file.write("first")
        with open("notes.txt", "a", encoding="utf-8") as file:
            file.write("second")
        with open("notes.txt", encoding="utf-8") as file:
            text = file.read()
        self.check(
            "q13",
            text,
            "Lesson section 4: mode \"a\" adds to the end, and write adds no newline.",
        )

    def test_q14(self):
        self.use_empty_folder()
        with open("notes.txt", "w", encoding="utf-8") as file:
            file.write("a\nb\n")
        lines = []
        with open("notes.txt", encoding="utf-8") as file:
            for line in file:
                lines.append(line)
        self.check(
            "q14",
            lines,
            "Lesson section 5: when you loop over a file, each line still has its \\n.",
        )

    def test_q15(self):
        self.check(
            "q15",
            math.sqrt(16),
            "Lesson section 7: which type does math.sqrt always give?",
        )

    def test_q16(self):
        self.check(
            "q16",
            shop.price_of("pen") + shop.PRICES["book"],
            "Lesson section 7: look up both prices in shop.py and add them.",
        )


class Test2Exercises(LessonTest):
    def call_text(self, func, args):
        return f"{func.__name__}({', '.join(repr(a) for a in args)})"

    def expect(self, func, *args, returns, given=""):
        call = self.call_text(func, args)
        used_args = copy.deepcopy(args)
        try:
            result = func(*used_args)
        except Exception as error:
            raise self.failureException(
                f"{given}{call} stopped with {type(error).__name__}: {error}. "
                f"It should return {returns!r}."
            ) from error

        if used_args != args:
            changed = ", ".join(repr(a) for a in used_args)
            self.fail(
                f"{call} changed the list it was given (it is now {changed}). "
                "Build a new one instead."
            )

        if is_number(returns):
            ok = is_number(result) and math.isclose(result, returns)
        else:
            ok = type(result) is type(returns) and result == returns

        if ok:
            return
        note = ""
        if result is None:
            note = " (None means the function did not `return` anything)"
        self.fail(
            f"{given}{call} returned {result!r}, but it should return {returns!r}{note}"
        )

    def expect_error(self, func, *args, error):
        call = self.call_text(func, args)
        try:
            result = func(*copy.deepcopy(args))
        except error:
            return
        except Exception as other:
            raise self.failureException(
                f"{call} raised {type(other).__name__}, "
                f"but it should raise {error.__name__}."
            ) from other
        self.fail(f"{call} returned {result!r}, but it should raise {error.__name__}.")

    def expect_read(self, func, text, returns):
        """Call func("data.txt"). The file holds `text`, or is missing if text is None."""
        name = "data.txt"
        if text is None:
            if os.path.exists(name):
                os.remove(name)
            given = f"When {name} does not exist, "
        else:
            write_file(name, text)
            given = f"When {name} holds {text!r}, "
        self.expect(func, name, returns=returns, given=given)

    def expect_written(self, func, name, *args, returns, holds):
        """Call func(name, *args), then check what the file holds."""
        self.expect(func, name, *args, returns=returns)
        call = self.call_text(func, (name, *args))
        if not os.path.exists(name):
            self.fail(f"After {call}, there is no file called {name}.")
        actual = read_file(name)
        if actual != holds:
            self.fail(
                f"After {call}, {name} holds {actual!r}, but it should hold {holds!r}"
            )

    def test_01_to_int(self):
        self.expect(ex.to_int, "42", returns=42)
        self.expect(ex.to_int, "-7", returns=-7)
        self.expect(ex.to_int, "abc", returns=0)
        self.expect(ex.to_int, "abc", -1, returns=-1)
        self.expect(ex.to_int, "3.5", returns=0)
        self.expect(ex.to_int, "", returns=0)

    def test_02_safe_divide(self):
        self.expect(ex.safe_divide, 10, 2, returns=5.0)
        self.expect(ex.safe_divide, 7, 2, returns=3.5)
        self.expect(ex.safe_divide, 0, 5, returns=0.0)
        self.expect(ex.safe_divide, 1, 0, returns=None)

    def test_03_withdraw(self):
        self.expect(ex.withdraw, 100, 30, returns=70)
        self.expect(ex.withdraw, 100, 100, returns=0)
        self.expect(ex.withdraw, 50, 0, returns=50)
        self.expect_error(ex.withdraw, 100, 150, error=ValueError)
        self.expect_error(ex.withdraw, 100, -5, error=ValueError)

    def test_04_sum_valid(self):
        self.expect(ex.sum_valid, ["1", "x", "3"], returns=4)
        self.expect(ex.sum_valid, ["10", "-4", "2.5"], returns=6)
        self.expect(ex.sum_valid, ["a", "b"], returns=0)
        self.expect(ex.sum_valid, [], returns=0)

    def test_05_count_lines(self):
        self.use_empty_folder()
        self.expect_read(ex.count_lines, "red\ngreen\nblue\n", returns=3)
        self.expect_read(ex.count_lines, "hello\n", returns=1)
        self.expect_read(ex.count_lines, "red\ngreen", returns=2)
        self.expect_read(ex.count_lines, "", returns=0)

    def test_06_read_numbers(self):
        self.use_empty_folder()
        self.expect_read(ex.read_numbers, "3\n10\n7\n", returns=[3, 10, 7])
        self.expect_read(ex.read_numbers, "-2\n0\n", returns=[-2, 0])
        self.expect_read(ex.read_numbers, "42", returns=[42])
        self.expect_read(ex.read_numbers, "", returns=[])

    def test_07_write_lines(self):
        self.use_empty_folder()
        self.expect_written(
            ex.write_lines, "out.txt", ["red", "green"], returns=2, holds="red\ngreen\n"
        )
        self.expect_written(ex.write_lines, "out.txt", ["blue"], returns=1, holds="blue\n")
        self.expect_written(ex.write_lines, "out.txt", [], returns=0, holds="")

    def test_08_first_line(self):
        self.use_empty_folder()
        self.expect_read(ex.first_line, "hello\nworld\n", returns="hello")
        self.expect_read(ex.first_line, "only", returns="only")
        self.expect_read(ex.first_line, "", returns=None)
        self.expect_read(ex.first_line, None, returns=None)

    def test_09_circle_area(self):
        self.expect(ex.circle_area, 1, returns=math.pi)
        self.expect(ex.circle_area, 2, returns=4 * math.pi)
        self.expect(ex.circle_area, 0.5, returns=math.pi / 4)
        self.expect(ex.circle_area, 0, returns=0.0)

    def test_10_order_total(self):
        self.expect(ex.order_total, ["pen", "book", "pen"], returns=16)
        self.expect(ex.order_total, ["bag"], returns=30)
        self.expect(ex.order_total, ["pen", "car"], returns=2)
        self.expect(ex.order_total, ["car", "boat"], returns=0)
        self.expect(ex.order_total, [], returns=0)

    def test_11_load_scores(self):
        self.use_empty_folder()
        self.expect_read(
            ex.load_scores, "Ada,90\nAlan,85\n", returns={"Ada": 90, "Alan": 85}
        )
        self.expect_read(
            ex.load_scores,
            "Ada,90\nBob,abc\nLin,70\n",
            returns={"Ada": 90, "Lin": 70},
        )
        self.expect_read(ex.load_scores, "Mina,100", returns={"Mina": 100})
        self.expect_read(ex.load_scores, "", returns={})
        self.expect_read(ex.load_scores, None, returns={})


if __name__ == "__main__":
    unittest.main()
