"""
Lesson 2 - Exercises

Write the body of each function.

Rules:
- Use `return`, not `print`.
- Do NOT change a list you are given. Build a new one and return it.
  The tests check this.
- Do not rename the functions or their parameters.

They get harder as you go. Do them in order.
"""


def first_and_last(items):
    """Return a tuple with the first and the last item.

    The list always has at least one item.

    first_and_last([1, 2, 3])  -> (1, 3)
    first_and_last(["a"])      -> ("a", "a")
    """
    return (items[0], items[-1])


def average(numbers):
    """Return the average of the numbers. Return 0 for an empty list.

    average([1, 2, 3])  -> 2.0
    average([1, 2])     -> 1.5
    average([])         -> 0
    """
    arrayLength = len(numbers)
    if arrayLength == 0:
        return 0
    sum = 0

    for num in numbers:
        sum += num
    return sum / arrayLength


def count_long_words(words, min_length):
    """Return how many words have at least `min_length` characters.

    count_long_words(["a", "bob", "alice"], 3)  -> 2
    count_long_words(["hi", "yo"], 5)           -> 0
    """

    ans = 0
    for word in words:
        if len(word) >= min_length:
            ans += 1
        else:
            continue
    return ans


def evens(numbers):
    """Return a new list with only the even numbers, in the same order.

    evens([1, 2, 3, 4])  -> [2, 4]
    evens([1, 3])        -> []
    """
    return [num for num in numbers if num % 2 == 0]


def add_item(items, item):
    """Return a NEW list: the given items with `item` added at the end.

    The list that was passed in must stay exactly as it was.

    add_item([1, 2], 3)  -> [1, 2, 3]
    add_item([], "a")    -> ["a"]
    """
    return [*items, item]


def reverse_words(sentence):
    """Return the sentence with its words in reverse order.

    Words are separated by one space.

    reverse_words("hello big world")  -> "world big hello"
    reverse_words("one")              -> "one"
    """

    return " ".join(sentence.split()[::-1])


def running_total(numbers):
    """Return a list where each item is the sum of all numbers up to that point.

    running_total([1, 2, 3])     -> [1, 3, 6]
    running_total([2, -2, 10])   -> [2, 0, 10]
    running_total([])            -> []
    """
    newList = []
    idx = 1
    for i in numbers:
        tempList = numbers[0:idx]
        arraySum = sum(tempList)
        newList.append(arraySum)
        idx += 1

    return newList


def numbered(items):
    """Return a list of strings: each item with its number in front, from 1.

    numbered(["apples", "pears"])  -> ["1. apples", "2. pears"]
    numbered([])                   -> []
    """
    return [f"{index+1}. {item}" for index, item in enumerate(items)]


def find_index(items, target):
    """Return the position of the first item equal to `target`.

    Return -1 if it is not in the list.

    find_index(["a", "b", "c"], "b")  -> 1
    find_index([5, 7, 5], 5)          -> 0
    find_index(["a", "b"], "z")       -> -1
    """
    return next((i for i, n in enumerate(items) if n == target), -1)


def remove_duplicates(items):
    """Return a new list without repeated items.

    Keep the first time each item appears, and keep the original order.

    remove_duplicates([1, 2, 1, 3, 2])  -> [1, 2, 3]
    remove_duplicates(["b", "a", "b"])  -> ["b", "a"]
    """
    return list(dict.fromkeys(items))


def collatz_steps(n):
    """Challenge: count the steps it takes to reach 1.

    One step is:
      - if n is even, n becomes n // 2
      - if n is odd,  n becomes 3 * n + 1
    Repeat until n is 1. You do not know the number of steps in advance,
    so this is a job for `while`.

    collatz_steps(1)  -> 0
    collatz_steps(2)  -> 1      (2 -> 1)
    collatz_steps(6)  -> 8      (6 -> 3 -> 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1)
    """
    steps = 0
    value = n

    while value != 1:
        if value % 2 == 0:
            value = value // 2
        else:
            value = 3 * value + 1
        steps += 1

    return steps
