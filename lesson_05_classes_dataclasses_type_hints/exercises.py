"""
Lesson 5 - Exercises

Complete the classes and functions below. Replace each `pass` with your code.
Do not rename the given classes, methods, functions, or parameters.

Use `return`, not `print`. Methods may change their own object's attributes
when the description asks them to. Do not change lists supplied by callers.
"""

from dataclasses import dataclass, field


class Greeter:
    """Store a name and make a greeting."""

    def __init__(self, name):
        """Store name in the instance's `name` attribute."""
        self.name = name

    def greet(self):
        """Return 'Hello, NAME!' using the instance's name.

        Greeter("Ada").greet() -> "Hello, Ada!"
        """
        return f"Hello, {self.name}!"


class Counter:
    """A counter with its own value."""

    value: int

    def __init__(self, start=0):
        """Set the instance's `value` to start."""
        self.value = start

    def add(self, amount):
        """Add amount to value and return the new value."""
        self.value += amount
        return self.value

    def reset(self):
        """Set value to 0. Return None."""
        self.value = 0
        return None


class BankAccount:
    """A simple account with a balance."""

    def __init__(self, balance):
        """Set the instance's `balance` to balance."""
        self.balance = balance

    def withdraw(self, amount):
        """Subtract amount and return the new balance.

        Raise ValueError if amount is negative or exceeds the balance.
        A failed withdrawal must not change the balance.
        """
        if amount < 0 or amount > self.balance:
            raise ValueError

        self.balance -= amount
        return self.balance


@dataclass
class Product:
    """Make this a dataclass with these fields, in order:

    name: str, price: int, stock: int (default 0).


    Product("pen", 2, 5).stock -> 5
    Product("book", 12).stock  -> 0
    """

    name: str
    price: int
    stock: int = 0


@dataclass
class ShoppingList:
    """Make this a dataclass with these fields, in order:

    name: str; items: list[str], a new empty list by default.
    """

    name: str
    items: list[str] = field(default_factory=list)

    def add(self, item: str) -> None:
        """Add item to this instance's items. Return None."""
        self.items.append(item)
        return None


@dataclass
class OrderLine:
    item: str
    price: int
    quantity: int

    def subtotal(self) -> int:
        """Return price multiplied by quantity."""
        return self.price * self.quantity


def order_total(lines: list[OrderLine]) -> int:
    """Return the sum of the subtotals of the order lines.

    order_total([OrderLine("pen", 2, 3), OrderLine("book", 12, 1)]) -> 18
    order_total([]) -> 0
    """
    total = 0
    for line in lines:
        total += line.subtotal()
    return total


def double_all(numbers:list[int]) -> list[int]:
    """Return a new list with every number doubled, in the same order.

    Add type hints: numbers is a list of integers; the return is also a list
    of integers.

    double_all([1, -2, 3]) -> [2, -4, 6]
    double_all([]) -> []
    """
    double_numbers: list[int] = []

    for num in numbers:
        double_numbers.append(num * 2)
    return double_numbers
