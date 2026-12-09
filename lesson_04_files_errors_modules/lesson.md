# Lesson 4 — Files, errors, modules

Same routine: read a section, type the examples at the `python` prompt,
change them, then do `questions.py` and `exercises.py`.

Two things are different this time:

- Start `python` from **inside this folder** (`cd lesson_04_files_errors_modules`
  first). Some examples create files, and section 7 imports `shop.py`, which
  lives here.
- The examples create `notes.txt`, `scores.txt` and `numbers.txt`. Delete
  them when you are done.

---

## 1. Errors have names

When Python cannot do what you asked, it stops and reports an error. The
proper word is that it **raises an exception**. Every kind has a name:

| Code                    | Error               | Meaning                          |
|-------------------------|---------------------|----------------------------------|
| `int("abc")`            | `ValueError`        | right type, but a bad value      |
| `"5" + 5`               | `TypeError`         | wrong type                       |
| `[1, 2][5]`             | `IndexError`        | no such position                 |
| `{"a": 1}["b"]`         | `KeyError`          | no such key                      |
| `10 / 0`                | `ZeroDivisionError` | dividing by zero                 |
| `open("missing.txt")`   | `FileNotFoundError` | the file does not exist          |
| `prnt("hi")`            | `NameError`         | a name Python does not know      |

Try a few at the prompt. The **last line** of the report names the error and
says what went wrong:

```
ValueError: invalid literal for int() with base 10: 'abc'
```

## 2. try / except

An error does not have to stop the program. Put the risky code in a `try`
block and say what to do if it fails:

```python
try:
    age = int("abc")
except ValueError:
    age = 0
# age is 0
```

How it runs:

- No error in the `try` block: the `except` block is skipped.
- An error in the `try` block: the **rest of the `try` block is skipped**,
  and Python jumps to the `except` block.
- Either way, the program then carries on after the whole thing.

```python
steps = []
try:
    steps.append("start")
    number = int("x")            # the error happens here
    steps.append("converted")    # skipped
except ValueError:
    steps.append("failed")
steps.append("end")
# steps is ['start', 'failed', 'end']
```

`except ValueError` catches **only** a `ValueError`. Any other error still
stops the program. To handle several kinds, add more `except` blocks:

```python
text = "0"
try:
    result = 10 / int(text)
except ValueError:
    result = "not a number"
except ZeroDivisionError:
    result = "cannot divide by zero"
# result is 'cannot divide by zero'
```

`as` gives you the error itself, and `str()` gives its message:

```python
try:
    int("abc")
except ValueError as error:
    message = str(error)
# message is "invalid literal for int() with base 10: 'abc'"
```

Inside a function, each block can `return`:

```python
def to_price(text):
    try:
        return float(text)
    except ValueError:
        return 0.0

to_price("2.5")     # 2.5
to_price("free")    # 0.0
```

A `try` inside a loop handles one bad item without stopping the loop:

```python
numbers = []
for text in ["3", "x", "5"]:
    try:
        numbers.append(int(text))
    except ValueError:
        continue             # skip this one, go on with the next
# numbers is [3, 5]
```

Two rules:

- Name the error you expect. A bare `except:` catches everything, including
  your own typos, and hides real bugs.
- When a simple `if` can check first, use the `if`. Testing `if b == 0:`
  before dividing is clearer than catching `ZeroDivisionError` afterwards.

## 3. raise

Your own functions can report errors too, with `raise`:

```python
def set_price(price):
    if price < 0:
        raise ValueError("price cannot be negative")
    return price

set_price(10)     # 10
set_price(-5)     # ValueError: price cannot be negative
```

`raise` stops the function at once, like `return`. But instead of handing
back a value, it hands an error to whoever called the function. The caller
can catch it:

```python
try:
    price = set_price(-5)
except ValueError as error:
    price = 0
    message = str(error)
# price is 0, message is 'price cannot be negative'
```

If the caller does not catch it, the error travels on to the caller's
caller, and so on. If nobody catches it, the program stops.

Why raise instead of returning something like `-1` or `None`? A returned
value is easy to ignore by accident, and the mistake shows up much later.
An error cannot be ignored.

## 4. Writing files

`open` opens a file, and `with` makes sure it is closed again:

```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("first line\n")
    file.write("second line\n")
```

- `"notes.txt"` is the **path**: the file's name, or its location, like
  `"data/notes.txt"`.
- `"w"` is the mode, here "write". It creates the file. If the file already
  exists, it is **emptied first**.
- `encoding="utf-8"` says how text is stored. Always pass it, so the file
  reads the same on every computer.
- The file is closed when the `with` block ends, even if an error happens
  inside it. Always open files with `with`.

`write` adds nothing by itself. `"\n"` is the newline character, and
without it everything lands on one line. `write` takes only strings, so
convert numbers first: `file.write(str(5))`.

