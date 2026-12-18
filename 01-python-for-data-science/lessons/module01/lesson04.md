# Lesson 04: Zoom = slicing, and matplotlib (ex03)

---

## Part 0: Read the subject first

Expected output:
```
The shape of image is: (768, 1024, 3)
[[[120 111 132] ... ]]]
New shape after slicing: (400, 400, 1) or (400, 400)
[[[167]
  [180] ... ]]]
```
- Files to turn in: `load_image.py` **and** `zoom.py`: the loader copy is graded too.
- Display the zoomed image with the **scale on the X and Y axes**.
- "The program must not stop abruptly": handle every error.

---

## Part 1: Zooming is slicing rows and columns

```python
zoom = arr[100:500, 450:850]     # (400, 400, 3)
```
| Position | Slice | Axis | Meaning |
|---|---|---|---|
| 1st | `100:500` | rows (Y) | 400 rows, from top to bottom |
| 2nd | `450:850` | columns (X) | 400 columns, from left to right |
| 3rd | not given | channels | all 3 kept (same as `:`) |

⚠️ matplotlib displays **x first**, but NumPy indexes **rows (y) first**: `arr[y, x]`, not `arr[x, y]`.

To pick the area: show the full image with `plt.imshow(arr); plt.show()` and read the coordinates from the axes.

---

## Part 2: One channel, keeping the shape

```python
zoom[:, :, 0:1].shape    # (400, 400, 1)  slice: keeps the dimension → [[[167] [180] ...
zoom[:, :, 0].shape      # (400, 400)     index: removes it → [[167 180 ...
```
Channel 0 is **red**. It looks like a black-and-white photo, but it's the red channel, not a real grey (greens look darker).

---

## Part 3: Views, not copies

**Slicing doesn't copy the data.** `zoom` is a *view*: a window into the same memory as `arr`.
```python
zoom[0, 0] = 0     # this also changes arr!
zoom.copy()        # an independent copy
```
That's why slicing is instant even on huge images. It matters a lot in ex05.

---

## Part 4: Displaying with matplotlib

```python
import matplotlib.pyplot as plt

plt.imshow(img, cmap="gray")   # numbers → picture: 0 black, 255 white
plt.show()                     # opens the window, BLOCKS until you close it
```
- The **axes (0, 50, 100...)** are the "scale on the x and y axis". They're on by default: never `plt.axis("off")`.
- **`cmap="gray"`**: without it, a 1-channel image is drawn with the default "viridis" colors (purple → yellow).
- matplotlib 3.10 accepts `(400, 400, 1)` directly (it drops the extra dimension).

---

## Part 5: Program structure and errors

```python
def main():
    """..."""
    try:
        img = ft_load("animal.jpeg")
        assert img.size != 0, "could not load the image"
        ...
    except AssertionError as e:
        print(f"AssertionError: {e}")
    except Exception as e:
        print(f"{type(e).__name__}: {e}")
```
- `ft_load` returns `np.array([])` on failure. Slicing that crashes: `IndexError: too many indices for array`. So **check `img.size` first**.
- Check the image is 3D and big enough (`arr.ndim == 3`, `arr.shape[0] >= 500`, `arr.shape[1] >= 850`). Otherwise a smaller image silently gives a smaller result.
- `except Exception` at the end is the final net: nothing escapes.

### Raise vs catch, again
- `ft_load` is imported by the evaluator's tester → it **catches** its own errors.
- `slice_me` / `cut_square` is only called by **your** `main()` → it can **raise**, `main()` catches.
