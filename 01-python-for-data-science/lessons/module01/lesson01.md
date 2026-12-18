# Lesson 01: NumPy and the BMI (ex00)

ex00 introduces NumPy through a simple formula: the Body Mass Index. Run every snippet in `python3` inside the module's venv.

---

## Part 0: Read the subject first

```python
def give_bmi(height: list[int | float], weight: list[int | float]) -> list[int | float]:
def apply_limit(bmi: list[int | float], limit: int) -> list[bool]:
```
Expected output:
```
[22.507863455018317, 29.0359168241966] <class 'list'>
[False, True]
```
Things to notice:
- The return type is a **`list`**, not a NumPy array. `type(bmi)` must print `<class 'list'>`.
- `apply_limit` compares with the **`limit` parameter**. Never hardcode `26`.
- The subject asks you to handle errors: lists of different sizes, elements that aren't int or float.
- `list[int | float]` only works on **Python 3.10+**.

---

## Part 1: The BMI

$$\text{BMI} = \frac{\text{weight (kg)}}{\text{height (m)}^2}$$

```
165.3 / (2.71 × 2.71) = 165.3 / 7.3441 = 22.5078...
```
Usual ranges: < 18.5 underweight, 18.5–25 normal, 25–30 overweight, > 30 obese.
`height[i]` goes with `weight[i]`: one BMI per person.

---

## Part 2: Why NumPy?

With plain lists you need a loop:
```python
bmi = []
for h, w in zip(height, weight):
    bmi.append(w / h ** 2)
```
With NumPy you write the math **once**, and it runs on every element:
```python
import numpy as np

h = np.array([2.71, 1.15])
w = np.array([165.3, 38.4])
w / h ** 2          # array([22.50786346, 29.03591682])
```
This is **vectorization**: `h ** 2` squares every element, `/` divides element by element. The loop runs in C, so it's much faster on big data.

### Comparisons work on every element too
```python
bmi = np.array([22.5, 29.0])
bmi > 26            # array([False,  True])
```
That's the whole logic of `apply_limit`.

### Back to a list: `.tolist()`
```python
(w / h ** 2).tolist()   # [22.507863455018317, 29.0359168241966]
```
Without it, `type(bmi)` prints `<class 'numpy.ndarray'>` and the output doesn't match.

---

## Part 3: `dtype`, one type for the whole array

NumPy picks **one** type for all the elements:
```python
np.array([1, 2.5]).dtype     # float64: the ints became floats
np.array([1, "a"]).dtype     # <U21: EVERYTHING became a string, no error!
```
NumPy doesn't complain about a string in your list. It silently converts everything.
**So check the types yourself, before calling `np.array`.**

---

## Part 4: Checking the input

```python
assert isinstance(height, list), "height must be a list"
assert len(height) == len(weight), "height and weight must be the same size"
for n in height:
    assert isinstance(n, (int, float)) and not isinstance(n, bool), \
        "height elements must be int or float"
    assert n > 0, "height must be positive"
```
- `isinstance(n, (int, float))`: the second argument can be a **tuple of types**.
- `bool` must be rejected separately: `isinstance(True, int)` is `True` (bool is a subclass of int, the same trap as module00 ex03).
- A height of `0` would mean dividing by zero → `inf`.

### Common mistakes made along the way
```python
assert not isinstance(n, float) and not isinstance(n, int)   # ✗ backwards: rejects valid numbers
h = np.array(height).dtype                                  # ✗ .dtype is the TYPE, not the array
raise(f"error: {e}")                                        # ✗ you can't raise a string
sys.exit(1)                                                 # ✗ never exit inside a library function
```

---

## Part 5: Raise or catch?

The usual rule: **a function raises, and the caller decides**.
But here `give_bmi.py` has no `main()`: the **evaluator's** tester imports it, and the subject forbids uncaught exceptions. So the function protects itself:
```python
try:
    ...checks and computation...
    return result.tolist()
except AssertionError as e:
    print(f"AssertionError: {e}")
    return []
```
Why `[]` and not `None`: it keeps the promised return type (`list`), and `apply_limit(give_bmi(bad, bad), 26)` still works instead of crashing again.

> **Short answer:** "Normally a function raises and lets the caller decide. Here the module is called by a tester I don't control, and uncaught exceptions are forbidden, so it catches, prints, and returns an empty list of the right type."