At the prompt, `write` shows a number: how many characters it wrote. You can
ignore it.

Mode `"a"` (append) adds to the end and keeps what is there:

```python
with open("notes.txt", "a", encoding="utf-8") as file:
    file.write("third line\n")
```

| Mode  | Meaning | If the file exists       | If it does not exist |
|-------|---------|--------------------------|----------------------|
| `"r"` | read    | reads it                 | `FileNotFoundError`  |
| `"w"` | write   | empties it, then writes  | creates it           |
| `"a"` | append  | adds to the end          | creates it           |

`"r"` is the default, so for reading you can leave the mode out.

Writing several lines is a loop:

```python
scores = {"Ada": 90, "Alan": 85}

with open("scores.txt", "w", encoding="utf-8") as file:
    for name, score in scores.items():
        file.write(f"{name},{score}\n")
```

`scores.txt` now holds:

```
Ada,90
Alan,85
```

## 5. Reading files

`read` gives the whole file as one string:

```python
with open("notes.txt", encoding="utf-8") as file:
    text = file.read()  
# text is 'first line\nsecond line\nthird line\n'
```

`text` is still there after the `with` block. Only the file is closed.

`splitlines` cuts the text into a list of lines, without the `"\n"`:

```python
text.splitlines()      # ['first line', 'second line', 'third line']
len(text.splitlines()) # 3
```

You can also loop over the file. It gives one line per pass, and each line
**still has its `"\n"`** at the end:

```python
with open("notes.txt", encoding="utf-8") as file:
    for line in file:
        print(line.strip())      # strip removes the "\n"
```

The last line of a file may or may not end with `"\n"`. `splitlines` and
the loop both work either way.

An empty file is not an error: `read` gives `""`, `splitlines` gives `[]`,
and the loop runs zero times.

Everything you read is a **string**. Convert it when you need a number:

```python
with open("numbers.txt", "w", encoding="utf-8") as file:
    file.write("5\n20\n")

total = 0
with open("numbers.txt", encoding="utf-8") as file:
    for line in file:
        total += int(line)       # int ignores the "\n": int("5\n") is 5
# total is 25
```

When a line holds several values, `split` takes it apart, and unpacking
gives each part a name:

```python
name, score = "Ada,90".split(",")
# name is 'Ada', score is '90'   (still a string)
```

## 6. When the file is missing

Opening a file that does not exist for reading raises `FileNotFoundError`.
Catch it when a missing file is a normal situation:

```python
try:
    with open("settings.txt", encoding="utf-8") as file:
        settings = file.read()
except FileNotFoundError:
    settings = ""
# settings is ''   (there is no settings.txt)
```

The `with` block goes inside the `try`, because `open` is the line that
fails.

## 7. Modules

A module is a file of Python code that other files can use. Python comes
with many of them, called the standard library. `import` loads one:

```python
import math

math.sqrt(16)       # 4.0     square root, always a float
math.pi             # 3.141592653589793
math.floor(3.7)     # 3       round down
math.ceil(3.2)      # 4       round up
```

After `import math`, everything in the module is reached with `math.` in
front. There are two other forms:

```python
from math import sqrt, pi     # only these names, used without "math."
sqrt(16)                      # 4.0

import math as m              # a shorter name for the module
m.sqrt(16)                    # 4.0
```

Imports go at the top of the file.

**Your own modules.** Every `.py` file is a module. Its name is the file
name without `.py`. This folder has `shop.py`:

```python
PRICES = {"pen": 2, "book": 12, "bag": 30}


def price_of(item):
    return PRICES[item]
```

A file in the same folder can import it and use its names:

```python
import shop

shop.PRICES["bag"]       # 30
shop.price_of("pen")     # 2
shop.price_of("car")     # KeyError: 'car'
```

The last line shows an error travelling from `price_of` to its caller, as
in section 3.

This is how the tests have worked all along: `test_lesson.py` starts with
`import exercises as ex` and then calls `ex.your_function(...)`.

Do not give your own file the name of a standard module, such as `math.py`.
Python would import your file instead of the real one.

**Running a file or importing it.** At the bottom of `shop.py` you will
find:

```python
if __name__ == "__main__":
    print(price_of("pen"))
```

The block runs when you start the file yourself with `python shop.py`. It
does not run when another file does `import shop`. Use it for code that
should run only when the file is the main program.

---

## 8. Your turn

1. `questions.py`: replace each `...`. When the question asks which error,
   write the error's name without quotes, like `ValueError`.
2. `exercises.py`: write each function. Two of them need an `import` at the
   top of the file.
3. Check yourself:

```powershell
cd lesson_04_files_errors_modules
python -m unittest -f
```

Or one part at a time:

```powershell
python -m unittest -v test_lesson.Test1Questions
python -m unittest -v test_lesson.Test2Exercises
```

The tests create their files in a temporary folder and remove them again, so
they leave nothing behind.
