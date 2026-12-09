"""
Lesson 5 - Questions

Work out each answer before running the code. Replace each ... with your
answer, then run the tests.
"""

# For q1-q4:
#
#     class Counter:
#         def __init__(self, start=0):
#             self.value = start
#
#         def add(self, amount):
#             self.value += amount
#             return self.value
#
#     a = Counter(3)
#     b = Counter()
#     result = a.add(2)

# q1. What is a.value?
q1 = 5
# q2. What is b.value?
q2 = 0
# q3. What is result?
q3 = 5
# q4. Are a and b the same object? Answer True or False.
q4 = False

# For q5-q8:
#
#     from dataclasses import dataclass
#
#     @dataclass
#     class Product:
#         name: str
#         price: int
#         stock: int = 0
#
#     pen = Product("pen", 2, 10)
#     book = Product("book", 12)

# q5. What is pen.price?
q5 = 2
# q6. What is book.stock?
q6 = 0
# q7. What is Product("book", 12) == Product("book", 12)?
q7 = True
# q8. What is Product("book", 12) == Product("book", 13)?
q8 = False

# For q9-q10:
#
#     from dataclasses import dataclass, field
#
#     @dataclass
#     class Box:
#         items: list[str] = field(default_factory=list)
#
#     first = Box()
#     second = Box()
#     first.items.append("pen")

# q9. What is first.items?
q9 = ["pen"]
# q10. What is second.items?
q10 = []

# q11. What does this function return?
#
#     def label(name: str) -> str:
#         return "Hi " + name
#
#     label("Ada")
q11 = "Hi Ada"

# q12. Do Python type hints automatically reject values of the wrong type?
# Answer True or False.
q12 = False
