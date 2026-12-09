# Python for full-stack and AI

Each lesson is a folder with four files:

| File             | What you do with it                                  |
|------------------|------------------------------------------------------|
| `lesson.md`      | Read it and type the examples into the `python` prompt |
| `questions.py`   | Replace each `...` with your answer                  |
| `exercises.py`   | Write the body of each function                      |
| `test_lesson.py` | Do not edit. It checks your questions and exercises  |

Check your work from inside the lesson folder:

```powershell
cd lesson_01_basics
python -m unittest -f
```

## Roadmap

**Core Python**

1. Values, strings, decisions, functions — [lesson_01_basics](./lesson_01_basics/lesson.md)
2. Lists, tuples, loops — [lesson_02_lists_loops](./lesson_02_lists_loops/lesson.md)
3. Dictionaries, sets, comprehensions — [lesson_03_dictionaries_sets_comprehensions](./lesson_03_dictionaries_sets_comprehensions/lesson.md)
4. Files, errors and exceptions, modules — [lesson_04_files_errors_modules](./lesson_04_files_errors_modules/lesson.md)
5. Classes, dataclasses, type hints — [lesson_05_classes_dataclasses_type_hints](./lesson_05_classes_dataclasses_type_hints/lesson.md)
6. Virtual environments, pip, pytest

**Full-stack**

7. HTTP and JSON, calling APIs
8. Building a REST API with FastAPI
9. Databases: SQL and SQLAlchemy
10. Async Python

**AI**

11. NumPy and pandas
12. Machine learning basics with scikit-learn
13. LLM APIs, embeddings, retrieval (RAG)
14. Final project: a full-stack AI app
