# Module 01 — Defense Prep

The questions an evaluator is likely to ask, with a short answer to practice for each.

---

## NumPy basics

**Why NumPy instead of lists?**
> "Vectorization: I write the operation once and it runs on every element, in C. No Python loop, much faster."

**What is `dtype`?**
> "The single type of every element in the array. `uint8` for images (0–255), `float64` after a division. NumPy converts silently, e.g. a string in a list turns everything into strings."

**What is broadcasting?**
> "When shapes differ, NumPy compares them from the right and reuses the smaller array for every position, like `255 - img` or `img * [1, 0, 0]`."

**Why `.tolist()` in ex00/ex01?**
> "The prototype returns a `list`, and the tester prints `type(bmi)`."

---

## Errors and validation

**Why `assert` when NumPy already raises?**
> "NumPy checks that the array can be built, not that the data makes sense. It accepts strings, bools and empty lists silently. My asserts check my rules up front, with clear messages, independent of the NumPy version."

**Why reject `bool`?**
> "`bool` is a subclass of `int`, so `isinstance(True, int)` is True."

**Raise or catch?**
> "Functions imported by the evaluator's tester (`give_bmi`, `slice_me`, `ft_load`) catch their own errors and return an empty value of the right type. Helper functions called only by my own `main()` can raise; `main()` catches everything."

---

## Images

**What's the shape of an image?**
> "(rows, columns, channels) = (height, width, 3). Pillow's `img.size` is the opposite: (width, height)."

**How do you check it's really a JPEG?**
> "`img.format`, which Pillow reads from the file's bytes. The extension proves nothing."

**Which errors can `Image.open` raise?**
> "FileNotFoundError, IsADirectoryError, PermissionError, UnidentifiedImageError, truncated files. All are `OSError`."

**What does `with` do?**
> "It guarantees the file is closed when the block ends, even on error. It's `try/finally` with `close()`."

**Is `arr` still defined after the `with` block?**
> "Yes. `with`, `if`, `for` and `try` don't create a scope; only functions, classes, modules and comprehensions do."

---

## Slicing

**Slice vs index?**
> "`[0:1]` keeps the dimension → (400, 400, 1). `[0]` removes it → (400, 400)."

**Does slicing copy the data?**
> "No, it's a view on the same memory. `.copy()` makes an independent array."

**Why `arr[100:500, 450:850]` and not `[x, y]`?**
> "NumPy indexes rows first (Y), then columns (X)."

---

## Transpose

**How does your transpose work?**
> "Two loops: the value at (i, j) goes to (j, i), in a new n × m grid."

**Why `[[0] * m for _ in range(n)]` and not `[[0] * m] * n`?**
> "`* n` repeats the reference to the same row, so writing one row would change all of them."

**Why is it slower than `.T`?**
> "`.T` doesn't move any data, it only changes how the memory is read. My loop copies every pixel in Python."

---

## Filters

**Why `.copy()`?**
> "`=` only creates a second name for the same array. Without a copy, writing into it would change the tester's image for the next filters."

**Why `255 - x` for invert?**
> "It's the opposite on the 0–255 scale, and it can't overflow."

**How do you make grey without `+`?**
> "Grey means R = G = B. I copy the green channel into red and blue, because the eye is most sensitive to green."

---

## Before the defense — checklist

- [ ] Every program runs with the subject's tester and matches the expected output (`is :` in ex01, `is:` in ex02).
- [ ] Try bad inputs: wrong types, empty lists, ragged rows, missing image, a text file named `.jpg`, a PNG.
- [ ] `flake8` on every file you turn in.
- [ ] `load_image.py` is the same (and correct) in ex02–ex05.
- [ ] No `__pycache__/`, no `.venv/` in the repo. Decide about `test.py` files and images.
- [ ] Run everything again from a fresh clone, with Python 3.10.
