# Lesson 05: Command-line arguments, conversion, and exceptions

Until now, your code got its input from a tester. From now on, **input comes from outside**: from the user, the terminal, and later from HTTP requests. Input from outside can be wrong, and handling that safely is most of what backend work is.

---

## Part 0: Read the subject first

```
$> python whatis.py 14        → I'm Even.
$> python whatis.py -5        → I'm Odd.
$> python whatis.py           → (nothing)
$> python whatis.py 0         → I'm Even.
$> python whatis.py Hi!       → AssertionError: argument is not an integer
$> python whatis.py 13 5      → AssertionError: more than one argument is provided
```
Notice:
- **No argument prints nothing.** It isn't an error.
- **Negative numbers** have to work (`-5` is odd).
- The error is **printed**, not raised as a crash with a traceback. The output is exactly `AssertionError: <message>`.
- Copy each message character by character. `diff` will check it.

---

## Part 1: How a program receives arguments

```python
# args.py
import sys
print(sys.argv)
```
```bash
python3 args.py 14            # ['args.py', '14']
python3 args.py 13 5          # ['args.py', '13', '5']
python3 args.py "13 5"        # ['args.py', '13 5']   ← the quotes make ONE argument
python3 args.py               # ['args.py']
```
Facts to remember:
1. `sys.argv[0]` is **the script's name**. The real arguments start at index 1.
2. **The shell** (zsh), not Python, splits the command line on spaces and handles the quotes.
3. **Every argument is a `str`.** `'14'` is text, not a number. You have to convert it.

So the number of real arguments is `len(sys.argv) - 1`.

FastAPI link: everything in a URL is text too. With `/tasks/14?done=true`, the server receives `"14"` and `"true"` as strings. When you write `task_id: int`, FastAPI does the conversion, and the validation you're about to write by hand.

---

## Part 2: Converting text to a number

```python
int("14")        # 14
int("-5")        # -5
int("+3")        # 3
int(" 7 \n")     # 7   ← surrounding whitespace is allowed!
int("1_000")     # 1000 ← underscores are allowed (Python 3.6+)
int("٣")         # 3   ← Arabic-Indic digits work too!
int("3.5")       # ValueError
int("Hi!")       # ValueError: invalid literal for int() with base 10: 'Hi!'
int("")          # ValueError
int("0x1f", 16)  # 31   ← other bases
```

### Two ways to validate input
**LBYL ("Look Before You Leap"): check first, then convert.**
```python
if s.isdigit():
    n = int(s)
```
That looks reasonable, but it's **wrong** here:
```python
"-5".isdigit()   # False  ← it rejects negative numbers!
"²".isdigit()    # True   ← but int("²") raises ValueError!
```
To check a string correctly, you'd have to repeat all of `int()`'s rules yourself.

**EAFP ("Easier to Ask Forgiveness than Permission"): try it and handle the failure.**
```python
try:
    n = int(s)
except ValueError:
    ...  # it wasn't an integer
```
`int()` is the expert on what counts as an int, so let it decide. **EAFP is the normal Python style**, and it's why exceptions are so common in Python.

---

## Part 3: Exceptions

### What an exception is
An exception is an **object**. When something goes wrong, Python creates the object and **raises** it. It travels up through the calling functions until something catches it. If nothing does, the program stops and prints a traceback.

```python
e = ValueError("bad thing")
type(e)              # <class 'ValueError'>
str(e)               # 'bad thing'
type(e).__name__     # 'ValueError'
isinstance(e, Exception)  # True
```
They form a **class hierarchy**, and that's OOP again:
```
BaseException
 ├── KeyboardInterrupt      (Ctrl+C)
 ├── SystemExit             (sys.exit())
 └── Exception              ← catch from here down, never above it
      ├── ValueError
      ├── TypeError
      ├── AssertionError
      ├── KeyError, IndexError  (both inherit from LookupError)
      └── ...
```
`except LookupError:` catches **both** KeyError and IndexError. That's `isinstance` in action.

