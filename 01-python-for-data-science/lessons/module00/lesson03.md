# Lesson 03: Functions, types, and modules

Run every snippet in `python3`.

---

## Part 0: Read the subject first

The subject says:
> Write a function that **prints the object types** and **returns 42**.

Look at the expected output:
```
List : <class 'list'>$
Brian is in the kitchen : <class 'str'>$
Type not found$
42$
```
So for **one** object, the function prints **one** line that depends on its type, then returns 42. It doesn't count or loop over anything.
**Before you write any code, write down in one sentence what the function does.** Most bugs start with misreading the task.

---

## Part 1: "Everything is an object" (the exercise's name)

```python
isinstance(5, object)          # True
isinstance("hi", object)       # True
isinstance(print, object)      # True: functions are objects
isinstance(int, object)        # True: classes are objects too
type(int)                      # <class 'type'>
```
`object` is the **base class of everything** in Python. Every value has a type, an id, and a value, as in lesson 01.

**That's why naming your parameter `object` is a bad idea:** it replaces the built-in `object` (like `str` in ex01). The subject's prototype uses that name, so keep it, because the grader expects it. Just know that inside the function, `object` is no longer the built-in class.

---

## Part 2: What a function is

```python
def greet(name):
    return f"hi {name}"

print(greet)            # <function greet at 0x...>
say = greet             # a second label on the same function object
say("prismo")           # works
greet.__name__          # 'greet'
```
`def` creates a **function object** and puts a label on it, just like `x = [1, 2]`.

### `print` vs `return` (this matters for ex02)
```python
def a():
    print(42)     # SHOWS 42 on the screen; the caller gets nothing back

def b():
    return 42     # GIVES 42 back to the caller; nothing is shown

x = a()   # prints 42, and x is None
y = b()   # prints nothing, and y is 42
```
A function with no `return` returns **`None`**.
In ex02's tester, `print(all_thing_is_obj(10))` shows both: your function **prints** "Type not found", then **returns** 42, and the **tester** prints that 42.

In a backend, **functions return data and the framework decides what to show.** A FastAPI endpoint never `print`s its response. It `return`s a dict, and FastAPI turns that into JSON.

---

## Part 3: Type hints are not checked, and FastAPI still uses them

```python
def double(x: int) -> int:
    return x * 2

double("ha")              # 'haha': no error at all!
double.__annotations__    # {'x': <class 'int'>, 'return': <class 'int'>}
```
Python **doesn't check** type hints at runtime. They're just stored in `__annotations__`. They help readers, your editor, and tools like mypy.

### The `any` vs `Any` trap in the subject
```python
any               # <built-in function any>: checks "is any item truthy?"
any([0, 0, 1])    # True
from typing import Any   # ← this is the real "any type" hint
```
The subject's prototype writes `object: any`. That's technically wrong, because it annotates with the `any()` function. It still runs, since hints aren't checked. **Copy the prototype exactly for the grader**, but in your own code, use `typing.Any`.

### Why this matters for FastAPI
FastAPI **reads `__annotations__` at runtime**:
```python
@app.get("/tasks/{task_id}")
def get_task(task_id: int):    # FastAPI sees `int`, converts "42" → 42,
    ...                        # and returns a 422 error if it gets "abc"
```
The hint that plain Python ignores is what FastAPI uses for validation. Once you understand annotations, most of how FastAPI works makes sense.

---

## Part 4: `type()` vs `isinstance()`

```python
type([1]) == list              # True
type([1]) is list              # True (classes are unique objects, so `is` is OK here)
isinstance([1], list)          # True

class MyList(list): pass       # a subclass
m = MyList()
type(m) is list                # False: the exact type is MyList
isinstance(m, list)            # True: a MyList IS a list (inheritance)
```

| | `type(x) is T` | `isinstance(x, T)` |
|---|---|---|
| Checks | the **exact** class | the class **or any subclass** |
| `True` with `bool` and `int`? | `type(True) is int` → False | `isinstance(True, int)` → **True** |
| Several types at once | no | `isinstance(x, (list, tuple))` |
| Usual choice | rarely needed | **the default choice** |

Remember `isinstance(True, int)` being `True`. It will catch you in **ex03**.

Useful extras:
```python
type([]).__name__       # 'list'
str(type([]))           # "<class 'list'>": look at the expected output again
```

---

## Part 5: Three ways to branch on a type

### A. if / elif chain
```python
def describe(x):
    if isinstance(x, int):
        return "number"
    elif isinstance(x, str):
        return "text"
    else:
        return "unknown"
```

### B. Dict dispatch (a lookup table)
```python
LABELS = {int: "Number", str: "Text"}
LABELS.get(type(x), "unknown")
```
This is fast and tidy, but it uses `type()`, so subclasses don't match. Also, the subject forbids global variables, so the dict has to live inside the function.

### C. `match` / `case` (Python 3.10+: allowed, since the target is 3.10)
```python
def describe(x):
    match x:
        case int():         # class pattern: works like isinstance(x, int)
            return "number"
        case str():
            return "text"
        case _:             # the wildcard: "anything else"
            return "unknown"
```
`case int():` with **parentheses** is a type check. Without them, `case int:` raises a SyntaxError. Python treats a bare name as a capture pattern that matches everything, and it refuses that unless it's the last case.

All three are valid. For ex02, which one reads best? One case is special: strings print **the value** ("Brian is in the kitchen"), while the others print **a fixed label** ("List"). Which style handles that cleanly?

---

## Part 6: Modules, and why "running alone does nothing"

```python
# tester.py
from find_ft_type import all_thing_is_obj
```
**Importing a file runs it from top to bottom.** Every `def` runs, which creates the function, and so does every top-level `print(...)`. So if your `find_ft_type.py` calls the function at the top level, those calls run whenever someone imports it.

Try it:
```python
# mod.py
print("I am running!", __name__)
```
```bash
python3 mod.py                 # I am running! __main__
python3 -c "import mod"        # I am running! mod
```
`__name__` is `"__main__"` when the file is run directly, and the module's name when it's imported. That's what the `if __name__ == "__main__":` guard is for (mandatory from ex05).

**For ex02:** the file should contain **only the function**. `python3 find_ft_type.py` prints nothing.

FastAPI link: `uvicorn app.main:app` **imports** `app/main.py` and looks up the `app` object. Anything at the top level of that file runs at server startup.

---

## Part 7: Docstrings that describe the real behavior

```python
def all_thing_is_obj(object: any) -> int:
    """Print a short description of the object's type and return 42."""
```
- One line in the imperative ("Print…", "Return…"). Add detail only if needed.
- It has to describe **what the function actually does**. A wrong docstring is worse than none, because people trust it.
- Check it with `help(all_thing_is_obj)` or `all_thing_is_obj.__doc__`.

---

## Quiz (answer in the chat)

1. What does `x = print("hi")` store in `x`, and why?
2. `def f(n: int) -> str: return n * 2`. What does `f(3)` return? Does Python complain?
3. `isinstance(False, int)` vs `type(False) is int`: which is `True`? Why does that matter?
4. Why does `case list:` (no parentheses) fail, but `case list():` works?
5. You add `print(all_thing_is_obj(5))` at the bottom of `find_ft_type.py`. What happens when `tester.py` imports it?

## Then ex02
1. Rewrite your docstring so it says what the function really does (Part 0).
2. Pick a branching style (Part 5).
3. Build `tester.py` from the PDF. It's not graded, but it's your proof.
4. Run the 3 checks: the output (compare it with the PDF line by line), `uvx --python 3.10 python tester.py`, and `uvx flake8 find_ft_type.py`.
