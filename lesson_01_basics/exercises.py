"""
Lesson 1 - Exercises

Write the body of each function. The text in triple quotes under each `def`
describes what it must do and shows examples.

Rules:
- Use `return`, not `print`. The tests check the returned value.
- `pass` means "do nothing". Delete it and put your code there.
- Do not rename the functions or their parameters.

They get harder as you go. Do them in order.
"""


def calculate_total(price, quantity):
    """Return the price multiplied by the quantity.

    calculate_total(5, 3)    -> 15
    calculate_total(2.5, 4)  -> 10.0
    """
    return price * quantity


def full_name(first, last):
    """Return the first and last name joined with one space.

    full_name("Ada", "Lovelace")  -> "Ada Lovelace"
    """
    return f"{first} {last}"


def shout(text):
    """Return the text without spaces at the ends, in capitals, with "!" added.

    shout("hello")       -> "HELLO!"
    shout("  watch out ")  -> "WATCH OUT!"
    """
    return "".join(text.upper().strip()) + "!"


def initials(first, last):
    """Return the first letter of each name, in capitals, each followed by a dot.

    initials("Ada", "Lovelace")  -> "A.L."
    initials("alan", "turing")   -> "A.T."
    """
    return f"{first[0].upper()}.{last[0].upper()}."


def celsius_to_fahrenheit(celsius):
    """Convert a temperature. The formula is: celsius * 9 / 5 + 32

    celsius_to_fahrenheit(0)    -> 32.0
    celsius_to_fahrenheit(100)  -> 212.0
    """
    return celsius * 9 / 5 + 32


def is_even(number):
    """Return True if the number is even, otherwise False.

    is_even(4)  -> True
    is_even(7)  -> False
    """
    return number % 2 == 0


def grade(score):
    """Return the letter grade for a score.

    90 or more  -> "A"
    80 or more  -> "B"
    70 or more  -> "C"
    below 70    -> "F"

    grade(95)  -> "A"
    grade(80)  -> "B"
    grade(12)  -> "F"
    """
    match score:
        case s if s >= 90:
            return "A"
        case s if s >= 80:
            return "B"
        case s if s >= 70:
            return "C"
        case _:
            return "F"


def apply_discount(price, percent=0):
    """Return the price after taking `percent` percent off.

    If no percent is given, the price is unchanged.

    apply_discount(200, 25)  -> 150.0
    apply_discount(80, 10)   -> 72.0
    apply_discount(50)       -> 50
    """
    return price * (1 - percent / 100)


def fizzbuzz(number):
    """A classic interview exercise.

    Divisible by both 3 and 5  -> return "FizzBuzz"
    Divisible by 3             -> return "Fizz"
    Divisible by 5             -> return "Buzz"
    Anything else              -> return the number as a string

    fizzbuzz(9)   -> "Fizz"
    fizzbuzz(10)  -> "Buzz"
    fizzbuzz(30)  -> "FizzBuzz"
    fizzbuzz(7)   -> "7"
    """
    if number % 3 == 0 and number % 5 == 0:
        return "FizzBuzz"
    if number % 3 == 0:
        return "Fizz"
    if number % 5 == 0:
        return "Buzz"

    return f"{number}"


def describe_order(item, price, quantity):
    """Challenge: return a one-line receipt.

    The total must always show 2 digits after the dot.
    Reuse calculate_total() from above instead of multiplying again.

    describe_order("Coffee", 2.5, 3)  -> "3 x Coffee = $7.50"
    describe_order("Book", 12, 1)     -> "1 x Book = $12.00"
    """
    return f"{quantity} x {item} = ${quantity*price:.2f}"