### The full syntax
```python
try:
    n = int(s)                 # code that might fail
except ValueError as e:        # runs ONLY if a ValueError happened
    print(f"bad: {e}")
except (TypeError, KeyError):  # several types at once
    ...
else:                          # runs ONLY if NO exception happened
    print(n * 2)
finally:                       # ALWAYS runs: errors, returns, anything
    print("cleanup")
```
Rules:
- **Catch specific exceptions.** A bare `except:` also catches Ctrl+C and hides real bugs. `except Exception:` is the broadest you should normally use.
- Keep the `try` block **small**: only the line that can fail. Put the rest in `else`.

### Raising your own exceptions
```python
def set_age(age):
    if age < 0:
        raise ValueError("age must be positive")
```

### `assert`
```python
assert len(args) <= 1, "more than one argument is provided"
# same as:
if not (len(args) <= 1):
    raise AssertionError("more than one argument is provided")
```
**⚠️ A trap that matters in real projects:**
```bash
python3 -O script.py     # -O = "optimize": ALL assert statements are REMOVED
```
So **never use `assert` to validate user input in production code.** With `-O`, the checks disappear. `assert` is for checking your *own* assumptions while developing, and for tests (pytest uses it everywhere). The subject asks for `AssertionError`, so raise it with `raise AssertionError(...)` or with `assert`. You now know the difference.

### Printing the error the way the subject wants
```python
try:
    raise AssertionError("argument is not an integer")
except AssertionError as e:
    print(f"{type(e).__name__}: {e}")
# AssertionError: argument is not an integer
```
This is how Python itself formats the last line of a traceback.

Note: errors normally go to **stderr**: `print(..., file=sys.stderr)`. A `|` pipe only passes **stdout**:
```bash
python3 x.py | command cat -e    # stderr lines show up WITHOUT the $
```
The subject doesn't say which stream to use. Choose one and be ready to explain your choice during the evaluation.

---

## Part 4: Even or odd, and the `%` operator

```python
14 % 2    # 0  → even
-5 % 2    # 1  → odd   (in Python!)
```
In **C**, `-5 % 2` is `-1`. Python's `%` takes the **sign of the divisor**, so `x % 2` is always 0 or 1 here. That's why `n % 2 == 0` works for negative numbers in Python. `n % 2 == 1` happens to work too in Python, but it would fail in C. Know your language.

```python
-7 // 2   # -4   ← floor division rounds DOWN (toward -infinity), not toward 0
divmod(-7, 2)  # (-4, 1)
```
Bonus: `n & 1` checks the lowest bit, which is 1 for odd numbers. That's how the CPU does it.

---

## Part 5: Putting it in order

Decide the **order of your checks** before you write code. For ex04:
1. How many arguments are there? 0 → do nothing. More than 1 → error.
2. Is the one argument an integer? If not → error.
3. Is it even or odd? → print the result.

Check cheap structural things first (how many arguments), then content (is it a valid number), and only then do the actual work. Every FastAPI endpoint follows the same order: **validate, then act.**

ex04 is still before the "additional rules" page, so `main()` isn't required yet. Put everything in a `main()` anyway, with `if __name__ == "__main__":`. It's required from ex05 on, so start the habit now.

---

## Quiz (answer in the chat)

1. What's in `sys.argv` for `python3 whatis.py "13 5"`? Is that one argument or two?
2. Why is `s.isdigit()` the wrong way to validate here? Give two strings that show it.
3. What's the difference between `except:` and `except Exception:`? Why does it matter for Ctrl+C?
4. Why is `assert` dangerous for validating user input in production?
5. What does `-5 % 2` give in Python, and in C? Which even/odd check works in both?

## Then ex04
Create `whatis.py`, then test **every** case from the subject, plus these:
```bash
python3 whatis.py -0
python3 whatis.py " 7"
python3 whatis.py 3.0
python3 whatis.py ""
python3 whatis.py 99999999999999999999999
```
Decide for each one: is the result what you want, and why?
Then run `uvx flake8 whatis.py` and `uvx --python 3.10 python whatis.py 14`, and say "review ex04".
