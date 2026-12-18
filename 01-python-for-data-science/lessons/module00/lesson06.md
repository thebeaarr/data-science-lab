# Lesson 06: A real program: `main()`, docstrings, stdin, and counting characters

ex05 is your first **standalone program**. From here on, the "additional rules" page applies to **every** exercise:

- No code in the global scope. Everything goes in functions.
- There is a `main()` and an `if __name__ == "__main__":` guard.
- **Any uncaught exception gets 0**, even for an error you were asked to test.
- **Every function has a docstring** (`__doc__`).
- flake8 has to pass with no warnings.

---

## Part 0: Read the subject first

```
$> python building.py "Python 3.0, released in 2008, ... in 2020."
The text contains 171 characters:
2 upper letters
121 lower letters
7 punctuation marks
26 spaces
15 digits
```
```
$> python building.py
What is the text to count?
Hello World!
The text contains 13 characters:
2 upper letters
8 lower letters
1 punctuation marks
2 spaces
0 digits
```
Notice:
- `Hello World!` is 12 characters, but the output says **13**, with **2 spaces**. The Enter key (`\n`) was counted as a space. That tells you **how** to read the input (Part 3).
- The output order is **upper, lower, punctuation, spaces, digits**. That isn't the order the sentence above the example uses. Copy the example, not the sentence.
- `1 punctuation marks`: the plural stays even for 1. Copy it exactly.
- More than one argument → `AssertionError`. The subject doesn't give the message, so pick a clear one.
- Check the example yourself: 2 + 121 + 7 + 26 + 15 = 171. Every character belongs to exactly one category here, but **that isn't always true** (Part 4).

---

## Part 1: `main()` and `__name__`

```python
# tool.py
print(__name__)
```
```bash
python3 tool.py                 # __main__
python3 -c "import tool"        # tool
```
Every file is a **module**. When Python runs a file directly, it sets `__name__` to `"__main__"`. When another file **imports** it, `__name__` is the module's name.

```python
def main():
    """Entry point: read the input, count, and print."""
    ...


if __name__ == "__main__":
    main()
```
Why it matters: in ex06 and later, you'll **import** your own functions from other files. Without the guard, `import building` would run the whole program, prompt included.

FastAPI link: `uvicorn main:app` imports your `main.py`. Code at the global scope runs on import. That's how people end up opening database connections twice, or running tests that start a server.

---

## Part 2: Docstrings

```python
def count_upper(text):
    """Return the number of upper-case characters in text."""
    return ...
```
The first string literal in a function body is stored in `count_upper.__doc__`:
```python
>>> print(count_upper.__doc__)
Return the number of upper-case characters in text.
>>> help(count_upper)
```
Rules of thumb (PEP 257):
- Use triple double quotes, even for one line.
- The first line is a short sentence **ending with a period**, saying what it does, not how.
- Put it on **every** function, including `main()`. The evaluator will check.

FastAPI link: FastAPI reads your endpoint docstrings and shows them as descriptions at `/docs`. Docstrings aren't just comments. Code reads them.

---

## Part 3: Reading text from the user, and why the `\n` matters

There are three ways to read, and they give **different results**:

| How | Input `Hello World!` + Enter | Ctrl+D with nothing typed |
|---|---|---|
| `input()` | `'Hello World!'` (newline **removed**) | raises `EOFError` |
| `sys.stdin.readline()` | `'Hello World!\n'` (newline **kept**) | returns `''` |
| `sys.stdin.read()` | reads **until EOF**, every line | returns `''` |

The subject expects 13 characters, so the newline has to be **kept**. Now read this line of the subject again: *"the carriage return counts as a space, if you don't want to return one use ctrl + D"*. Typing `Hello World!` and then Ctrl+D (instead of Enter) gives 12 characters. Work out which of the three methods fits.

Experiment before you decide:
```bash
python3 -c "import sys; print(repr(sys.stdin.readline()))"
python3 -c "print(repr(input()))"
```
Try Enter, Ctrl+D right away, text followed by Ctrl+D, and Ctrl+C.

