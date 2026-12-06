"""
Tests for lesson 2. Run from inside this folder:

    python -m unittest -f     stop at the first problem
    python -m unittest -v     show every test

You do not need to edit this file.
"""

import copy
import math
import unittest

import exercises as ex
import questions as q

# Hides this file's own lines from failure reports so you only see the message.
__unittest = True


def is_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


class Test1Questions(unittest.TestCase):
    def check(self, name, expected, hint):
        answer = getattr(q, name)
        if answer is ...:
            self.fail(f"{name} is not answered yet (it is still ...)")
        if type(answer) is type(expected) and answer == expected:
            return

        sequences = (list, tuple)
        if (
            isinstance(answer, sequences)
            and isinstance(expected, sequences)
            and type(answer) is not type(expected)
            and list(answer) == list(expected)
        ):
            self.fail(
                f"{name}: {answer!r} has the right items, but it is a "
                f"{type(answer).__name__} and the answer is a {type(expected).__name__}."
            )
        if type(answer) is not type(expected) and answer == expected:
            self.fail(
                f"{name}: {answer!r} has the right value but the wrong type. {hint}"
            )
        self.fail(f"{name}: {answer!r} is not correct. {hint}")

    def test_q01(self):
        self.check("q1", [10, 20, 30][1], "Lesson section 1: counting starts at 0.")

    def test_q02(self):
        self.check(
            "q2",
            [1, 2, 3, 4, 5][1:3],
            "Lesson section 1: a slice of a list is a list, and the end is not included.",
        )

    def test_q03(self):
        self.check("q3", [1, 2, 3][::-1], "Lesson section 1: what does a step of -1 do?")

    def test_q04(self):
        nums = [3, 1, 2]
        nums.append(5)
        nums.remove(1)
        self.check(
            "q4",
            nums,
            "Lesson section 2: remove(1) removes the item equal to 1, not the item at position 1.",
        )

    def test_q05(self):
        nums = [3, 1, 2]
        result = nums.sort()
        self.check(
            "q5",
            result,
            "Lesson section 2: what do methods that change a list in place return?",
        )

    def test_q06(self):
        a = [3, 1, 2]
        sorted(a)
        self.check("q6", a, "Lesson section 2: does sorted() change the original list?")

    def test_q07(self):
        a = [1, 2]
        b = a
        b.append(3)
        self.check("q7", a, "Lesson section 3: is b a copy of a?")

    def test_q08(self):
        self.check(
            "q8",
            "a" in ["apple", "banana"],
            "Lesson section 1: `in` on a list compares whole items.",
        )

    def test_q09(self):
        self.check(
            "q9",
            list(range(2, 10, 3)),
            "Lesson section 5: start at 2, add 3 each time, stop before 10.",
        )

    def test_q10(self):
        x, y = 1, 2
        x, y = y, x + y
        self.check(
            "q10",
            (x, y),
            "Lesson section 4: the right side is worked out completely before anything is assigned.",
        )

    def test_q11(self):
        self.check(
            "q11",
            "red green blue".split(),
            "Lesson section 8: split gives a list of strings.",
        )

    def test_q12(self):
        self.check(
            "q12",
            "-".join(["a", "b", "c"]),
            "Lesson section 8: the separator goes between the items only.",
        )

    def test_q13(self):
        total = 0
        for n in [1, 2, 3, 4]:
            if n % 2 == 0:
                continue
            total += n
        self.check(
            "q13",
            total,
            "Lesson section 7: continue skips the rest of the pass. Which numbers get added?",
        )

    def test_q14(self):
        count = 0
        for n in [5, 8, 12, 3]:
            if n > 10:
                break
            count += 1
        self.check(
            "q14",
            count,
            "Lesson section 7: break leaves the loop. Does the loop ever reach 3?",
        )

    def test_q15(self):
        self.check(
            "q15",
            list(enumerate(["a", "b"])),
            "Lesson section 5: enumerate gives (position, item) tuples.",
        )

    def test_q16(self):
        n = 10
        steps = 0
        while n > 1:
            n = n // 2
            steps += 1
        self.check(
            "q16",
            steps,
            "Lesson section 7: write down n after every pass until it is no longer > 1.",
        )


