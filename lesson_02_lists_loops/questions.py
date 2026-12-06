"""
Lesson 2 - Questions

Work out each answer IN YOUR HEAD first. Do not run the code to find out.
Then replace the ... with your answer and run the tests.

Write the answer exactly as Python would. A list uses [ ], a tuple uses ( ),
and [1, 2] and (1, 2) are different answers.

Example:
    # What is the value of:   [1, 2] + [3]
    q0 = [1, 2, 3]
"""

# q1. What is the value of:   [10, 20, 30][1]
q1 = 20

# q2. What is the value of:   [1, 2, 3, 4, 5][1:3]
q2 = [2, 3]

# q3. What is the value of:   [1, 2, 3][::-1]
q3 = [3, 2, 1]

# q4. After this code runs, what is the value of `nums`?
#
#     nums = [3, 1, 2]
#     nums.append(5)
#     nums.remove(1)
q4 = [3, 2, 5]

# q5. After this code runs, what is the value of `result`?
#
#     nums = [3, 1, 2]
#     result = nums.sort()
q5 = None

# q6. After this code runs, what is the value of `a`?
#
#     a = [3, 1, 2]
#     b = sorted(a)
q6 = [3, 1, 2]

# q7. After this code runs, what is the value of `a`?
#
#     a = [1, 2]
#     b = a
#     b.append(3)
q7 = [1, 2, 3]

# q8. What is the value of:   "a" in ["apple", "banana"]
q8 = False

# q9. What is the value of:   list(range(2, 10, 3))
q9 = [2, 5, 8]

# q10. After this code runs, what is the value of:   (x, y)
#
#     x, y = 1, 2
#     x, y = y, x + y
q10 = 2, 3

# q11. What is the value of:   "red green blue".split()
q11 = ["red", "green", "blue"]

# q12. What is the value of:   "-".join(["a", "b", "c"])
q12 = "a-b-c"

# q13. After this code runs, what is the value of `total`?
#
#     total = 0
#     for n in [1, 2, 3, 4]:
#         if n % 2 == 0:
#             continue
#         total += n
q13 = 4

# q14. After this code runs, what is the value of `count`?
#
#     count = 0
#     for n in [5, 8, 12, 3]:
#         if n > 10:
#             break
#         count += 1
q14 = 2

# q15. What is the value of:   list(enumerate(["a", "b"]))
q15 = [(0 , "a"), (1, "b")]

# q16. After this code runs, what is the value of `steps`?
#
#     n = 10
#     steps = 0
#     while n > 1:
#         n = n // 2
#         steps += 1
q16 = 3