### The prompt
`What is the text to count?` is printed on its **own line**. With `input("What is the text to count?")`, the user types on the same line. How do you print the prompt and then read on the next line?

### Ctrl+C
Ctrl+C raises `KeyboardInterrupt`. If you don't catch it, you get a traceback, and **an uncaught exception gets 0**. It isn't a subclass of `Exception` (see the hierarchy in lesson05), so `except Exception:` **won't** catch it. Decide what your program does on Ctrl+C.

### Piping works too
stdin doesn't have to be a keyboard:
```bash
echo "Hello World!" | python3 building.py
printf "Hello World!" | python3 building.py     # no \n
python3 building.py < some_file.txt
```
Test all three. This is how Unix tools are built.

---

## Part 4: Classifying characters

### `str` methods
```python
"A".isupper()   # True
"a".islower()   # True
"7".isdigit()   # True
" ".isspace()   # True
"\n".isspace()  # True   ← that's why Enter counts as a space
"\t".isspace()  # True
```
For a string with **more than one character**, these methods mean "all of them are…", which isn't what you need here. Call them **one character at a time**.

### Punctuation
There is no `str.ispunctuation()`. Instead:
```python
import string
string.punctuation   # '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'
"," in string.punctuation   # True
```
"Don't reinvent the wheel": don't type that list out yourself.

### Unicode traps (know them, the evaluator might ask)
```python
"É".isupper()               # True   ← not just ASCII
"ß".islower()               # True
"²".isdigit()               # True   ← but int("²") fails (lesson05!)
"’" in string.punctuation   # False  ← the curly apostrophe, like in the subject's "Don’t"
"😀".isupper(), "😀".islower()  # False, False
```
So `"Café ’😀"` contains characters that fit **none** of the five categories, and the totals won't add up to the length. That's fine. Just be able to explain it.

---

## Part 5: Counting the Pythonic way

What you'd write in C:
```python
count = 0
for c in text:
    if c.isupper():
        count += 1
```
It works. The idiomatic version uses `sum()` with a **generator expression**:
```python
sum(1 for c in text if c.isupper())
```
`True` is also `1` in Python (`bool` is a subclass of `int`):
```python
True + True     # 2
sum([True, False, True])   # 2
```
Work out which of these short forms is cleanest for you, then **write it once in a function** that you call five times. Five copies of the same line with one word changed is a smell.

---

## Part 6: Structure it

Decide on the order before writing:
1. Look at the arguments: more than 1 → AssertionError. Exactly 1 → that's the text. None (or an empty one?) → prompt and read stdin.
2. Count.
3. Print the six lines.

Think about it: the subject says *"If none **or nothing** is provided"*. What does `python3 building.py ""` give you? What should it do?

Keep **I/O** (reading and printing) separate from **logic** (counting). A function that takes a string and returns counts is easy to test and to reuse. A function that reads, counts, and prints all at once isn't. FastAPI works the same way: the endpoint handles HTTP, and a plain function does the work.

---

## Quiz (answer in the chat)

1. What is `__name__` when you run `python3 building.py`, and when another file runs `import building`?
2. Why does `Hello World!` + Enter count as 13 characters? Which reading method keeps the `\n`?
3. Why doesn't `except Exception:` catch Ctrl+C? What does?
4. Give a character that is in none of the five categories. Will the counts still add up to the total?
5. Why does `sum(c.isupper() for c in text)` work?

## Then ex05
Fix ex04 first (it still has the four issues from the review). Then create `building.py` and test:
```bash
python3 building.py "Python 3.0, released in 2008, was a major revision that is not completely backward compatible with earlier versions. Python 2 was discontinued with version 2.7.18 in 2020."
python3 building.py                  # type Hello World! then Enter
python3 building.py                  # type Hello World! then Ctrl+D
python3 building.py                  # Ctrl+D right away
python3 building.py                  # Ctrl+C
python3 building.py ""
python3 building.py a b
echo "Hello World!" | python3 building.py
python3 -c "import building; print(building.main.__doc__)"   # must not prompt!
```
Then run `uvx flake8 building.py` and say "review ex05".
