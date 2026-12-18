# Lesson 02: 2D arrays, shape and slicing (ex01)

---

## Part 0: Read the subject first

```python
def slice_me(family: list, start: int, end: int) -> list:
```
Expected output:
```
My shape is : (4, 2)
My new shape is : (2, 2)
[[1.8, 78.4], [2.15, 102.7]]
My shape is : (4, 2)
My new shape is : (1, 2)
[[2.15, 102.7]]
```
Things to notice:
- **`is : `** with a space before the colon (different from ex02, which has `is:`).
- The function prints the shapes; the tester prints the list.
- "You must use the slicing method."

---

## Part 1: A 2D array is a table

```python
family = [[1.80, 78.4],     # row 0: [height, weight]
          [2.15, 102.7],    # row 1
          [2.10, 98.5],     # row 2
          [1.88, 75.2]]     # row 3
```
`shape` = (rows, columns). Lists don't have it; NumPy arrays do:
```python
np.array(family).shape     # (4, 2)
```

---

## Part 2: Slicing `[start:end]`

From `start` **up to but not including** `end`:
```python
family[0:2]    # rows 0 and 1 → shape (2, 2)
```
Negative indexes count from the end:
```
index:     0    1    2    3
negative: -4   -3   -2   -1
```
`family[1:-2]` → from row 1 up to (not including) row 2 → **only row 1** → shape (1, 2).

Slicing **never crashes** on out-of-range indexes: `family[0:100]` just gives the whole list.

### Slice vs index
```python
arr[0:1]   # a slice: KEEPS the dimension   → shape (1, 2)
arr[0]     # an index: REMOVES the dimension → shape (2,)
```
This difference comes back in ex03, ex04 and ex05.

---

## Part 3: Validate before NumPy

Check everything **before** `np.array(...)`:
```python
assert isinstance(family, list) and len(family) > 0, \
    "family must be a non-empty list"
assert all(isinstance(row, list) for row in family), \
    "each row must be a list"
assert all(len(row) == len(family[0]) for row in family), \
    "all rows must be the same size"
for index in (start, end):
    assert isinstance(index, int) and not isinstance(index, bool), \
        "start and end must be int"
```
`all(...)` returns True only if the condition is True for every element.

### Trap: `isinstance` checks ONE object
```python
isinstance((end, start), int)   # ✗ checks if the TUPLE is an int → always False
isinstance(n, (int, float))     # ✓ a tuple of TYPES is fine as the 2nd argument
```

---

## Part 4: "NumPy already raises ValueError, why assert?"

For ragged rows, NumPy (1.24+) raises:
```
ValueError: setting an array element with a sequence... inhomogeneous shape...
```
But your own checks still matter:
1. **NumPy only catches that one case.** These all pass silently:
   ```python
   np.array([[1, "x"]])      # strings
   np.array([[True, False]]) # bools
   np.array("abc")           # a 0-D array, shape ()
   np.array([])              # shape (0,)
   ```
2. **Version dependent:** before NumPy 1.24, ragged rows only gave a warning.
3. **Clear messages:** "all rows must be the same size" vs NumPy's long internal message.
4. **The subject asks for it**, and your function defines its own rules (validate inputs, fail early).

Keep `except (ValueError, TypeError)` as a safety net for anything you didn't think of.
**Watch for typos in exception names** (`TypsoeError`): Python only looks up that name when an exception reaches that line, and then it crashes with `NameError`.

> **Short answer:** "NumPy checks that the array can be built, not that the data makes sense for my function. My asserts enforce my rules up front, with clear messages, independent of the NumPy version."
