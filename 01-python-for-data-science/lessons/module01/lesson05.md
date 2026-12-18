# Lesson 05: Transposing by hand (ex04)

---

## Part 0: Read the subject first

Expected output:
```
The shape of image is: (400, 400, 1) or (400, 400)
[[[167] [180] [194] ... ]]]
New shape after Transpose: (400, 400)
[[167 180 194 ... 64 50 72]
 ...
```
- **Cut a square** (the same 400×400 as ex03), then transpose it.
- "You have to do the transpose yourself, **no library is allowed** for the transpose." No `.T`, no `np.transpose`.
- The result is **2D**: `(400, 400)`.

---

## Part 1: What transposing means

Rows become columns: the value at **(row i, col j)** moves to **(row j, col i)**.
```
original        transposed
[[1 2 3]        [[1 4]
 [4 5 6]]        [2 5]
                 [3 6]]
(2, 3)          (3, 2)
```
On an image it's a **mirror across the diagonal** (top-left → bottom-right). It looks like a rotation, but it's a flip: the left side ends up at the top.

---

## Part 2: The algorithm

```python
def transpose_matrix(matrix: list) -> np.ndarray:
    m, n = len(matrix), len(matrix[0])          # m rows, n columns
    transposed = [[0] * m for _ in range(n)]     # n rows × m columns (swapped)
    for i in range(m):
        for j in range(n):
            transposed[j][i] = matrix[i][j]
    return np.array(transposed)
```

### ⚠️ Why a comprehension, and not `[[0] * m] * n`
```python
grid = [[0] * 3] * 2      # 2 references to the SAME row
grid[0][0] = 9
grid                      # [[9, 0, 0], [9, 0, 0]]  ← both rows changed!
```
`* n` copies the **reference**, not the list. The comprehension creates **n separate lists**.

---

## Part 3: 2D in, 2D out

If you transpose `square[:, :, 0:1].tolist()`, each "pixel" is a one-element list `[167]`. The loop moves those little lists around and the result stays 3D `(n, m, 1)`.
Make it 2D first with an **index**: `square[:, :, 0]` → `(400, 400)`.

---

## Part 4: Checking it

```python
(transpose_matrix(sq.tolist()) == sq.T).all()    # True
```
Using `.T` **only to test** your own result is fine.

### Read the numbers
The transposed first **row** = the original first **column**:
```
square column 0:   167, 161, 163, ...
transposed row 0: [167 161 163 ... ]
```
⚠️ The subject's expected output shows `[[167 180 194 ...`, which is the square's first **row**, i.e. the data before transposing. The subject says "Your array after the transpose can be different". Show the evaluator that your row 0 = the original column 0.

---

## Part 5: Speed

The loop copies every pixel in Python: ~0.1 s on 400×400, ~0.65 s on the full image.
NumPy's `.T` is instant because it **doesn't move any data**: it only changes how the memory is read (strides). The subject forbids it here, so loops are the expected solution.
