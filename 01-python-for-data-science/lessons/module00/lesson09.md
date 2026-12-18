# Lesson 09: Generators, `yield`, and drawing on the terminal

ex08 = `Loading.py`: write `ft_tqdm`, your own copy of the progress bar library **tqdm**, using `yield`.

```
$> python tester.py
100%|[===============================================================>]| 333/333
100%|                                                                  | 333/333 [00:01<00:00, 191.61it/s]
```
The first line is yours, the second is the real tqdm. Only `os` is allowed.

⚠️ The file name is **`Loading.py`** with a capital **L**. Yours is `loading.py`. Linux file names are case-sensitive, so `from Loading import ft_tqdm` won't find `loading.py`. Rename it.

---

## Part 0: Set up the comparison

The tester imports the real tqdm, so install it in your venv first:
```bash
cd ~/Desktop/in-progrss/task-api/python_modules
.modules_venv/bin/pip install tqdm
```
Then create `ex08/tester.py` with the exact code from the subject. It's for you; don't turn it in.

Run the real thing and **watch it**: the bar fills up **on the same line**. Nothing scrolls. Part 4 explains how.

---

## Part 1: Iterators: what a `for` loop really does

```python
for x in [10, 20]:
    print(x)
```
is really:
```python
it = iter([10, 20])     # get an iterator
while True:
    try:
        x = next(it)    # ask for the next value
    except StopIteration:
        break           # no more values
    print(x)
```
Anything that works with `iter()` and `next()` can go in a `for`. You've already met this in lesson07 Part 4: `filter` returns an iterator, and it gets used up.

---

## Part 2: Generators and `yield`

A function that contains `yield` is a **generator function**. Calling it **doesn't run it**. It gives back a generator object, which is an iterator:

```python
def count_to(n):
    print("start")
    for i in range(n):
        print(f"  about to yield {i}")
        yield i
        print(f"  resumed after {i}")
    print("end")

g = count_to(2)      # prints NOTHING yet
next(g)              # start / about to yield 0       → returns 0
next(g)              # resumed after 0 / about to yield 1 → returns 1
next(g)              # resumed after 1 / end → raises StopIteration
```
**Type this into a Python shell and run it.** It's the whole idea of the exercise.

`yield` **pauses** the function, hands one value to the caller, and freezes every local variable. On the next `next()`, it continues from exactly that line.

### Why tqdm needs this
```python
for elem in ft_tqdm(range(333)):
    sleep(0.005)          # the caller's work
```
The loop goes back and forth between your generator and the caller:
1. your code draws the bar, then `yield`s an element
2. the caller does its `sleep`
3. the next `next()` resumes your code, which draws the bar again and yields the next element
4. ...

Your generator never sees the `sleep`. It only knows "I'm being asked for item number i". That's enough to draw a bar.

### `return` vs `yield`
```python
def as_list(n):  return [i for i in range(n)]   # builds everything, then returns once
def as_gen(n):
    for i in range(n):
        yield i                                   # one at a time, on demand
```
`as_gen(10**12)` is instant and uses almost no memory. `as_list(10**12)` will never finish. Lazy vs eager, same as lesson07.

FastAPI link: `yield` dependencies (`def get_db(): db = ...; yield db; db.close()`) and `StreamingResponse` work exactly like this. The code before `yield` runs first, then the request is handled, then the code after `yield` runs.

### The prototype says `-> None`?
```python
def ft_tqdm(lst: range) -> None:
```
A generator function doesn't return `None`; calling it returns a generator. The subject's hint is wrong. The correct annotation is `-> Generator` (from `typing`), but **only `os` is allowed**. Options: copy the subject's prototype, or use the most accurate thing you're allowed to. Pick one and be ready to explain why. Also be ready to explain the difference between what the function *returns* and what it *yields*.

---

## Part 3: The math of the bar

