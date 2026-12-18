# Lesson 07: Functions as values, `filter`, list comprehensions, and `lambda`

ex06 has two files:
- `ft_filter.py`: rewrite the built-in `filter` **with a list comprehension**, and **without** using `filter`.
- `filterstring.py`: a program that takes `S` and `N` and prints the words of `S` that are longer than `N`. It needs at least **one list comprehension** and **one lambda**.

⚠️ The file must be named `filterstring.py`. Yours is `filerstring.py`, which is missing a `t`. A typo in a file name means the file isn't turned in, and that scores 0. Rename it now.

The lesson06 rules still apply: `main()`, the `__name__` guard, no uncaught exceptions, a docstring on every function, and flake8 must pass.

---

## Part 0: Read what you're copying

```python
>>> print(filter.__doc__)
Return an iterator yielding those items of iterable for which
function(item) is true.  If function is None, return the items that
are true.
```
Every phrase in it is part of the spec:
- **"function(item) is true"**: this means *truthy*, not `== True`. If a function returns `3`, `"x"`, or `[0]`, the item is kept.
- **"If function is None"**: `filter(None, [0, 1, "", "a", [], None])` → `1, "a"`. That case is easy to forget, and the evaluator will test it.
- **"Return an iterator"**: the result isn't a list. See Part 4.

The subject says your function *"should return the same thing as `print(filter.__doc__)`"*. That means `print(ft_filter.__doc__)` has to print **that exact text**. Copy it character for character, including the **two spaces** after `true.`. Test it:
```bash
python3 -c "import ft_filter as f; print(f.ft_filter.__doc__ == filter.__doc__)"   # must print True
```
(This is the one place where a docstring copies someone else's text instead of describing your code. That's fine, because the subject asks for it.)

---

## Part 1: Functions are objects

```python
def is_even(n):
    return n % 2 == 0

f = is_even          # no () : the function itself, not a call
f(4)                 # True
type(is_even)        # <class 'function'>   (lesson02: everything is an object)
```
You can store a function in a variable, pass it to another function, or return it from one. `filter`, `map`, `sorted(key=...)`, and `max(key=...)` all take a function as an argument.

```python
def apply(func, value):
    return func(value)

apply(is_even, 3)    # False
apply(len, "abc")    # 3   ← built-ins work too
```

FastAPI link: `@app.get("/")` is a function that **takes your function** and registers it. `Depends(get_db)` passes `get_db` itself, not `get_db()`. If you forget that difference, you'll get confusing bugs later.

---

## Part 2: `lambda`

A `lambda` is a function without a name, written as one expression:
```python
square = lambda x: x * x      # same as def square(x): return x * x
(lambda a, b: a + b)(2, 3)    # 5
```
Rules:
- It can only hold **one expression**: no `return`, no `if:` block, no assignments. A ternary still works: `lambda x: "big" if x > 10 else "small"`.
- Use it **inline**, as an argument. flake8 rejects `square = lambda ...` (E731: *do not assign a lambda expression, use a def*). So the line above is legal Python but will fail your evaluation.

```python
sorted(["ccc", "a", "bb"], key=lambda w: len(w))    # ['a', 'bb', 'ccc']
sorted(["ccc", "a", "bb"], key=len)                 # same thing, simpler
```
If a lambda only calls another function, pass that function directly. Be ready to explain why the second line is better.

---

## Part 3: List comprehensions

```python
[expression for item in iterable if condition]
```
It reads like English: *"give me `expression` for each `item` in `iterable` where `condition` holds."*

```python
nums = [1, 2, 3, 4, 5, 6]
[n * n for n in nums]              # [1, 4, 9, 16, 25, 36]   (like map)
[n for n in nums if n % 2 == 0]    # [2, 4, 6]               (like filter)
[n * n for n in nums if n > 3]     # [16, 25, 36]            (both)
```
Compare it with the loop you'd write in C:
```python
result = []
for n in nums:
    if n % 2 == 0:
        result.append(n)
```
Same result, but the comprehension is one line, and it's also faster.

Watch where the `if` goes:
```python
[n for n in nums if n > 3]               # filter: `if` at the END
[n if n > 3 else 0 for n in nums]        # transform: ternary at the START
```

Related forms you've already seen:
```python
(n for n in nums if n > 3)      # generator expression (lesson06's sum())
{n % 3 for n in nums}           # set comprehension
{w: len(w) for w in ["a", "bb"]}  # dict comprehension
```

Now look at the second line of the Part 3 example above. Once you see that `[n for n in nums if n % 2 == 0]` **is** `filter(is_even, nums)`, ft_filter is one line, plus the `None` case.

---

## Part 4: Iterator vs list (the subtle part)

```python
>>> f = filter(None, [0, 1, 2])
>>> f
<filter object at 0x7f...>
>>> list(f)
[1, 2]
>>> list(f)
[]          ← used up! an iterator can only be read once
```
The real `filter` is **lazy**: it computes nothing until you ask for items, and it reads only once. A list comprehension is **eager**: it builds the whole list right away.

