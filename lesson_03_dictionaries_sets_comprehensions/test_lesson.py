"""
Tests for lesson 3. Run from inside this folder:

    python -m unittest -f     stop at the first problem
    python -m unittest -v     show every test

You do not need to edit this file.
"""

import copy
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
        self.check(
            "q1",
            {"name": "Ada", "age": 36}["name"],
            "Lesson section 1: square brackets look up the value stored under a key.",
        )

    def test_q02(self):
        self.check(
            "q2",
            len({"a": 1, "b": 2, "c": 3}),
            "Lesson section 1: len counts the pairs.",
        )

    def test_q03(self):
        self.check(
            "q3",
            "age" in {"name": "Ada", "age": 36},
            "Lesson section 1: `in` checks the keys.",
        )

    def test_q04(self):
        self.check(
            "q4",
            "Ada" in {"name": "Ada"},
            "Lesson section 1: `in` checks the keys. Is \"Ada\" a key or a value?",
        )

    def test_q05(self):
        self.check(
            "q5",
            {"name": "Ada"}.get("age"),
            "Lesson section 1: what does get return when the key is missing?",
        )

    def test_q06(self):
        self.check(
            "q6",
            {"name": "Ada"}.get("age", 0),
            "Lesson section 1: the second argument of get is the fallback.",
        )

    def test_q07(self):
        scores = {"Ada": 90}
        scores["Mina"] = 95
        self.check(
            "q7",
            scores,
            "Lesson section 2: assigning to a new key adds a pair.",
        )

    def test_q08(self):
        self.check(
            "q8",
            list({"a": 1, "b": 2}.keys()),
            "Lesson section 3: keys() gives the keys, and list() makes a list of them.",
        )

    def test_q09(self):
        self.check(
            "q9",
            len({1, 2, 2, 3}),
            "Lesson section 5: a set keeps each value only once.",
        )

    def test_q10(self):
        self.check(
            "q10",
            4 in {2, 4, 6},
            "Lesson section 5: `in` checks whether the value is in the set.",
        )

    def test_q11(self):
        self.check(
            "q11",
            set(),
            "Lesson section 5: {} is an empty dictionary. How is the empty set written?",
        )

    def test_q12(self):
        self.check(
            "q12",
            {1, 2} | {2, 3},
            "Lesson section 5: | gives everything that is in either set.",
        )

    def test_q13(self):
        self.check(
            "q13",
            {1, 2} & {2, 3},
            "Lesson section 5: & gives only what is in both sets. The answer is still a set.",
        )

    def test_q14(self):
        self.check(
            "q14",
            {1, 2, 3} - {2},
            "Lesson section 5: - removes what is in the right set from the left one.",
        )

    def test_q15(self):
        self.check(
            "q15",
            [n * n for n in range(4)],
            "Lesson section 6: range(4) is 0, 1, 2, 3. Square each one.",
        )

    def test_q16(self):
        self.check(
            "q16",
            {word: len(word) for word in ["hi", "python"]},
            "Lesson section 7: each word becomes a key, its length becomes the value.",
        )