For item `i` (counting from 0) out of `total`:
```python
done = i + 1                       # how many are finished?  (careful: off by one!)
percent = done / total             # 0.0 → 1.0
filled = int(percent * bar_width)  # how many '=' characters
```
Things to figure out:
- `total`: `len(lst)` works on `range`. (What would happen with a generator as input? `len()` fails. tqdm handles that, but you don't need to.)
- When exactly do you draw: **before** or **after** the `yield`? Run the tester and watch whether your bar reaches 100% at the end, or stops at 332/333.
- The subject's output: `[====...====>]`. There's an arrow `>` at the head. What does the bar look like at 0%? At 100%?
- The percentage is padded to 3 characters: `  5%`, ` 50%`, `100%`. That's f-string alignment:
```python
f"{5:>3}%"      # '  5%'
f"{100:>3}%"    # '100%'
f"{'=' * 4:<10}|"  # '====      |'  ← pad on the right to width 10
```
- The counter on the right: `333/333`. tqdm pads the current number to the width of the total: ` 42/333`.

---

## Part 4: Drawing on the same line: `\r`

```python
print("hello", end="")     # no newline
print("\rHE", end="")       # \r = carriage return: back to column 0
# terminal now shows: HEllo
```
`\r` moves the cursor back to the start of the line **without** going down. Then you overwrite. That's how the bar animates in place.

Two things will bite you:
1. **Leftovers**: if the new text is shorter than the old text, the end of the old text stays visible (`HEllo` above). A bar of constant width avoids that.
2. **Buffering**: Python's stdout keeps text in a buffer until it sees a `\n`. With `end=""`, you may see **nothing** until the loop ends. Fix: `print(..., end="", flush=True)`.

And who prints the final newline? Look at the tester: it does `print()` after the loop. So your function should **not** end with a `\n`, or you'd get an empty line.

---

## Part 5: Terminal width: `os.get_terminal_size()`

```python
import os
os.get_terminal_size()          # os.terminal_size(columns=120, lines=30)
os.get_terminal_size().columns  # 120
```
The bar should fill the line: `columns` minus the text around it (`100%|`, `| 333/333`, the brackets). Resize your terminal and rerun: the real tqdm adapts, and yours should too.

**Trap:** when stdout isn't a terminal (a pipe, a file, VS Code's "Run" button sometimes), it raises `OSError`:
```bash
python3 tester.py | cat     # → OSError: [Errno 25] Inappropriate ioctl for device
```
An uncaught exception = 0. Catch it and fall back to a default width (80 is the classic one).

When should you measure: once before the loop, or at every step? Think about the cost vs what happens if someone resizes mid-loop.

---

## Part 6: What you can't copy

Real tqdm shows `[00:01<00:00, 191.61it/s]`: elapsed time, remaining time, speed. That needs a clock, and the subject only allows `os`, so the subject's own expected output leaves it out. Copy everything else: the percentage, the bar, the counter.

---

## Quiz (answer in the chat)

1. What does `g = count_to(3)` print, and why?
2. What happens when a generator reaches the end of the function?
3. Does `ft_tqdm` really return `None`? What does calling it give you?
4. What does `\r` do, and why do you need `flush=True` with `end=""`?
5. Why does `python3 tester.py | cat` crash a naive version, and how do you avoid it?
6. Do you draw before or after `yield`? What goes wrong with the other choice?

## Then ex08
1. ⚠️ First, the 3 bugs that are still open:
   - `ex07/sos.py`: `"O": "--- "` and `"W": ".-- "` (`sos` still prints `... -- ...`)
   - `ex06/filterstring.py`: `arguements` → `arguments`
2. `mv loading.py Loading.py`, `pip install tqdm`, create `tester.py`
3. Write `ft_tqdm` (`import os`, one function, `yield`, no `main` needed: this file is a module imported by the tester)
4. Test:
```bash
python3 tester.py                      # compare the two lines
python3 tester.py | command cat        # must not crash
python3 -c "import Loading; g = Loading.ft_tqdm(range(3)); print(g)"   # <generator object ...>
python3 -c "import Loading; print(list(Loading.ft_tqdm(range(5))))"    # bar, then [0, 1, 2, 3, 4]
```
Then try with a narrow terminal and a wide one.
5. `flake8 .` and say "check ex08".
