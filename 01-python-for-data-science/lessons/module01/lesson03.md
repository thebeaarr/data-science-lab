# Lesson 03: Images, Pillow and `with` (ex02)

---

## Part 0: Read the subject first

```python
def ft_load(path: str) -> array:
```
Expected output:
```
The shape of image is: (257, 450, 3)
[[[19 42 83]
  [23 42 84]
  ...
```
- **`is:`** with no space before the colon.
- Handle "at least JPG and JPEG", and "any error with a clear error message".
- Return the **NumPy array** (not `.tolist()`): NumPy prints `...` for big arrays itself.
- ex03, ex04 and ex05 all reuse `ft_load`, so make it solid.

---

## Part 1: What an image file really is

A `.jpg` is **compressed bytes** with a signature ("magic bytes") at the start:
```
$ head -c 4 photo.jpg | xxd
ffd8 ffe0        ← every JPEG starts with FF D8 FF
```
| Format | Starts with | Compression | Use |
|---|---|---|---|
| JPEG | `FF D8 FF` | lossy | photos |
| PNG | `89 50 4E 47` | lossless + transparency | screenshots, logos |
| GIF | `GIF8` | lossless, 256 colors | animations |

---

## Part 2: An image is a 3D array

```
shape = (257, 450, 3)
         │    │    └── 3 channels: Red, Green, Blue
         │    └─────── 450 pixels wide (columns, X)
         └──────────── 257 pixels tall (rows, Y)
```
Each value is a **`uint8`**: an integer from 0 to 255.
```
[0 0 0] black   [255 255 255] white   [255 0 0] red   [19 42 83] dark blue
```

---

## Part 3: Pillow (PIL)

PIL was the original library, abandoned around 2011. **Pillow** is its maintained fork: you `pip install pillow` but `import PIL`.
```python
from PIL import Image
import numpy as np

img = Image.open(path)
img.format          # 'JPEG': what Pillow found in the BYTES
img.mode            # 'RGB', 'L' (grey), 'RGBA' (transparency)
img.size            # (450, 257) → (WIDTH, HEIGHT) ⚠️
img = img.convert("RGB")      # guarantees exactly 3 channels
arr = np.array(img)           # shape (257, 450, 3) → (HEIGHT, WIDTH, 3)
```
### ⚠️ `size` vs `shape`
Pillow thinks "x, y" like a screen; NumPy thinks "rows, columns" like a table. **The order is reversed.**

### Modes
| Mode | Channels | shape |
|---|---|---|
| `RGB` | 3 | (h, w, 3) |
| `L` | 1 | (h, w) |
| `RGBA` | 4 | (h, w, 4) |

---

## Part 4: `Image.open()`: what it accepts

It tries any file, and decides by the **content**, not the extension:
```
real JPEG renamed fake.png   → opens fine, format = JPEG
text file renamed notes.jpg  → UnidentifiedImageError
```
So `path.endswith(".jpg")` proves nothing. Check `img.format == "JPEG"` instead.

### The errors
| Situation | Exception |
|---|---|
| file doesn't exist | `FileNotFoundError` |
| path is a folder | `IsADirectoryError` |
| no permission | `PermissionError` |
| not an image | `PIL.UnidentifiedImageError` |
| corrupted (cut) JPEG | `OSError: image file is truncated` |

**All of them are subclasses of `OSError`**, so one `except OSError` catches them all.
`print(f"{type(e).__name__}: {e}")` shows the exact one (two underscores on each side: `__name__`, not `__name`).

### `open()` is lazy
`Image.open()` reads only the **header** (format, size, mode). The pixels are decoded later (`convert`, `np.array`, `load`).
So a corrupted file can pass `open()` and fail later: keep `convert` and `np.array` **inside the same `try`**.

---

## Part 5: `with ... as ...:` (context managers)

```python
with Image.open(path) as img:
    arr = np.array(img)
# the file is closed here, automatically
```
It's a short, safe way to write:
```python
img = Image.open(path)
try:
    arr = np.array(img)
finally:
    img.close()          # always runs: success, error, return
```
Step by step: create the object → `__enter__()` → the block runs → `__exit__()` closes it, **whatever happens** (normal end, failed `assert`, `return`, any exception).

- `with` does **not catch** errors: it cleans up and lets them continue to your `except`.
- `img = img.convert("RGB")` inside the block is fine: `with` remembers the **original** object.
- Works with anything that has `__enter__` / `__exit__`: `open("file.txt")`, locks...

### Scope: `arr` exists after the block
Only `def`, `class`, the module and comprehensions create a new scope. **`with`, `if`, `for`, `while`, `try` don't.**
A variable created inside a `with` block belongs to the function, so `arr` is usable after it (if the line actually ran).
The pixels are safe after closing: `np.array(img)` **copied** them into memory.

> **Short answer:** "`with` guarantees the file is closed when the block ends, even on error. It's `try/finally` with `close()`, just shorter and safer."
