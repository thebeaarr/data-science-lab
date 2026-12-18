# Lesson 04: Nothing, zero, empty, false, and NaN

This module's exercise is about five values that all mean "nothing" in some sense, and how to tell them apart. Run every snippet in `python3`.

---

## Part 0: Read the subject first (with `diff` in mind)

Expected output:
```
Nothing: None <class 'NoneType'>$
Cheese: nan <class 'float'>$
Zero: 0 <class 'int'>$
Empty: <class 'str'>$
Fake: False <class 'bool'>$
Type not Found$
1$
```
Things to notice before you write any code:
- The label comes from the **kind of value**, not from the variable name. The tester's variable is called `Garlic`, but the output says `Cheese`.
- **`Type not Found`** has a capital **F**. In ex02 it was a lowercase `f`. Copying the old string from ex02 would fail the `diff`.
- The function **returns 0** when it recognized the value and **1** otherwise. Only `print(NULL_not_found("Brian"))` shows the return value.
- `Empty:` is a special case. Think about what an f-string prints for `""`, and how many spaces you'd get. Compare with `cat -e` carefully.

---

## Part 1: Truthiness, or why `if not x` isn't enough

In a condition, every object is converted to `True` or `False`:
```python
bool(None), bool(0), bool(0.0), bool(""), bool(False), bool([]), bool({})
# all False: these are the "falsy" values
bool(" "), bool([0]), bool("False"), bool(-1)
# all True: anything non-empty or non-zero
```
So `if not x:` means "x is falsy". It **can't tell which** falsy value x is. ex03 asks exactly that, so truthiness alone won't solve it.

> How it works: `bool(x)` calls `x.__bool__()`. If that doesn't exist, it calls `x.__len__()` and checks whether it's 0. Your own classes can choose their truthiness (OOP later).

**Backend trap:**
```python
def update_task(priority=None):
    if not priority:          # BUG: priority=0 is treated as "not provided"
        ...
    if priority is None:      # correct: only "not provided"
        ...
```
This exact bug is common in real APIs: a user sets something to 0 or `""` and the server ignores it.

---

## Part 2: `bool` is a subclass of `int`

```python
True == 1, False == 0          # (True, True)
True + True                    # 2
isinstance(False, int)         # True!
issubclass(bool, int)          # True
type(False) is int             # False: the exact type is bool
["a", "b"][True]               # 'b': True works as index 1
```
A surprising result:
```python
d = {0: "zero", False: "fake"}
print(d)                       # {0: 'fake'}  ← only one key!
```
`0 == False` and `hash(0) == hash(False)`, so the dict sees them as **the same key**.

**Consequence for ex03:** if you check "is it an int?" with `isinstance` **before** checking for bool, `False` falls into the int branch. Either the **order of your checks** or the **kind of check** (`isinstance` vs `type() is`) has to handle this.

---

## Part 3: `None`, a singleton

```python
type(None)                     # <class 'NoneType'>
None is None                   # True: there is only one None object
x = None
x is None                      # ✅ the correct way
x == None                      # works, but flake8 flags it (E711). Why?
```
Why `is` and not `==`? A class can define `__eq__` to return whatever it wants:
```python
class Weird:
    def __eq__(self, other): return True
Weird() == None    # True!  ← wrong
Weird() is None    # False  ← identity can't be faked
```
`is` compares identity, which no class can override.

In FastAPI, `Optional[int] = None` or `int | None = None` means "this field may be missing". You'll check it with `is None` all the time.

---

## Part 4: NaN, a value that isn't equal to itself

NaN means "Not a Number". It comes from the IEEE 754 floating-point standard, which is built into your CPU and is the same in every language:
```python
nan = float("nan")
type(nan)                      # <class 'float'>: NaN is a float!
nan == nan                     # False  ← !!!
nan != nan                     # True
nan < 1, nan > 1, nan == 1     # all False
float("inf") - float("inf")    # nan: undefined math produces NaN
```
NaN means "the result of an undefined calculation". Two undefined results aren't necessarily the same thing, so the standard says **any comparison with NaN is False**.