class Test2Exercises(unittest.TestCase):
    def expect(self, func, *args, returns):
        call = f"{func.__name__}({', '.join(repr(a) for a in args)})"
        used_args = copy.deepcopy(args)
        result = func(*used_args)

        if used_args != args:
            changed = ", ".join(repr(a) for a in used_args)
            self.fail(
                f"{call} changed the list it was given (it is now {changed}). "
                "Build a new list and return that instead."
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
        self.fail(f"{call} returned {result!r}, but it should return {returns!r}{note}")

    def test_01_first_and_last(self):
        self.expect(ex.first_and_last, [1, 2, 3], returns=(1, 3))
        self.expect(ex.first_and_last, ["x", "y"], returns=("x", "y"))
        self.expect(ex.first_and_last, ["a"], returns=("a", "a"))

    def test_02_average(self):
        self.expect(ex.average, [1, 2, 3], returns=2.0)
        self.expect(ex.average, [1, 2], returns=1.5)
        self.expect(ex.average, [10], returns=10)
        self.expect(ex.average, [], returns=0)

    def test_03_count_long_words(self):
        self.expect(ex.count_long_words, ["a", "bob", "alice"], 3, returns=2)
        self.expect(ex.count_long_words, ["python", "go", "rust"], 4, returns=2)
        self.expect(ex.count_long_words, ["hi", "yo"], 5, returns=0)
        self.expect(ex.count_long_words, [], 1, returns=0)

    def test_04_evens(self):
        self.expect(ex.evens, [1, 2, 3, 4], returns=[2, 4])
        self.expect(ex.evens, [0, -2, 5], returns=[0, -2])
        self.expect(ex.evens, [2, 2, 4, 4, 1], returns=[2, 2, 4, 4])
        self.expect(ex.evens, [1, 3], returns=[])
        self.expect(ex.evens, [], returns=[])

    def test_05_add_item(self):
        self.expect(ex.add_item, [1, 2], 3, returns=[1, 2, 3])
        self.expect(ex.add_item, [], "a", returns=["a"])
        self.expect(ex.add_item, ["x"], "x", returns=["x", "x"])

    def test_06_reverse_words(self):
        self.expect(ex.reverse_words, "hello big world", returns="world big hello")
        self.expect(ex.reverse_words, "a b", returns="b a")
        self.expect(ex.reverse_words, "one", returns="one")

    def test_07_running_total(self):
        self.expect(ex.running_total, [1, 2, 3], returns=[1, 3, 6])
        self.expect(ex.running_total, [2, -2, 10], returns=[2, 0, 10])
        self.expect(ex.running_total, [5], returns=[5])
        self.expect(ex.running_total, [], returns=[])

    def test_08_numbered(self):
        self.expect(ex.numbered, ["apples", "pears"], returns=["1. apples", "2. pears"])
        self.expect(ex.numbered, ["x"], returns=["1. x"])
        self.expect(ex.numbered, [], returns=[])

    def test_09_find_index(self):
        self.expect(ex.find_index, ["a", "b", "c"], "b", returns=1)
        self.expect(ex.find_index, ["a", "b", "c"], "c", returns=2)
        self.expect(ex.find_index, [5, 7, 5], 5, returns=0)
        self.expect(ex.find_index, ["a", "b"], "z", returns=-1)
        self.expect(ex.find_index, [], 1, returns=-1)

    def test_10_remove_duplicates(self):
        self.expect(ex.remove_duplicates, [1, 2, 1, 3, 2], returns=[1, 2, 3])
        self.expect(ex.remove_duplicates, ["b", "a", "b"], returns=["b", "a"])
        self.expect(ex.remove_duplicates, [3, 1, 2], returns=[3, 1, 2])
        self.expect(ex.remove_duplicates, [4, 4, 4], returns=[4])
        self.expect(ex.remove_duplicates, [], returns=[])

    def test_11_collatz_steps(self):
        self.expect(ex.collatz_steps, 1, returns=0)
        self.expect(ex.collatz_steps, 2, returns=1)
        self.expect(ex.collatz_steps, 6, returns=8)
        self.expect(ex.collatz_steps, 27, returns=111)


if __name__ == "__main__":
    unittest.main()
