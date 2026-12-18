# Lesson 01: Python data structures

Most people learn data structures as "list uses `[]`, dict uses `{}`". That doesn't get you far. What helps is knowing **what is happening in memory**, because that explains every weird bug before you hit it.

Open a REPL (`python3`) and **run every snippet yourself**. If you only read them, you'll forget them.

---

## Part 1: Variables are labels, not boxes

This idea is the base for everything else.

In C, `int x = 5` makes a box called `x` that holds 5. In Python, `x = 5` creates an **object** `5` somewhere in memory, then **sticks a label** `x` on it.

```python
a = [1, 2, 3]
b = a          # no copy. b is a second label on the SAME list
b.append(4)
print(a)       # [1, 2, 3, 4]  ← surprise?
print(a is b)  # True: same object
print(id(a), id(b))  # same memory address
```

Every object has three things:
- **identity**: `id(x)`, its address. You compare identities with `is`.
- **type**: `type(x)`, which never changes.
- **value**: the content, compared with `==`.

```python
x = [1, 2]
y = [1, 2]
x == y   # True: same value
x is y   # False: two different objects
```

> **Rule:** use `is` only for `None` (`if x is None`). Use `==` for everything else.

---

## Part 2: Mutable vs immutable (the most important split)

| Immutable (can't change in place) | Mutable (can change in place) |
|---|---|
| `int`, `float`, `bool`, `str`, `tuple`, `frozenset`, `None` | `list`, `dict`, `set` |

"Immutable" means **the object** can't change. The **label** can still move to a different object:

```python
s = "hello"
print(id(s))
s = s + "!"       # this builds a NEW string and moves the label
print(id(s))      # different id

lst = [1]
print(id(lst))
lst.append(2)     # changes the SAME object
print(id(lst))    # same id
```

### The classic interview trap
```python
def add_item(item, bucket=[]):
    bucket.append(item)
    return bucket

print(add_item(1))  # [1]
print(add_item(2))  # [1, 2]  ← ?!
```
Python creates the default value **once**, when it defines the function, not on every call. Every call shares that same list. The fix is `bucket=None`, then `if bucket is None: bucket = []`. You'll see this pattern in FastAPI code.

---

## Part 3: The four structures, from the inside

### `list`: an ordered, dynamic array
Under the hood it's an array of **pointers** to objects. That's why a list can hold mixed types: `[1, "a", None]`.

```python
nums = [10, 20, 30]
nums[0]          # O(1): jumps straight to the index
nums.append(40)  # O(1): fast at the end
nums.insert(0, 5)# O(n): every other element has to shift
30 in nums       # O(n): checks one by one
```
Use a list when **order matters** and you access items by position.

### `tuple`: a frozen list
```python
point = (3, 4)
point[0] = 9     # TypeError: you can't change it
x, y = point     # unpacking, which you'll use all the time
single = (5,)    # the COMMA makes a tuple, not the parentheses
type((5))        # int!
```
Use a tuple for **fixed records** (coordinates, a database row, several return values). Because it's immutable, it is **hashable**, so it can be a dict key. That leads to the next idea.

### Hashing (this is how dict and set work)
`hash(x)` turns a value into an integer. A dict or set uses that integer to compute **where in memory** the item lives, so there's no searching.

```python
hash("hello")    # some int
hash((1, 2))     # works
hash([1, 2])     # TypeError: unhashable type: 'list'
```
**Why can't a list be hashed?** Its content could change, so its hash would change, and the dict would look for it in the wrong place. **Only immutable things can be hashed** (strictly: things whose hash never changes).

### `set`: unique items, no order
```python
s = {3, 1, 2, 3, 3}
print(s)          # {1, 2, 3}: duplicates are gone
2 in s            # O(1)! A hash lookup, no loop
s[0]              # TypeError: there are no positions
empty = set()     # NOT {}, because {} is an empty dict
```
Set math is powerful:
```python
a, b = {1, 2, 3}, {2, 3, 4}
a | b   # union
a & b   # intersection
a - b   # difference
```
Try this one:
```python
print({"Hello", "tutu!"})
```
Run it in several **separate** `python3` processes. Does the order always stay the same? Look up `PYTHONHASHSEED`. **This matters for ex00.**

### `dict`: key → value, using a hash table
```python
user = {"name": "prismo", "age": 20}
user["name"]          # O(1)
user["email"]         # KeyError
user.get("email")     # None, no crash
user["age"] = 21      # update
user["city"] = "X"    # insert
del user["city"]
for k, v in user.items(): print(k, v)
```
- Keys must be **hashable**. Values can be anything.
- Since Python 3.7, dicts **keep insertion order** (guaranteed).
- `"name" in user` checks the **keys**, not the values.

---

## Part 4: Copies (where bugs hide)

```python
original = [[1, 2], [3, 4]]
shallow = original.copy()      # or list(original) or original[:]
shallow[0].append(99)
print(original)  # [[1, 2, 99], [3, 4]]  ← the inner lists are SHARED

import copy
deep = copy.deepcopy(original) # copies everything, all the way down
```
A shallow copy gives you a new outer list holding **the same inner labels**. Draw it on paper if it doesn't click yet.

---

## Part 5: The cheat sheet

| Need | Use | Why |
|---|---|---|
| Ordered items, accessed by index | `list` | O(1) index |
| A fixed record, or a dict key | `tuple` | immutable and hashable |
| "Is X in here?", or no duplicates | `set` | O(1) `in` |
| Look up a value by name or ID | `dict` | O(1) by key |

**Where this goes in FastAPI:** a JSON object becomes a `dict` and a JSON array becomes a `list`. Pydantic models are basically dicts with rules. Your in-memory "task database" before you add Postgres will be `dict[int, Task]`. Picking the right structure is backend design.

---

## Quiz (answer it in the chat before you start ex00)

1. `a = (1, [2, 3])`. Can you run `a[1].append(4)`? Is `a` still "immutable"? Can `a` be a dict key?
2. Why does `{[1, 2]: "x"}` crash but `{(1, 2): "x"}` works?
3. `x = 1000; y = 1000; x is y` vs `x = 5; y = 5; x is y`. Try both in the REPL and also inside a `.py` file. Why might they differ? (Look up "small int caching".)
4. What's the difference between `lst = lst + [1]` and `lst += [1]` when another variable also points to `lst`?
5. In ex00, a **tuple** has to end up as `('Hello', 'France!')`. You can't modify a tuple, so what are your options? And for the set: you can't index it, so how do you get `'tutu!'` out and put the new value in?

Don't jump to the answer for #5. Think about Part 2 (labels vs objects) and you'll find two or three valid approaches. Then write `Hello.py` and tell me "review ex00".