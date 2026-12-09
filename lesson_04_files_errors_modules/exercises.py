"""
Lesson 4 - Exercises

Write the body of each function.

Rules:
- Use `return`, not `print`.
- `pass` means "do nothing". Delete it and put your code there.
- Open files with `with` and `encoding="utf-8"`.
- Do NOT change a list you are given.
- Do not rename the functions or their parameters.
- Two exercises need an `import`. Imports go at the top of the file, right
-under this text.

They get harder as you go. Do them in order.
"""

# Your imports go here.
import math
import shop


def to_int(text, default=0):
    """Return the text as a whole number.

    If the text is not a whole number, return `default`.

    to_int("42")       -> 42
    to_int("abc")      -> 0
    to_int("abc", -1)  -> -1
    to_int("3.5")      -> 0
    """
    try:
        return int(text)
    except ValueError:
        return default


def safe_divide(a, b):
    """Return a divided by b. Return None if b is 0.

    safe_divide(10, 2)  -> 5.0
    safe_divide(7, 2)   -> 3.5
    safe_divide(1, 0)   -> None
    """
    try:
        return a / b
    except ZeroDivisionError:
        return None


def withdraw(balance, amount):
    """Return the balance that is left after taking out `amount`.

    Raise a ValueError if the amount is negative, or if it is more than
    the balance.

    withdraw(100, 30)   -> 70
    withdraw(100, 100)  -> 0
    withdraw(100, 150)  -> raises ValueError
    withdraw(100, -5)   -> raises ValueError
    """
    new_value = balance - amount

    if new_value < 0 or amount < 0:
        raise ValueError
    return new_value


def sum_valid(texts):
    """Return the sum of the texts that are whole numbers. Skip the others.

    sum_valid(["1", "x", "3"])      -> 4
    sum_valid(["10", "-4", "2.5"])  -> 6
    sum_valid(["a", "b"])           -> 0
    sum_valid([])                   -> 0
    """
    total = 0
    for text in texts:
        try:
            total += int(text)
        except ValueError:
            continue
    return total


def count_lines(path):
    """Return the number of lines in the file.

    If colors.txt holds these three lines:
        red
        green
        blue
    count_lines("colors.txt")  -> 3

    An empty file has 0 lines.
    """
    with open(path, "r", encoding="utf-8") as file:
        return len(file.read().splitlines())


def read_numbers(path):
    """Return the numbers in the file as a list.

    The file holds one whole number on every line.

    If numbers.txt holds:
        3
        10
        7
    read_numbers("numbers.txt")  -> [3, 10, 7]

    An empty file gives [].
    """
    numbers = []
    with open(path, "r", encoding="utf-8") as file:
        text = file.read().splitlines()
        for line in text:
            numbers.append(int(line))

    return numbers


def write_lines(path, lines):
    """Write each string in `lines` to the file, on a line of its own.

    Every line ends with a newline, also the last one. Whatever the file
    held before is replaced. Return the number of lines written.

    write_lines("out.txt", ["red", "green"])  -> 2
    and out.txt then holds:
        red
        green

    write_lines("out.txt", [])  -> 0
    and out.txt is then empty.
    """
    with open(path, "w", encoding="utf-8") as file:
        for line in lines:
            file.write(line + "\n")
        return len(lines)


def first_line(path):
    """Return the first line of the file, without the newline at its end.

    Return None if the file does not exist, or if it is empty.

    If notes.txt holds:
        hello
        world
    first_line("notes.txt")    -> "hello"
    first_line("missing.txt")  -> None
    """
    try:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read()
            if len(text.splitlines()) <= 0:
                return None
            return text.splitlines()[0]
    except FileNotFoundError:
        return None
  


def circle_area(radius):
    """Return the area of a circle: pi times the radius squared.

    Use `pi` from the `math` module.

    circle_area(1)  -> 3.141592653589793
    circle_area(2)  -> 12.566370614359172
    circle_area(0)  -> 0.0
    """
    return radius**2 * math.pi


def order_total(items):
    """Return the total price of the items.

    The prices are in the `shop` module in this folder. Items that the
    shop does not sell are skipped.

    order_total(["pen", "book", "pen"])  -> 16
    order_total(["pen", "car"])          -> 2
    order_total([])                      -> 0
    """
    total = 0
    for item in items:
        try:
            total += shop.price_of(item)
        except KeyError:
            continue
    return total


def load_scores(path):
    """Challenge: read scores from a file into a dictionary.

    Every line holds a name, a comma and a score.

    If scores.txt holds:
        Ada,90
        Alan,85
    load_scores("scores.txt")  -> {"Ada": 90, "Alan": 85}

    - The scores in the dictionary are whole numbers, not strings.
    - A line whose score is not a whole number is skipped.
    - If the file does not exist, return {}.
    """
    scores = {}
    try:
        with open(path, "r", encoding="utf-8") as file:
            scores_file = file.read()
            scores_splitfile = scores_file.splitlines()
            for line in scores_splitfile:
                name, score = line.split(",")
                try:
                    num = int(score)
                    scores[name] = num
                except ValueError:
                    continue
    except FileNotFoundError:
        return scores
    return scores
