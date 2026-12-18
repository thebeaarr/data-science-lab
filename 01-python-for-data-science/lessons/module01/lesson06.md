# Lesson 06: Color filters with limited operators (ex05)

---

## Part 0: Read the subject first

5 functions, each takes an image array, and must **display** and **return** a filtered image with the **same shape** `(rows, cols, 3)`.

Allowed operators (you don't have to use them all):
```
invert: =  +  -  *
red:    =  *
green:  =  -
blue:   =
grey:   =  /
```
The tester uses `landscape.jpg` and prints `ft_invert.__doc__`.

---

## Part 1: ⚠️ Never change the caller's array

The tester passes the **same** `array` to all 5 functions. If one function writes into it, the next ones get a damaged image.

### `=` never copies
```python
copy_arr = array          # ✗ a second NAME for the same image
copy_arr[:, :, 0] = 0     # → array is changed too
```
```
array    ──┐
           ├──►  [one image in memory]
copy_arr ──┘
```
### Real copies
```python
copy_arr = array.copy()   # ✓ the clearest
np.copy(array)            # ✓
np.array(array)           # ✓ (copies by default)
```
- A **copy is needed** when you write **into** the array (`copy_arr[:, :, 0] = ...`).
- Operations like `255 - array` or `array * mask` already **create a new array**, so no copy is needed.

---

## Part 2: Channels

```python
array[:, :, 0]    # red channel of every pixel   → (rows, cols)
array[:, :, 1]    # green
array[:, :, 2]    # blue
```
Assigning to a slice fills every pixel at once: `img[:, :, 0] = 0`.

| Filter | keep | set to 0 |
|---|---|---|
| red | 0 | 1, 2 |
| green | 1 | 0, 2 |
| blue | 2 | 0, 1 |

⚠️ `[:, :, :2]` means channels **0 and 1** ("up to but not including 2"). Prefer single indexes.

---

## Part 3: Broadcasting

NumPy compares shapes **from the right**; when they match (or one is 1 / missing), the smaller array is reused for every position.
```
img   shape:  (257, 450, 3)
mask  shape:            (3,)    ← matches the 3 channels
```
```
pixel  [ 19,  42,  83]
mask   [  1,   0,   0]
result [ 19,   0,   0]     element by element
```
A single number (`255`) is broadcast to everything.

### dtype detail
```python
img * np.array([1, 0, 0], dtype=np.uint8)   # stays uint8 ✓
img * [1, 0, 0]                             # becomes int64
```

---

## Part 4: `uint8` overflow

Pixels are 0–255 and **wrap around** silently:
```python
np.uint8(250) + 10     # 4
np.uint8(5) - 10       # 251
-np.uint8(19)          # 237 (256 - x), not 236
```
Safe operations: `255 - x` (always 0–255), `x - x` (always 0), `x * 0` / `x * 1`.

---

## Part 5: The 5 filters

| Function | How | Why it's allowed / safe |
|---|---|---|
| `ft_invert` | `255 - array` | the opposite on 0–255; can't overflow |
| `ft_red` | `array * [1, 0, 0]` (uint8) | × 1 keeps, × 0 removes |
| `ft_green` | `c[:, :, 0] = c[:, :, 0] - c[:, :, 0]` (and channel 2) | x − x = 0, no `*` allowed |
| `ft_blue` | `c[:, :, 0] = 0`, `c[:, :, 1] = 0` | only `=` allowed |
| `ft_grey` | `c[:, :, 0] = array[:, :, 1]`, same for 2 | R = G = B without `+` |

### Grey in detail
A pixel is grey when **R = G = B**. The usual average `(R + G + B) / 3` needs `+`, which is **forbidden**.
So copy one channel into the other two: every pixel becomes `[G, G, G]`.
**Why green:** the eye is most sensitive to it. The standard brightness formula is `0.299 R + 0.587 G + 0.114 B` (green ≈ 59%).
`np.mean` / `.sum()` are functions, not operators; some evaluators accept them, others don't. Copying a channel avoids the discussion.

### `/` and floats
```python
array / 255     # float64 in 0.0–1.0: imshow shows floats correctly only in 0–1
```
Assigning a float result back into a `uint8` array (e.g. `c[:, :, 0] = array[:, :, 1] / 1`) converts it back to integers.

---

## Part 6: Bad input

`ft_load` returns `np.array([])` on failure, and `[:, :, 0]` on it crashes. Check first:
```python
if not isinstance(array, np.ndarray) or array.ndim != 3 or array.shape[2] != 3:
    print("Error: the image must be an RGB array (rows, cols, 3)")
    return array
```