So `x == float("nan")` **never** works. Two correct ways:
```python
import math
math.isnan(x)        # clean, but it crashes on non-numbers: try math.isnan("hi")
x != x               # True only for NaN. It's clever, but readers may not get it.
```
Also: `math.isnan` on a non-float raises an exception. Once uncaught exceptions give you 0 (from ex05), the **order of your checks** matters again. Make sure the value is a float **before** you call `isnan` on it.

A puzzle:
```python
nan = float("nan")
nan in [nan]                   # True!? But nan == nan is False...
float("nan") in [nan]          # False
```
`in` checks **identity first** (`is`), then `==`. It's the same object, so it's found. This matches the labels-and-objects model from lesson 01.

**FastAPI link:** NaN isn't valid JSON.
```python
import json
json.dumps(float("nan"))       # 'NaN'  ← Python outputs it, but strict JSON parsers reject it
```
If a NaN gets into an API response, JavaScript clients may fail to parse it. Pydantic has an option (`allow_inf_nan`) for this.

---

## Part 5: `==` vs `is` vs type, all together

| Expression | Result | Why |
|---|---|---|
| `0 == False` | True | bool is an int |
| `0 == 0.0` | True | numeric equality across types |
| `"" == False` | **False** | a str is never equal to a bool |
| `None == False` | **False** | None is only equal to None |
| `0 is False` | False | different objects |
| `type(0) is type(False)` | False | int vs bool |

To identify exactly **one** of the five values, you have to combine a **type** check with a **value** check. "It equals 0" isn't enough (False passes too), and "it's an int" isn't enough (False passes, and so does 42).

---

## Part 6: The `match` trap

`match` from lesson03 can be used here too, but there's a trap:
```python
def which(x):
    match x:
        case 0:            # a LITERAL pattern compares with ==
            return "zero"
        case _:
            return "other"

which(False)               # 'zero'  ← False == 0!
which(0.0)                 # 'zero'
```
But:
```python
    match x:
        case None:         # None, True, False patterns compare with `is`
        case False:        # so `case False` does NOT match 0
```
And class patterns, like `case int():`, behave like `isinstance`, so `False` matches `int()`.
If you use `match` in ex03, **test every value against every case**. You can also use `if`/`elif`. Pick whichever you can reason about.

---

## Part 7: Return codes (0 = OK)

The subject wants `0` for success and `1` for error. That's the **Unix convention**: every program exits with a number, and 0 means success.
```bash
ls; echo $?              # 0
ls /nope; echo $?        # 2 (an error)
python3 -c "exit(3)"; echo $?   # 3
```
`0` is the "nothing went wrong" value and anything else is an error code. HTTP works the same way with categories: 2xx means OK, 4xx means the client made a mistake, and 5xx means the server failed. In FastAPI, choosing the right status code is part of designing the API.

---

## Quiz (answer in the chat)

1. Why does `{0: "a", False: "b", 0.0: "c"}` have only one key? Which value survives?
2. Write **two** ways to detect NaN, and explain why `x == float("nan")` can't be one of them.
3. You check `isinstance(x, int)` first and `isinstance(x, bool)` second. What happens with `False`? Give two ways to fix it.
4. A user sends `{"priority": 0}` to your API and your code does `if not priority: priority = 5`. What's the bug, and what's the fix?
5. Why might `print(f"Empty: {x} {type(x)}")` with `x = ""` not match the expected output? Run it and look at it with `cat -e`.

## Then ex03
1. Create `NULL_not_found.py` with **only** the function (the prototype from the PDF), and a `tester.py` copied from the PDF.
2. Copy the expected output into `expected.txt`.
3. Run your checks:
   ```bash
   diff <(python3 tester.py) expected.txt
   diff <(uvx --python 3.10 python tester.py) expected.txt
   uvx flake8 NULL_not_found.py
   python3 NULL_not_found.py | command cat -e     # must print nothing
   ```
4. Then test the tricky ones yourself: `0.0`, `True`, `[]`, `float("inf")`, `-0.0`. Are the results what you want?
5. Then say "review ex03".
