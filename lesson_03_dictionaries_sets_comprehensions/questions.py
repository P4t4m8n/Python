"""
Lesson 3 - Questions

Work out each answer IN YOUR HEAD first. Do not run the code to find out.
Then replace the ... with your answer and run the tests.

Write the answer exactly as Python would. A dictionary is {"a": 1}, a set is
{1, 2}, a list is [1, 2], and they are all different answers.

Example:
    # What is the value of:   {"a": 1}["a"]
    q0 = 1
"""

# q1. What is the value of:   {"name": "Ada", "age": 36}["name"]
q1 = "Ada"

# q2. What is the value of:   len({"a": 1, "b": 2, "c": 3})
q2 = 3

# q3. What is the value of:   "age" in {"name": "Ada", "age": 36}
q3 = True

# q4. What is the value of:   "Ada" in {"name": "Ada"}
q4 = False

# q5. What is the value of:   {"name": "Ada"}.get("age")
q5 = None

# q6. What is the value of:   {"name": "Ada"}.get("age", 0)
q6 = 0

# q7. After this code runs, what is the value of `scores`?
#
#     scores = {"Ada": 90}
#     scores["Mina"] = 95
q7 = {"Ada": 90, "Mina": 95}

# q8. What is the value of:   list({"a": 1, "b": 2}.keys())
q8 = ["a", "b"]

# q9. What is the value of:   len({1, 2, 2, 3})
q9 = 3

# q10. What is the value of:   4 in {2, 4, 6}
q10 = True

# q11. What is the value of:   set()
q11 = set()

# q12. What is the value of:   {1, 2} | {2, 3}
q12 = {1, 2, 3}

# q13. What is the value of:   {1, 2} & {2, 3}
q13 = {2}

# q14. What is the value of:   {1, 2, 3} - {2}
q14 = {1, 3}

# q15. What is the value of:   [n * n for n in range(4)]
q15 = [0, 1, 4, 9]

# q16. What is the value of:
#      {word: len(word) for word in ["hi", "python"]}
q16 = {"hi": 2, "python": 6}
