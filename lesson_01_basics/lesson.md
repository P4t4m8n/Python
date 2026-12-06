# Lesson 1 — Values, strings, decisions, functions

**How to study this lesson**

1. Open a terminal and type `python`. You get a `>>>` prompt (the "REPL").
   Anything you type there runs immediately. Type `exit()` to leave.
2. Read one section, then **type the examples yourself** at the prompt and
   change them to see what happens. Typing beats reading.
3. When you finish reading, do `questions.py`, then `exercises.py`.
4. Check yourself with the tests (see the last section).

---

## 1. Values and variables

A variable is a name that points at a value. You create it by assigning with `=`.

```python
age = 30            # int   (whole number)
price = 19.99       # float (decimal number)
name = "Ada"        # str   (text)
is_admin = True     # bool  (True or False, capital first letter)
nothing = None      # None  (means "no value")
```

- You do not declare a type. Python works it out from the value.
- Ask for the type with `type(age)`, which gives `<class 'int'>`.
- Names use `snake_case`: `user_name`, not `userName`.
- `#` starts a comment. Python ignores the rest of the line.

## 2. Numbers

| Operator | Meaning              | Example   | Result |
|----------|----------------------|-----------|--------|
| `+ - *`  | add, subtract, times | `3 * 4`   | `12`   |
| `/`      | division             | `9 / 2`   | `4.5`  |
| `//`     | division, rounded down | `9 // 2` | `4`   |
| `%`      | remainder            | `9 % 2`   | `1`    |
| `**`     | power                | `3 ** 2`  | `9`    |

Two things that surprise people:

- `/` **always** gives a float, even when it divides evenly: `8 / 2` is `4.0`, not `4`.
- `%` is how you test "divisible by": `n % 3 == 0` is `True` when 3 divides `n`.

## 3. Strings

Text goes in quotes. Single or double quotes are the same.

```python
word = "Python"

len(word)          # 6          number of characters
word + "!"         # 'Python!'  + joins strings
"ha" * 3           # 'hahaha'   * repeats a string
```

**Indexing** picks one character. Counting starts at 0. Negative numbers count from the end.

```python
word[0]            # 'P'
word[1]            # 'y'
word[-1]           # 'n'   last character
```

**Slicing** picks a range: `[start:end]`. The start is included, the end is **not**.

```python
word[0:2]          # 'Py'    positions 0 and 1
word[2:]           # 'thon'  from 2 to the end
word[:3]           # 'Pyt'   from the start up to (not including) 3
```

**Methods** are functions that belong to a value. You call them with a dot.

```python
"hello".upper()            # 'HELLO'
"HeLLo".lower()            # 'hello'
"  hi  ".strip()           # 'hi'     removes spaces at both ends
"a-b".replace("-", "+")    # 'a+b'
"  Hi ".strip().upper()    # 'HI'     you can chain them
```

Strings cannot be changed in place. A method gives you a **new** string:

```python
name = "ada"
name.upper()       # gives 'ADA', but name is still 'ada'
name = name.upper()   # now name is 'ADA'
```

**f-strings** put values inside text. Put `f` before the quote and the value in `{}`.

```python
name = "Ada"
age = 36
f"{name} is {age}"          # 'Ada is 36'
f"Next year: {age + 1}"     # 'Next year: 37'   any expression works

price = 7.5
f"${price:.2f}"             # '$7.50'   :.2f means 2 digits after the dot
```

## 4. Converting between types

Python never guesses a conversion for you. `"5" + 5` is an error (`TypeError`).
You convert on purpose:

```python
int("5")        # 5        text to whole number
float("2.5")    # 2.5      text to decimal
str(5)          # '5'      number to text
"5" + str(5)    # '55'
int("5") + 5    # 10
```

## 5. Comparisons and logic

Comparisons give a `bool`:

```python
5 > 3        # True
5 == 5       # True    == compares.  = assigns.  Different things!
5 != 5       # False   "not equal"
"a" == "A"   # False   case matters
```

Combine them with the words `and`, `or`, `not`:

```python
age = 20
age >= 18 and age < 65     # True   both sides must be True
age < 18 or age >= 65      # False  at least one side must be True
not age >= 18              # False  flips the result
```

**Truthiness**: every value counts as true or false when used as a condition.
These count as false: `0`, `0.0`, `""` (empty string), `None`, `False`.
Almost everything else counts as true, including `"0"` and `" "`, because
they are non-empty strings. `bool(x)` shows you which way a value goes.

## 6. Decisions: if / elif / else

```python
temperature = 25

if temperature > 30:
    print("hot")
elif temperature > 15:
    print("nice")
else:
    print("cold")
```

- The line ends with `:` and the block under it is **indented 4 spaces**.
  Indentation is not decoration in Python. It is how Python knows what is
  inside the `if`. There are no `{ }`.
- Python checks from the top and runs **only the first** branch that is true.
  Here 25 is not `> 30`, it is `> 15`, so it prints `nice` and skips the rest.
  This means the order of your checks matters.
- `elif` and `else` are optional.

## 7. Functions

A function is a named piece of code you can run again with different inputs.

```python
def add(a, b):
    return a + b

result = add(2, 3)     # result is 5
```

- `def` starts it, `a` and `b` are **parameters**, the indented block is the body.
- `return` sends a value back to whoever called the function, and the
  function stops right there.

**`print` vs `return`** is the most common beginner mix-up:

```python
def show_double(x):
    print(x * 2)       # only displays text on the screen

def get_double(x):
    return x * 2       # hands the value back

a = show_double(4)     # prints 8, but a is None
b = get_double(4)      # prints nothing, b is 8
```

A function with no `return` gives back `None`. The tests in this course check
what your functions **return**, so use `return`, not `print`.

Because `return` stops the function, you often do not need `else`:

```python
def sign(n):
    if n < 0:
        return "negative"
    if n == 0:
        return "zero"
    return "positive"      # only reached if nothing above returned
```

**Default values** make a parameter optional:

```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

greet("Ada")              # 'Hello, Ada!'
greet("Ada", "Welcome")   # 'Welcome, Ada!'
```

Functions can call other functions:

```python
def area(width, height):
    return width * height

def describe(width, height):
    return f"Area is {area(width, height)}"
```

---

## 8. Your turn

1. Open `questions.py` and replace each `...` with your answer.
2. Open `exercises.py` and write the body of each function.
3. Check yourself. In a terminal:

```powershell
cd lesson_01_basics
python -m unittest -f
```

`-f` stops at the first problem, so you fix one thing at a time and run it again.
To see the full list of what passes and fails, use `-v` instead:

```powershell
python -m unittest -v
```

To run only one part:

```powershell
python -m unittest -v test_lesson.Test1Questions
python -m unittest -v test_lesson.Test2Exercises
```

**Reading the result**

- `OK` at the bottom means everything passed.
- `FAIL` means your code ran but gave the wrong answer. The message says what
  was called, what came back, and what was expected.
- `ERROR` means your code crashed. Read the **last line** first: it names the
  problem (`NameError`, `TypeError`, `SyntaxError`...), and the lines above it
  show where in your file it happened.
