# Lesson 2 — Lists, tuples, loops

Same routine as lesson 1: read a section, type the examples at the `python`
prompt, change them, then do `questions.py` and `exercises.py`.

---

## 1. Lists

A list holds several values in order. Square brackets, commas between items.

```python
scores = [70, 85, 90]
names = ["Ada", "Alan"]
empty = []
mixed = [1, "two", 3.0, True]     # allowed, but usually one type per list
```

Everything you learned about strings in lesson 1 works the same way here:

```python
scores = [70, 85, 90, 60]

len(scores)        # 4
scores[0]          # 70      first item
scores[-1]         # 60      last item
scores[1:3]        # [85, 90]   start included, end not included
scores[:2]         # [70, 85]
85 in scores       # True
scores + [100]     # [70, 85, 90, 60, 100]   a NEW list
```

A slice can take a third number, the step. A step of `-1` walks backwards:

```python
scores[::2]        # [70, 90]            every second item
scores[::-1]       # [60, 90, 85, 70]    reversed copy
"abc"[::-1]        # 'cba'               works on strings too
```

`in` checks for a whole item. It does not look inside the items:

```python
"Ada" in ["Ada", "Alan"]     # True
"A" in ["Ada", "Alan"]       # False   no item is exactly "A"
```

## 2. Lists can be changed

This is the big difference from strings. A string method gives you a new
string. A list method usually **changes the list itself**.

```python
nums = [3, 1, 2]

nums[0] = 10          # [10, 1, 2]      replace an item
nums.append(5)        # [10, 1, 2, 5]   add at the end
nums.insert(0, 7)     # [7, 10, 1, 2, 5]   add at position 0
nums.remove(1)        # [7, 10, 2, 5]   remove the first item equal to 1
last = nums.pop()     # last is 5, nums is [7, 10, 2]
```

The trap: methods that change the list in place return `None`.

```python
nums = [3, 1, 2]
result = nums.sort()      # nums is now [1, 2, 3], result is None
```

So never write `nums = nums.sort()`. You would replace your list with `None`.

When you want a new list and the original left alone, use the function `sorted`:

```python
nums = [3, 1, 2]
ordered = sorted(nums)    # ordered is [1, 2, 3], nums is still [3, 1, 2]
sorted(nums, reverse=True)   # [3, 2, 1]
```

| Changes the list, returns `None` | Returns a new value, list unchanged |
|----------------------------------|-------------------------------------|
| `nums.sort()`                    | `sorted(nums)`                      |
| `nums.reverse()`                 | `nums[::-1]`                        |
| `nums.append(x)`                 | `nums + [x]`                        |

## 3. Two names, one list

Assignment does not copy a list. It gives the same list a second name.

```python
a = [1, 2]
b = a              # b is NOT a copy. a and b are the same list.
b.append(3)
a                  # [1, 2, 3]   a changed too
```

To get a separate list, copy it:

```python
b = a.copy()       # or a[:]
b.append(4)        # a is not affected
```

This matters most with functions. A function receives the caller's list
itself, not a copy:

```python
def add_zero(items):
    items.append(0)        # changes the caller's list
    return items

mine = [1, 2]
add_zero(mine)
mine                       # [1, 2, 0]   surprise for the caller
```

Changing an argument like this is a common source of bugs. Unless a function
is clearly meant to change its input, build and return a new list. The tests
in this lesson fail if you change a list you were given.

## 4. Tuples

A tuple is a list that cannot be changed. Round brackets.

```python
point = (3, 4)
point[0]           # 3
len(point)         # 2
point[0] = 9       # TypeError: tuples cannot be changed
single = (5,)      # one item needs the comma. (5) is just the number 5.
```

Use a tuple for a fixed group of values that belong together, like a
coordinate or a database row.

**Unpacking** assigns each item to its own name:

```python
x, y = point           # x is 3, y is 4
a, b = 1, 2            # the brackets are optional
a, b = b, a            # swap: a is 2, b is 1
```

The right side is worked out completely before anything is assigned. That is
why the swap works.

A function returns several values by returning a tuple:

```python
def min_max(numbers):
    return min(numbers), max(numbers)

low, high = min_max([4, 9, 2])     # low is 2, high is 9
```

