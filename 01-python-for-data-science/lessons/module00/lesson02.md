# Lesson 02: Time and string formatting

Run every snippet in `python3`. If you only read them, you won't remember them.

---

## Part 1: What is "time" to a computer?

A computer doesn't store "Oct 21 2022". It stores **one number: seconds since an agreed starting point**, called the **Unix epoch**: `1970-01-01 00:00:00 UTC`.

```python
import time
time.time()        # 1764798000.123456 → a float: seconds since the epoch
```

- It's a **float** because the part after the decimal point holds sub-second precision.
- That number means the same moment everywhere on Earth. It has **no time zone**. "Oct 21" or "21 Oct" is only a *display* of that number, and the display depends on where you are and which format you pick.

> **Key idea:** store the number, format it only when you show it.
> This is how every backend works. In your FastAPI app, `created_at` will be stored in UTC in Postgres and formatted only when it's displayed.

### A small extra: the 2038 problem
Older systems stored the timestamp as a signed 32-bit int. Its maximum is `2**31 - 1`. Run this:
```python
time.gmtime(2**31 - 1)
```
That's the date when those systems overflow. Python ints have no size limit, so Python doesn't have this problem.

---

## Part 2: `time` vs `datetime`

There are two standard modules with different styles:

| `time` | `datetime` |
|---|---|
| Low-level, close to C | Object-oriented |
| Works with floats and `struct_time` tuples | Works with `datetime`, `date`, and `timedelta` objects |
| `time.time()`, `time.localtime()`, `time.strftime()` | `datetime.now()`, `.strftime()`, arithmetic |

```python
import time
t = time.localtime()        # struct_time: a named tuple (year, month, ...)
print(t.tm_year, t.tm_mon)

from datetime import datetime, timedelta
now = datetime.now()
print(now.year, now.month)
print(now + timedelta(days=7))          # date arithmetic
print(now.timestamp())                  # back to epoch seconds
print(datetime.fromtimestamp(0))        # epoch → datetime (in your LOCAL time zone!)
```

### Naive vs aware datetimes (a common backend bug)
```python
from datetime import datetime, timezone
a = datetime.now()                 # "naive": no time zone attached
b = datetime.now(timezone.utc)     # "aware": knows it's in UTC
print(a.tzinfo, b.tzinfo)
a < b                              # TypeError! You can't compare naive and aware.
```
A naive datetime is ambiguous: 14:00 in which city? In a backend, **always use aware UTC**: `datetime.now(timezone.utc)`. The old `datetime.utcnow()` is **deprecated** as of Python 3.12. It returns a naive datetime that only *looks* like UTC.

---

## Part 3: `strftime`, turning a time into text

"**str**ing **f**ormat **time**". You give it format codes:

| Code | Means | Example |
|---|---|---|
| `%Y` | year, 4 digits | 2026 |
| `%y` | year, 2 digits | 26 |
| `%m` | month number | 12 |
| `%b` | month, short name | Dec |
| `%B` | month, full name | December |
| `%d` | day of the month, zero-padded | 03 |
| `%a` / `%A` | weekday, short / full | Thu / Thursday |
| `%H:%M:%S` | hours:minutes:seconds | 23:49:05 |
| `%j` | day of the year | 337 |

```python
now = datetime.now()
now.strftime("%A %d/%m/%Y")      # 'Thursday 03/12/2026'
time.strftime("%H:%M")           # the time module has it too
```
The reverse is `strptime` ("**p**arse"): `datetime.strptime("03/12/2026", "%d/%m/%Y")`.

Note: `%b` and `%a` depend on your **locale**. On a French machine `%b` can print `déc.`.

---

## Part 4: The format mini-language (the main skill in ex01)

Inside an f-string, anything after a `:` is a **format spec**:

```
f"{value:[fill][align][sign][width][,][.precision][type]}"
```

You can learn this mini-language once and use it everywhere: in f-strings, in `format()`, and in `str.format()`.

### Types
```python
x = 1234567.891
f"{x:f}"      # '1234567.891000'  fixed-point, 6 decimals by default
f"{x:.2f}"    # '1234567.89'      2 decimals (it rounds!)
f"{x:e}"      # '1.234568e+06'    scientific notation
f"{x:.1e}"    # '1.2e+06'
f"{x:g}"      # '1.23457e+06'     "general": picks f or e automatically
f"{0.256:%}"  # '25.600000%'
f"{0.256:.0%}"# '26%'
f"{255:x}"    # 'ff'   hex
f"{5:b}"      # '101'  binary
```

### Thousands separators
```python
f"{1234567:,}"      # '1,234,567'
f"{1234567:_}"      # '1_234_567'
f"{1234567.5:,.1f}" # combine them: separator, THEN precision
```

### Width, alignment, and fill (you'll need these in ex08 for the progress bar)
```python
f"{'hi':>10}"   # '        hi'   right-aligned, width 10
f"{'hi':<10}|"  # 'hi        |'
f"{'hi':^10}"   # '    hi    '   centered
f"{'hi':*^10}"  # '****hi****'   with a fill character
f"{42:05d}"     # '00042'        zero padding
f"{7:3d}"       # '  7'
```

### Nested specs (width set at runtime)
```python
w = 8
f"{'hi':>{w}}"  # the width comes from a variable
```

### Debugging tricks
```python
user = "prismo"
f"{user=}"      # "user='prismo'"  ← very useful for debugging
f"{user!r}"     # "'prismo'"       uses repr() instead of str()
```

---

## Part 5: Float traps

```python
0.1 + 0.2              # 0.30000000000000004
0.1 + 0.2 == 0.3       # False
round(2.5), round(3.5) # (2, 4)  ← "banker's rounding": rounds to the nearest EVEN number
f"{2.675:.2f}"         # '2.67', not 2.68. Why?
```
Floats are stored in binary, so 0.1 can't be represented exactly, in the same way 1/3 has no exact decimal form. For money, **never use float**. Use `decimal.Decimal` or store whole cents as an `int`. This matters when you design database columns.

---

## Quiz (answer in the chat)

1. Why is a Unix timestamp the same in Morocco and in Japan at the same instant, while `datetime.now()` prints different hours?
2. What does `f"{3.14159:8.2f}|"` print? Count the characters before the `|`.
3. What's the difference between `f"{1e9:.2e}"` and `f"{1e9:,.2f}"`?
4. You save `datetime.now()` in a database on a server in Paris, then read it on a server in New York. What goes wrong? How do you avoid it?
5. Why does `f"{2.675:.2f}"` give `2.67`? (Hint: `f"{2.675:.20f}"`.)

## Then ex01
Write `format_ft_time.py`. Look closely at the expected output: `1,666,355,857.3622` and `1.67e+09`. Each one is a single format spec from Part 4. Find the separator, the precision, and the type, and work out the date line from the table in Part 3.

Test with `python3 format_ft_time.py | command cat -e`.
