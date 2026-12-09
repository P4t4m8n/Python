# Lesson 3 — Dictionaries, sets, comprehensions

Same routine as before: read a section, type the examples at the `python`
prompt, change them, then do `questions.py` and `exercises.py`.

---

## 1. Dictionaries

A list finds a value by its position. A dictionary finds a value by its
**key**. Curly brackets, `key: value` pairs, commas between pairs.

```python
person = {"name": "Ada", "age": 36}
empty = {}

person["name"]     # 'Ada'
person["age"]      # 36
len(person)        # 2     number of pairs
```

Asking for a key that is not there is an error:

```python
person["email"]    # KeyError: 'email'
```

When a key may be missing, use `get`. It returns `None` instead of crashing,
or a fallback value that you choose:

```python
person.get("name")               # 'Ada'
person.get("email")              # None
person.get("email", "not set")   # 'not set'
```

`in` checks the **keys**, not the values:

```python
"name" in person     # True
"Ada" in person      # False   "Ada" is a value, not a key
```

## 2. Dictionaries can be changed

Like lists, dictionaries change in place.

```python
person = {"name": "Ada", "age": 36}

person["age"] = 37           # the key exists: replace its value
person["city"] = "London"    # the key is new: add a pair
del person["city"]           # remove a pair (KeyError if it is missing)
age = person.pop("age")      # remove a pair and get its value: age is 37
```

A key appears only once. Assigning to it again replaces the value, it never
creates a second pair.

The "two names, one list" rule from lesson 2 applies here too:

```python
a = {"x": 1}
b = a              # b is NOT a copy
b["y"] = 2
a                  # {'x': 1, 'y': 2}   a changed too

c = a.copy()       # a separate dictionary
c["z"] = 3         # a is not affected
```

So a function that receives a dictionary receives the caller's dictionary
itself. The tests in this lesson fail if you change one you were given.

## 3. Looping over a dictionary

A plain `for` gives you the keys:

```python
scores = {"Ada": 90, "Alan": 85}

for name in scores:
    print(name)                  # Ada, then Alan
```

`values()` gives the values, and `items()` gives both as tuples that you
unpack, the same way as with `enumerate`:

```python
for score in scores.values():
    print(score)                 # 90, then 85

for name, score in scores.items():
    print(name, score)           # Ada 90, then Alan 85
```

Wrap them in `list()` to see them all at once:

```python
list(scores.keys())      # ['Ada', 'Alan']
list(scores.values())    # [90, 85]
list(scores.items())     # [('Ada', 90), ('Alan', 85)]
```

A dictionary keeps its pairs in the order they were added.

## 4. Two dictionary patterns

**Count**: one key per thing you see, the value is how many times.

```python
counts = {}
for letter in "banana":
    counts[letter] = counts.get(letter, 0) + 1
# counts is {'b': 1, 'a': 3, 'n': 2}
```

`counts.get(letter, 0)` is the count so far, or 0 the first time a letter
shows up. That is why `get` with a fallback is so useful: no `if` needed.

The same line works when you add an amount instead of 1. Here a list of
deliveries is added to a copy of the stock, so the original stays as it was:

```python
stock = {"pen": 5, "book": 2}
deliveries = [("pen", 10), ("bag", 4)]

new_stock = stock.copy()
for item, amount in deliveries:
    new_stock[item] = new_stock.get(item, 0) + amount
# new_stock is {'pen': 15, 'book': 2, 'bag': 4}
# stock is still {'pen': 5, 'book': 2}
```

"pen" was already there, so 10 is added to its 5. "bag" is new, so it starts
from 0. "book" has no delivery, so it keeps its value.

**Group**: one key per group, the value is a list of what belongs to it.

```python
groups = {}
for name in ["Ada", "Alan", "Bob"]:
    first = name[0]
    if first not in groups:
        groups[first] = []           # first time: start an empty list
    groups[first].append(name)
# groups is {'A': ['Ada', 'Alan'], 'B': ['Bob']}
```

## 5. Sets

A set holds values with no repeats and no order. Curly brackets, but no
colons.

```python
colors = {"red", "blue", "red"}
len(colors)          # 2       the second "red" is dropped
"red" in colors      # True
```

Because there is no order, there is no `colors[0]`, and you must not rely on
the order a set is printed in.

The empty set is written `set()`. `{}` is already taken: it is an empty
dictionary.

`set(...)` turns a list into a set, which removes the repeats. `sorted(...)`
turns a set back into an ordered list:

```python
set([3, 1, 3])           # {1, 3}
sorted({3, 1, 2})        # [1, 2, 3]   a list
```

An empty set counts as false, like an empty list or an empty string.

Add and remove:

```python
colors.add("green")
colors.discard("purple")     # no error if it is not there
```

Sets can be combined. Each of these makes a **new** set:

```python
a = {1, 2, 3}
b = {3, 4}

a | b        # {1, 2, 3, 4}   union: in either
a & b        # {3}            intersection: in both
a - b        # {1, 2}         difference: in a but not in b
```

Use a list when order or repeats matter. Use a set when you only care
whether something is in it.

## 6. List comprehensions

"Build a new list" from lesson 2 is so common that Python has a short form
for it. This loop:

```python
squares = []
for n in range(5):
    squares.append(n * n)
```

is the same as this comprehension:

```python
squares = [n * n for n in range(5)]
# [0, 1, 4, 9, 16]
```

Read it as: "`n * n`, for each `n` in `range(5)`".

An `if` at the end keeps only some of the items:

```python
evens = [n for n in range(8) if n % 2 == 0]
# [0, 2, 4, 6]

names = ["ada", "bob", "alan"]
[name.upper() for name in names if name[0] == "a"]
# ['ADA', 'ALAN']
```

A comprehension always makes a new list, so the original is untouched. When
the body needs several steps, a normal loop is easier to read. Use that.

## 7. Set and dictionary comprehensions

Curly brackets give a set. Repeats disappear as usual:

```python
{len(word) for word in ["hi", "cat", "dog"]}
# {2, 3}
```

Curly brackets with `key: value` give a dictionary:

```python
{word: len(word) for word in ["hi", "python"]}
# {'hi': 2, 'python': 6}
```

To filter or change an existing dictionary, loop over its `items()`:

```python
prices = {"pen": 2, "book": 12, "bag": 30}

{name: price for name, price in prices.items() if price > 10}
# {'book': 12, 'bag': 30}

{name: price * 2 for name, price in prices.items()}
# {'pen': 4, 'book': 24, 'bag': 60}
```

---

## 8. Your turn

1. `questions.py`: replace each `...`. Dictionaries and sets both use `{ }`,
   and the empty set is `set()`.
2. `exercises.py`: write each function.
3. Check yourself:

```powershell
cd lesson_03_dictionaries_sets_comprehensions
python -m unittest -f
```

Or one part at a time:

```powershell
python -m unittest -v test_lesson.Test1Questions
python -m unittest -v test_lesson.Test2Exercises
```