So what should your `ft_filter` return? The subject forces a list comprehension, but the docstring says "Return an iterator". You have options:
- Return the list. It's simple, but `print(ft_filter(...))` shows `[1, 2]`, not `<filter object>`.
- Wrap the list in `iter(...)`. That gives back an iterator, so it matches the doc, and `next()` works on it.

Neither is a perfect copy. Pick one and **be able to justify it** during the defense. Test what the evaluator will probably try:
```python
next(ft_filter(None, [0, 5]))     # works with filter. With yours?
list(ft_filter(str.isupper, "aBcD"))   # strings are iterables too
ft_filter(lambda x: x, range(5))       # so is range
```

---

## Part 5: `filterstring.py`: arguments are always strings

```bash
python3 filterstring.py 'Hello the World' 4
```
`sys.argv` is `['filterstring.py', 'Hello the World', '4']`. The `4` is the **string** `'4'`. Every argument is a `str`, so *"if the type of any argument is wrong"* really means **"N can't be converted to an int"**.

`int()` raises `ValueError` when it fails (lesson05). Think about these cases:
```python
int("4")      # 4
int(" 4 ")    # 4      ← spaces are allowed!
int("-1")     # -1     ← allowed. Is it a valid N? Every word is longer than -1...
int("4.0")    # ValueError
int("²")      # ValueError (lesson05/06 again)
int("")       # ValueError
```
And what about `S`? `python3 filterstring.py 3 'Hello the World'`: here `S = "3"`, which is a valid string, and `N = 'Hello the World'`, which isn't an int. So the `int()` check catches that example by itself. Now think about `python3 filterstring.py 'Hello' 3`: should it work? (Yes. It prints `['Hello']`.)

The subject also says the string has *"no special characters (punctuation or invisible)"*. Is that a promise about the input, or a rule you have to enforce? Decide. If you enforce it, ex05's `string.punctuation` and `str.isprintable()` will help.

The error message is set **exactly** by the subject this time: `AssertionError: the arguments are bad`.

### Splitting words
```python
"Hello  the World".split(" ")   # ['Hello', '', 'the', 'World']   ← empty string!
"Hello  the World".split()      # ['Hello', 'the', 'World']
```
With `split(" ")`, two spaces produce an empty "word". Find out which one the subject's *"separated by space characters"* needs, and why `split()` with no argument is usually what you want.

---

## Part 6: Putting it together

The program needs **at least one comprehension and one lambda**. A natural layout:
1. Check `len(sys.argv)`, convert N with `int()`, and turn any failure into the AssertionError message.
2. Split S into words with a list comprehension, or use a comprehension to build the result.
3. Use a lambda as the test: `lambda word: len(word) > n`.
4. Print the result as a **list**, `['Hello', 'World']`, not as a filter object.

Bonus question: can `filterstring.py` use **your** `ft_filter` (`import ft_filter`) instead of the built-in? The Part 1 restriction is about `ft_filter.py`, but importing your own module is good practice. This is the reason for the `__name__` guard from lesson06.

Also: **Python 3.10** is required. Your venv runs 3.14. Don't use anything newer than 3.10 (you probably won't need to in this module, but keep it in mind).

---

## Quiz (answer in the chat)

1. What's the difference between `is_even` and `is_even()`?
2. Why does flake8 reject `f = lambda x: x + 1`? What do you write instead?
3. What does `filter(None, [0, "", "0", [], [0], None, False, 0.0])` return? (Be careful: two of these are trickier than they look.)
4. You call `list()` twice on the same filter object. What happens the second time, and why?
5. Why is `python3 filterstring.py 'Hello' 3` fine, while `python3 filterstring.py 3 'Hello'` is an error, even though both arguments are strings?
6. `"a  b".split(" ")` vs `"a  b".split()`: what does each one return?

## Then ex06
1. Fix the ex05 item below.
2. Rename `filerstring.py` → `filterstring.py`, and delete the `import string` / `print(filter.__doc__)` test code in `ft_filter.py` once you've copied the doc.
3. Write `ft_filter.py`, then test:
```bash
python3 -c "import ft_filter as f; print(f.ft_filter.__doc__ == filter.__doc__)"
python3 -c "import ft_filter as f; print(list(f.ft_filter(None, [0, 1, '', 'a', None, [0]])))"
python3 -c "import ft_filter as f; print(list(f.ft_filter(lambda x: x % 2, range(10))))"
python3 -c "import ft_filter as f; print(list(f.ft_filter(str.isupper, 'HeLLo')))"
```
4. Write `filterstring.py`, then test:
```bash
python3 filterstring.py 'Hello the World' 4      # ['Hello', 'World']
python3 filterstring.py 'Hello the World' 99     # []
python3 filterstring.py 3 'Hello the World'      # AssertionError: the arguments are bad
python3 filterstring.py                          # AssertionError: the arguments are bad
python3 filterstring.py 'a b' 1 extra            # AssertionError: the arguments are bad
python3 filterstring.py 'Hello' 4.5              # ?
python3 filterstring.py 'Hello  the   World' 2   # no '' in the output
python3 filterstring.py '' 0                     # ?
```
5. `uvx flake8 .` and say "review ex06".