class Test2Exercises(unittest.TestCase):
    def expect(self, func, *args, returns):
        call = f"{func.__name__}({', '.join(repr(a) for a in args)})"
        used_args = copy.deepcopy(args)
        result = func(*used_args)

        if used_args != args:
            changed = ", ".join(repr(a) for a in used_args)
            self.fail(
                f"{call} changed what it was given (it is now {changed}). "
                "Build a new list or dictionary and return that instead."
            )

        if type(result) is type(returns) and result == returns:
            return
        note = ""
        if result is None:
            note = " (None means the function did not `return` anything)"
        self.fail(f"{call} returned {result!r}, but it should return {returns!r}{note}")

    def test_01_get_score(self):
        self.expect(ex.get_score, {"Ada": 90}, "Ada", returns=90)
        self.expect(ex.get_score, {"Ada": 90, "Mina": 72}, "Mina", returns=72)
        self.expect(ex.get_score, {"Ada": 90}, "Mina", returns=0)
        self.expect(ex.get_score, {}, "Mina", returns=0)

    def test_02_count_words(self):
        self.expect(
            ex.count_words, ["red", "blue", "red"], returns={"red": 2, "blue": 1}
        )
        self.expect(ex.count_words, ["a", "a", "a"], returns={"a": 3})
        self.expect(ex.count_words, ["Red", "red"], returns={"Red": 1, "red": 1})
        self.expect(ex.count_words, [], returns={})

    def test_03_has_common_item(self):
        self.expect(ex.has_common_item, [1, 2], [2, 3], returns=True)
        self.expect(ex.has_common_item, ["a", "b"], ["c", "b", "a"], returns=True)
        self.expect(ex.has_common_item, ["a"], ["b"], returns=False)
        self.expect(ex.has_common_item, [1, 2], [], returns=False)
        self.expect(ex.has_common_item, [], [], returns=False)

    def test_04_unique_sorted(self):
        self.expect(ex.unique_sorted, [3, 1, 3, 2], returns=[1, 2, 3])
        self.expect(ex.unique_sorted, [5, 5, 5], returns=[5])
        self.expect(ex.unique_sorted, [2, -1, 0, -1], returns=[-1, 0, 2])
        self.expect(ex.unique_sorted, [], returns=[])

    def test_05_squares(self):
        self.expect(ex.squares, [2, -3, 4], returns=[4, 9, 16])
        self.expect(ex.squares, [1, 1], returns=[1, 1])
        self.expect(ex.squares, [], returns=[])

    def test_06_long_words(self):
        self.expect(
            ex.long_words, ["a", "cat", "python"], 3, returns=["cat", "python"]
        )
        self.expect(ex.long_words, ["cat", "a", "cat"], 3, returns=["cat", "cat"])
        self.expect(ex.long_words, ["hi", "yo"], 5, returns=[])
        self.expect(ex.long_words, [], 1, returns=[])

    def test_07_word_lengths(self):
        self.expect(ex.word_lengths, ["hi", "python"], returns={"hi": 2, "python": 6})
        self.expect(ex.word_lengths, ["hi", "hi"], returns={"hi": 2})
        self.expect(ex.word_lengths, [], returns={})

    def test_08_passing_scores(self):
        self.expect(
            ex.passing_scores, {"Ada": 90, "Mina": 72}, 80, returns={"Ada": 90}
        )
        self.expect(
            ex.passing_scores,
            {"Ada": 90, "Mina": 72, "Lin": 80},
            80,
            returns={"Ada": 90, "Lin": 80},
        )
        self.expect(ex.passing_scores, {"Ada": 10}, 50, returns={})
        self.expect(ex.passing_scores, {}, 50, returns={})

    def test_09_merge_counts(self):
        self.expect(
            ex.merge_counts,
            {"red": 2},
            {"red": 1, "blue": 3},
            returns={"red": 3, "blue": 3},
        )
        self.expect(
            ex.merge_counts,
            {"a": 1, "b": 2},
            {"c": 3},
            returns={"a": 1, "b": 2, "c": 3},
        )
        self.expect(ex.merge_counts, {}, {"blue": 2}, returns={"blue": 2})
        self.expect(ex.merge_counts, {"red": 1}, {}, returns={"red": 1})
        self.expect(ex.merge_counts, {}, {}, returns={})

    def test_10_group_by_length(self):
        self.expect(
            ex.group_by_length,
            ["a", "to", "be", "cat"],
            returns={1: ["a"], 2: ["to", "be"], 3: ["cat"]},
        )
        self.expect(
            ex.group_by_length,
            ["be", "a", "to", "be"],
            returns={2: ["be", "to", "be"], 1: ["a"]},
        )
        self.expect(ex.group_by_length, ["hello"], returns={5: ["hello"]})
        self.expect(ex.group_by_length, [], returns={})


if __name__ == "__main__":
    unittest.main()
