# Lesson 5 - Classes, dataclasses, type hints

Read each section and type the examples at the Python prompt. Change them to
see what happens. Then do `questions.py` and `exercises.py`, and run the tests.

---

## 1. Classes and objects

A class describes a kind of object. An object (also called an **instance**) is
one value created from that class.

```python
class Person:
    def __init__(self, name):
        self.name = name

ada = Person("Ada")
alan = Person("Alan")

ada.name       # 'Ada'
alan.name      # 'Alan'
```

`__init__` runs when you create an instance. `self` refers to that instance,
and `self.name` stores an **attribute** on it. When you write `Person("Ada")`,
Python supplies `self`; you only supply `"Ada"`.

The two people are separate objects. Changing an attribute on one does not
change the other:

```python
ada.name = "Augusta"
ada.name       # 'Augusta'
alan.name      # 'Alan'
```

## 2. Methods and changing an object

A method is a function defined inside a class. It takes `self` as its first
parameter so it can work with that particular instance.

```python
class Counter:
    def __init__(self, start=0):
        self.value = start

    def add(self, amount):
        self.value += amount
        return self.value

    def reset(self):
        self.value = 0

counter = Counter(3)
counter.add(2)       # 5
counter.value        # 5
counter.reset()      # returns None
counter.value        # 0
```

`counter.add(2)` supplies `counter` as `self` and `2` as `amount`. A method
can change the instance, return a value, or both. If it has no `return`, it
returns `None`, just like any other function.

## 3. Methods can check inputs

Use the same `if` and `raise` you learned in earlier lessons. Check before
changing the object, so a failed operation leaves its state alone:

```python
class Wallet:
    def __init__(self, balance):
        self.balance = balance

    def spend(self, amount):
        if amount < 0 or amount > self.balance:
            raise ValueError("invalid amount")
        self.balance -= amount
        return self.balance

wallet = Wallet(20)
wallet.spend(5)       # 15
# wallet.spend(30) raises ValueError; wallet.balance stays 15
```

You can catch that exception with `try` / `except ValueError`, as in lesson 4.

## 4. Dataclasses

For a class whose main job is holding data, `@dataclass` can write the
constructor and some other methods for you. Import it first:

```python
from dataclasses import dataclass

@dataclass
class Product:
    name: str
    price: int
    stock: int = 0

pen = Product("pen", 2, 10)
book = Product("book", 12)
book.stock              # 0
pen.price               # 2
Product("book", 12) == Product("book", 12)  # True
```

The lines under `class Product` are **fields**. Their type hints say what
kind of values they are intended to hold. The generated constructor takes
them in the order written. Fields with defaults come after fields without
defaults. Two dataclass instances of the same class compare equal when their
fields are equal.

You can add methods just as you would in any other class:

```python
@dataclass
class Temperature:
    celsius: float

    def fahrenheit(self) -> float:
        return self.celsius * 9 / 5 + 32

Temperature(0).fahrenheit()    # 32.0
```

## 5. A separate list for each instance

If a dataclass needs a list that starts empty, use `field(default_factory=list)`:

```python
from dataclasses import dataclass, field

@dataclass
class Playlist:
    name: str
    songs: list[str] = field(default_factory=list)

    def add(self, song: str) -> None:
        self.songs.append(song)

first = Playlist("Morning")
second = Playlist("Evening")
first.add("Sunrise")
first.songs         # ['Sunrise']
second.songs        # []
```

`default_factory=list` calls `list()` separately for each new instance. It
does not reuse the same list. `add` changes the playlist on purpose; unlike
the earlier exercises that built new lists, changing this object's own state
is the job of the method.

## 6. Type hints

Annotations describe the types you expect for parameters and return values:

```python
def greet(name: str) -> str:
    return "Hello, " + name

def total(numbers: list[int]) -> int:
    return sum(numbers)

def find_score(name: str, scores: dict[str, int]) -> int | None:
    return scores.get(name)
```

`list[int]` means a list of integers. `dict[str, int]` means string keys and
integer values. `int | None` means either an integer or `None`. A method that
does not return a value can be annotated `-> None`.

Type hints help readers, editors, and type checkers. **Python does not enforce
them automatically at runtime**. If your program needs to reject a bad value,
write a check and raise an exception; a hint alone will not do it.

## 7. Putting it together

This example combines a dataclass, a method, and a function that works with
a list of objects:

```python
@dataclass
class OrderLine:
    item: str
    price: int
    quantity: int

    def subtotal(self) -> int:
        return self.price * self.quantity

def order_total(lines: list[OrderLine]) -> int:
    total = 0
    for line in lines:
        total += line.subtotal()
    return total

order_total([OrderLine("pen", 2, 3), OrderLine("book", 12, 1)])  # 18
order_total([])  # 0
```

## 8. Your turn

1. Replace each `...` in `questions.py`.
2. Complete the classes and functions in `exercises.py`. The docstrings say
   which methods should change the object. Leave other people's input lists
   unchanged. Add type hints where requested.
3. From inside the lesson folder, run:

```powershell
python -m unittest -f
```

Use `python -m unittest -v` to see every test.
