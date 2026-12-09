"""
Lesson 4 - Questions

Work out each answer IN YOUR HEAD first. Do not run the code to find out.
Then replace the ... with your answer and run the tests.

Some questions ask which error the code raises. Answer with the name of the
error, without quotes.

Examples:
    # Which error does this raise:   10 / 0
    q0 = ZeroDivisionError

    # What is the value of:   "a\n".strip()
    q0 = "a"
"""

# q1. Which error does this raise:   int("abc")
q1 = ValueError

# q2. Which error does this raise:   {"a": 1}["b"]
q2 = KeyError

# q3. Which error does this raise:   "5" + 5
q3 = TypeError

# q4. Which error does this raise, when there is no file with that name?
#
#     open("no_such_file.txt")
q4 = FileNotFoundError

# q5. After this code runs, what is the value of `result`?
#
#     try:
#         result = int("12")
#     except ValueError:
#         result = 0
q5 = 12
#
# q6. After this code runs, what is the value of `result`?
#
#     try:
#         result = int("12a")
#     except ValueError:
#         result = 0
q6 = 0

# q7. After this code runs, what is the value of `steps`?
#
#     steps = []
#     try:
#         steps.append("a")
#         number = 10 / 0
#         steps.append("b")
#     except ZeroDivisionError:
#         steps.append("c")
#     steps.append("d")
q7 = ["a", "c", "d"]

# q8. After this code runs, what is the value of `result`?
#
#     def half(n):
#         if n % 2 != 0:
#             raise ValueError("odd number")
#         return n // 2
#
#     try:
#         result = half(7)
#     except ValueError as error:
#         result = str(error)
q8 = "odd number"

# q9. This code stops with an error. Which error?
#
#     try:
#         value = int("7") / 0
#     except ValueError:
#         value = -1
q9 = ZeroDivisionError

# In q10 to q14 the file notes.txt does not exist before the code runs.

# q10. After this code runs, what is the value of `text`?
#
#     with open("notes.txt", "w", encoding="utf-8") as file:
#         file.write("one")
#         file.write("two")
#
#     with open("notes.txt", encoding="utf-8") as file:
#         text = file.read()
q10 = "onetwo"

# q11. After this code runs, what is the value of `lines`?
#
#     with open("notes.txt", "w", encoding="utf-8") as file:
#         file.write("one\ntwo\n")
#
#     with open("notes.txt", encoding="utf-8") as file:
#         lines = file.read().splitlines()
q11 = ["one", "two"]

# q12. After this code runs, what is the value of `text`?
#
#     with open("notes.txt", "w", encoding="utf-8") as file:
#         file.write("first")
#
#     with open("notes.txt", "w", encoding="utf-8") as file:
#         file.write("second")
#
#     with open("notes.txt", encoding="utf-8") as file:
#         text = file.read()
q12 = "second"

# q13. After this code runs, what is the value of `text`?
#
#     with open("notes.txt", "w", encoding="utf-8") as file:
#         file.write("first")
#
#     with open("notes.txt", "a", encoding="utf-8") as file:
#         file.write("second")
#
#     with open("notes.txt", encoding="utf-8") as file:
#         text = file.read()
q13 = "firstsecond"

# q14. After this code runs, what is the value of `lines`?
#
#     with open("notes.txt", "w", encoding="utf-8") as file:
#         file.write("a\nb\n")
#
#     lines = []
#     with open("notes.txt", encoding="utf-8") as file:
#         for line in file:
#             lines.append(line)
q14 = ["a\n","b\n"]



# q15. What is the value of:   math.sqrt(16)
#
#     import math
q15 = 4.0

# q16. Open shop.py in this folder and read it. What is the value of:
#      shop.price_of("pen") + shop.PRICES["book"]
#
#     import shop
# with open("shop.py", "r", encoding="utf-8") as file:
#     file.read()
q16 = 14
