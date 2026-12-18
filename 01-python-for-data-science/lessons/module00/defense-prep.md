# Module 00 — Defense Prep

The key concepts an evaluator is likely to ask about, with a short answer to practice for each.

---

## 1. NaN and `math.isnan()` (ex03)

NaN ("Not a Number") is a special float value. By definition it is **not equal to anything, not even itself**:

```python
import math

x = float("nan")
x == x              # False
x == float("nan")   # False
math.isnan(x)       # True
```

So `object == float("nan")` can never be true, which is why you need `math.isnan()`.
Check `isinstance(object, float)` **first**, because `math.isnan("Brian")` crashes with a `TypeError`.

> **Short answer:** "NaN is the only value that isn't equal to itself, so `==` can't find it. `math.isnan` can."

---

## 2. `type(x) is int` vs `isinstance` (ex03)

In Python, `bool` is a **subclass** of `int`: `True` behaves like 1 and `False` like 0.

```python
isinstance(False, int)   # True
False == 0               # True
type(False) is int       # False: its type is bool
```

With `isinstance` or `== 0`, `False` would go into the "Zero" branch and never reach "Fake".
`type(x) is int` matches only a real `int`.

### `is` vs `==`

- `==` checks whether two values are **equal**.
- `is` checks whether two names point to **the same object in memory**.

`None`, `True` and `False` each exist only once in memory, so you compare them with `is`.
flake8 enforces this (E711 / E712).

> **Short answer:** "bool inherits from int, so I need the exact type to tell `0` and `False` apart."

---

## 3. List comprehensions and `lambda` (ex06)

### List comprehension

Builds a list in one expression:

```python
[word for word in words if len(word) > 4]

# same as:
result = []
for word in words:
    if len(word) > 4:
        result.append(word)
```

### Lambda

A small nameless function made of a single expression:

```python
lambda word: len(word) > n

# same as:
def check(word):
    return len(word) > n
```

### How they work together in `filterstring.py`

- The lambda is the test you pass to `ft_filter`.
- `ft_filter` uses a list comprehension to keep the items that pass the test.
- The lambda can still read `n` from `main()` after it's created. This is called a **closure**.

### Likely question: "Why does `ft_filter` return `iter(...)`?"

The built-in `filter` returns a lazy **iterator**, not a list. `ft_filter` has to behave the same way,
which is why `filterstring.py` uses `list(result)` to print it.

---

## 4. How `yield` works (ex08)

A function that contains `yield` becomes a **generator**:

- Calling it **doesn't run the body**. It returns a generator object you can loop over.
- Each time the loop asks for the next item, the function runs until the next `yield`,
  hands back that value, and **pauses** there with its local variables intact.
- When the function ends, the loop stops.

```python
def count():
    yield 1
    yield 2

for x in count():   # runs until yield 1 → x = 1, resumes → yield 2 → x = 2, ends
    print(x)
```

### In `ft_tqdm`

- It sits between the `for` loop and the range. Before handing over each element, it redraws the progress bar.
- `\r` moves the cursor back to the start of the line, so the bar is redrawn in place.
- `flush=True` makes it appear right away instead of waiting in the buffer.
- `os.get_terminal_size()` sizes the bar to fit the terminal.

> **Short answer:** "`yield` pauses the function and gives one value per loop step,
> so I can draw the bar between steps without building the whole list."

---

## 5. `sdist` vs `wheel` (ex09)

| | `.tar.gz` (sdist) | `.whl` (wheel) |
|---|---|---|
| What it is | The **source code** plus `pyproject.toml` | A **ready-to-install** zip |
| On install | pip has to **build** it first (runs setuptools) | pip just **copies the files** in |
| Speed | Slower | Faster |
| `py3-none-any` | — | Python 3, no compiled C code, works on any OS |

### Other likely questions

- **`pyproject.toml`:** describes the package (name, version, author, license) and how to build it
  (`[build-system]` → setuptools).
- **`src/` layout:** the code lives in `src/ft_package/`. `package-dir = {"" = "src"}` tells setuptools where to look.
- **`__init__.py`:** makes the folder a package. It contains `from .count_in_list import count_in_list`,
  which is why `from ft_package import count_in_list` works.
- **Why a venv:** it keeps project packages separate from the system Python.
  Arch blocks `pip install` system-wide; that's the `externally-managed-environment` error.

### Commands to remember

```sh
uv venv --python 3.10 --seed && source .venv/bin/activate
python -m pip install build
python -m build                                        # creates dist/*.tar.gz and dist/*.whl
pip install ./dist/ft_package-0.0.1.tar.gz             # or the .whl
pip show -v ft_package
```

---

## Before the defense — checklist

- [ ] Explain each exercise line by line, out loud, without notes.
- [ ] Try the edge cases: no arguments, too many arguments, wrong types, empty string `""`.
- [ ] Run `flake8` on every file you turn in.
- [ ] Clone the repo into a fresh folder and run everything again with Python 3.10.
- [ ] Be ready to explain why the set in ex00 prints in a random order (sets have no fixed order).