## 5. for loops

`for` runs a block once for every item.

```python
for name in ["Ada", "Alan"]:
    print(name)

for letter in "hey":       # strings work too
    print(letter)
```

**range** produces numbers. The end is not included, like a slice.

```python
range(5)           # 0, 1, 2, 3, 4
range(2, 6)        # 2, 3, 4, 5
range(0, 10, 3)    # 0, 3, 6, 9       step of 3
list(range(3))     # [0, 1, 2]        wrap in list() to see the numbers

for i in range(3):
    print(i)
```

**enumerate** gives the position together with the item:

```python
for index, name in enumerate(["Ada", "Alan"]):
    print(index, name)            # 0 Ada, then 1 Alan

for number, name in enumerate(["Ada", "Alan"], start=1):
    print(number, name)           # 1 Ada, then 2 Alan
```

Each step gives a tuple like `(0, "Ada")`, and `index, name` unpacks it.

**zip** walks two lists side by side:

```python
for name, score in zip(["Ada", "Alan"], [90, 85]):
    print(name, score)            # Ada 90, then Alan 85
```

In Python you rarely write `for i in range(len(items))`. Loop over the items
directly, and reach for `enumerate` when you also need the position.

## 6. Three loop patterns

Most loops you will ever write are one of these.

**Accumulate**: start with a value, update it on every pass.

```python
total = 0
for n in [1, 2, 3]:
    total += n              # same as total = total + n
# total is 6
```

**Build a new list**: start empty, append what you want to keep.

```python
big = []
for n in [5, 12, 8, 20]:
    if n > 10:
        big.append(n)
# big is [12, 20]
```

**Search**: return as soon as you find it.

```python
def has_negative(numbers):
    for n in numbers:
        if n < 0:
            return True     # found one, stop here
    return False            # the loop finished without finding any
```

Note where `return False` sits: after the loop, not inside it in an `else`.
Inside, the function would give up after looking at only the first item.

Python has built-ins for the common accumulations:

```python
sum([1, 2, 3])     # 6
min([4, 9, 2])     # 2
max([4, 9, 2])     # 9
len([4, 9, 2])     # 3
```

`min` and `max` crash on an empty list, and dividing by `len` of an empty
list crashes too. Check for empty first: an empty list counts as false, so
`if not numbers:` means "if the list is empty".

Do not add or remove items from a list while you are looping over it. Items
get skipped. Build a new list instead.

## 7. while, break, continue

`while` repeats as long as a condition is true. Use it when you do not know
in advance how many times to loop.

```python
n = 100
steps = 0
while n > 1:
    n = n // 2
    steps += 1
# steps is 6     (100, 50, 25, 12, 6, 3, 1)
```

Something inside the loop must move the condition toward false, or the loop
never ends. If that happens in the terminal, press Ctrl+C.

Two words control a loop from the inside. They work in `for` and `while`:

```python
for n in [1, 2, 3, 4, 5]:
    if n == 2:
        continue        # skip the rest of this pass, go to the next item
    if n == 4:
        break           # leave the loop completely
    print(n)            # prints 1, then 3
```

## 8. split and join

These two move between a string and a list of strings.

```python
"red green blue".split()        # ['red', 'green', 'blue']   splits on spaces
"2026-12-05".split("-")         # ['2026', '12', '05']       splits on "-"
```

`join` is the reverse. It is a method of the **separator**, and you give it
the list:

```python
" ".join(["red", "green"])      # 'red green'
"-".join(["a", "b", "c"])       # 'a-b-c'
"".join(["a", "b", "c"])        # 'abc'       empty separator
```

`join` only has a job when you start from a list. Calling `"".join(text)` on
something that is already a string splits it into characters and glues them
straight back, so you get the same string you started with.

---

## 9. Your turn

1. `questions.py`: replace each `...`. List answers use `[ ]`, tuple answers use `( )`.
2. `exercises.py`: write each function.
3. Check yourself:

```powershell
cd lesson_02_lists_loops
python -m unittest -f
```

Or one part at a time:

```powershell
python -m unittest -v test_lesson.Test1Questions
python -m unittest -v test_lesson.Test2Exercises
```
