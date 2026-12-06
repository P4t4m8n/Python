"""
Lesson 3 - Exercises

Write the body of each function.

Rules:
- Use `return`, not `print`.
- `pass` means "do nothing". Delete it and put your code there.
- Do NOT change a list or dictionary you are given. Build a new one and
  return it. The tests check this.
- Do not rename the functions or their parameters.

They get harder as you go. Do them in order.
"""


def get_score(scores, name):
    """Return the score for `name`, or 0 if the name is missing.

    get_score({"Ada": 90}, "Ada")    -> 90
    get_score({"Ada": 90}, "Mina")   -> 0
    """
    pass


def count_words(words):
    """Return a dictionary with each word and its number of appearances.

    Words are case-sensitive.

    count_words(["red", "blue", "red"])  -> {"red": 2, "blue": 1}
    count_words([])                      -> {}
    """
    pass


def has_common_item(first, second):
    """Return True if the two lists share at least one item.

    has_common_item([1, 2], [2, 3])  -> True
    has_common_item(["a"], ["b"])    -> False
    """
    pass


def unique_sorted(numbers):
    """Return the distinct numbers in ascending order.

    unique_sorted([3, 1, 3, 2])  -> [1, 2, 3]
    unique_sorted([])            -> []
    """
    pass


def squares(numbers):
    """Return a new list containing the square of each number.

    squares([2, -3, 4])  -> [4, 9, 16]
    squares([])          -> []
    """
    pass


def long_words(words, min_length):
    """Return the words with at least `min_length` characters.

    Keep the original order and repeated words.

    long_words(["a", "cat", "python"], 3)  -> ["cat", "python"]
    long_words(["hi", "yo"], 5)            -> []
    """
    pass


def word_lengths(words):
    """Return a dictionary mapping each word to its length.

    If a word appears more than once, it appears once in the result.

    word_lengths(["hi", "python"])  -> {"hi": 2, "python": 6}
    word_lengths([])                -> {}
    """
    pass


def passing_scores(scores, minimum):
    """Return a new dictionary containing scores at least `minimum`.

    passing_scores({"Ada": 90, "Mina": 72}, 80)  -> {"Ada": 90}
    passing_scores({}, 50)                       -> {}
    """
    pass


def merge_counts(first, second):
    """Return combined counts without changing either input dictionary.

    Keys found in only one dictionary keep that dictionary's count.

    merge_counts({"red": 2}, {"red": 1, "blue": 3})
        -> {"red": 3, "blue": 3}
    """
    pass


def group_by_length(words):
    """Return words grouped by their length, keeping their original order.

    group_by_length(["a", "to", "be", "cat"])
        -> {1: ["a"], 2: ["to", "be"], 3: ["cat"]}
    group_by_length([])  -> {}
    """
    pass
