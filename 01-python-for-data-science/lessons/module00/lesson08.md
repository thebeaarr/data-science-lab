# Lesson 08: Dictionaries, lookup tables, and building strings

ex07 = `sos.py`: take one string and print it in Morse code.

```
$> python sos.py "sos" | cat -e
... --- ...$
$> python sos.py 'h$llo'
AssertionError: the arguments are bad
```
The subject says you must **store the Morse code in a dictionary**. This lesson is mostly about dicts, which are the most important data structure for FastAPI: every JSON body, every response, and every config is a dict.

---

## Part 0: Read the subject carefully

- **"supports space and alphanumeric characters"**: letters, digits and spaces. Anything else (`$`, `!`, `é`?) → AssertionError.
- **"Complete Morse characters are separated by a single space"**: `... --- ...`, with one space between letters.
- **"A space character is represented by a slash"**: `"sos sos"` → `... --- ... / ... --- ...`
- **`| cat -e`** shows `$` right after the last `...`. There's **no trailing space** at the end of the line. Keep this in mind, because the subject's own example dict has a trap (Part 4).
- `"sos"` is lowercase, but Morse has no case. Your table can use `"S"` and convert the input, or hold both cases. Pick one.
- **"number of arguments is different from 1"**: same pattern as ex06, `len(sys.argv) == 2`.

---

## Part 1: Dict basics

A dict maps **keys** to **values**:
```python
ages = {"alice": 30, "bob": 25}

ages["alice"]          # 30
ages["carol"]          # KeyError: 'carol'      ← exception!
ages.get("carol")      # None                    ← no exception
ages.get("carol", 0)   # 0                       ← default value
"bob" in ages          # True   ← checks KEYS, not values
30 in ages             # False

ages["carol"] = 41     # add
ages["bob"] = 26       # update
del ages["alice"]      # remove
len(ages)              # 2
```
Looping:
```python
for key in ages:                 # keys
for value in ages.values():      # values
for key, value in ages.items():  # both (most useful)
```
Since Python 3.7, dicts **keep insertion order**.

### Why a dict and not a list?
To find `"S"` in a list of pairs, you'd have to scan through it. A dict jumps straight to the key: it's a **hash table**, so lookup takes the same time with 36 keys or 36 million. That's O(1) vs O(n).

### What can be a key?
Only **hashable** (immutable) things: `str`, `int`, `tuple`, `bool`... **not** `list` or `dict`:
```python
{[1, 2]: "x"}   # TypeError: unhashable type: 'list'
{(1, 2): "x"}   # fine
```

---

## Part 2: The three ways to handle a missing key

The input is `'h$llo'`, and `$` isn't in your table. What happens?

| Style | Code | When `$` is missing |
|---|---|---|
| Look before you leap | `if c in MORSE: ...` | you check first |
| Ask forgiveness | `try: MORSE[c] except KeyError:` | the exception tells you |
| Default | `MORSE.get(c)` | returns `None`, and you check for that |

All three work. Python usually prefers the second one (**EAFP**, "Easier to Ask Forgiveness than Permission"). But here, **validating everything first, then encoding** is cleaner, because then you never print half a result before the error.

Think about it: with `'he$llo'`, should the program print `.... .` and then crash? No. Validate the **whole** string before you print anything.

### "Alphanumeric": a trap you already know
```python
"é".isalnum()   # True   ← Unicode again (lesson06)
"²".isalnum()   # True
```
So `str.isalnum()` says `é` is fine, but there's no Morse code for it. Which is the more reliable test: `c.isalnum()`, or `c in your_dict`?

---

## Part 3: Global constant vs global variable

The general rules say **"Global variables are not allowed"**, but the subject itself shows:
```python
NESTED_MORSE = {" ": "/ ",
                "A": ".- ",
                ...
```
at the top level. That's not a contradiction:
- A **constant** is defined once and never modified. By convention its name is `UPPER_CASE`.
- A **global variable** is state that functions read and **change** (`global counter; counter += 1`). That's what's banned.

So a `MORSE` dict at module level is fine, **as long as no function ever modifies it**. Be ready to explain this difference during the defense.

(Alternative: build the dict inside a function and return it. That avoids the question, but it rebuilds the dict on every call.)

---

## Part 4: Building the output string

### The trap in the subject's dict
The example values end with a space: `"A": ".- "`. If you just glue them together:
```python
"".join(MORSE[c] for c in "SOS")   # '... --- ... '   ← trailing space!
```
`cat -e` would show `... --- ... $`, which is **not** what the subject shows (`... --- ...$`). You have two options:
1. Keep the trailing spaces in the dict, and remove the last one afterwards (`.strip()`, `.rstrip()`).
2. Store the values **without** spaces (`"A": ".-"`, `" ": "/"`) and put the spaces in with `" ".join(...)`.

Try both and see what `"sos sos"` gives with each one:
```
... --- ... / ... --- ...
```
Option 2 is usually cleaner: data in the dict, formatting in the code. Option 1 copies the subject's dict exactly. Your choice.

### `str.join`: the right way to glue strings
```python
" ".join(["a", "b", "c"])        # 'a b c'
"-".join("abc")                   # 'a-b-c'   (a string is an iterable)
" ".join(x.upper() for x in "ab") # 'A B'     (generator works)
```
Don't build strings with `+=` in a loop: every `+=` creates a whole new string. `join` creates it once.

Notice it's `separator.join(items)`, not `items.join(separator)` like in JavaScript. People get this backwards all the time.

---

## Part 5: The Morse table

You'll need all 26 letters + 10 digits + space. Here's the international table, so you don't have to search for it:

```
A .-     B -...   C -.-.   D -..    E .      F ..-.   G --.    H ....
I ..     J .---   K -.-    L .-..   M --     N -.     O ---    P .--.
Q --.-   R .-.    S ...    T -      U ..-    V ...-   W .--    X -..-
Y -.--   Z --..

0 -----  1 .----  2 ..---  3 ...--  4 ....-
5 .....  6 -....  7 --...  8 ---..  9 ----.

space → /
```
Typing it in as a dict is your job. Look at the digits: is there a pattern? (You could build them with a comprehension, but writing them out is completely fine and easier to read.)

### Dict comprehension (from lesson07): useful for one thing
```python
{k.lower(): v for k, v in MORSE.items()}   # same table, lowercase keys
```
That's one way to support lowercase input. The other is to call `.upper()` on the input. Which is simpler?

---

## Part 6: Structure

Same skeleton as ex06:
1. `len(sys.argv) == 2`, or AssertionError.
2. Uppercase the input (or not, depending on your Part 5 choice).
3. **Validate** every character against the dict → AssertionError if one fails.
4. Encode with `join` and a generator/comprehension.
5. Print.

Keep the encoding in its own function, `def encode(text: str) -> str:`, separate from `main()`. It's the same I/O vs logic split as lesson06.

Edge cases to decide:
```bash
python3 sos.py ""          # empty string: valid? prints an empty line?
python3 sos.py "  "        # → "/ /"
python3 sos.py "a  b"      # two spaces → ".- / / -..."
python3 sos.py "Hello123"  # mixed case and digits
```

---

## Quiz (answer in the chat)

1. What's the difference between `d["x"]` and `d.get("x")` when `"x"` is missing?
2. Why can't a `list` be a dict key, while a `tuple` can?
3. `MORSE` sits at module level. Why isn't that a "global variable" by the subject's rules?
4. Why is `" ".join(parts)` better than `result += part + " "` in a loop?
5. Why validate the whole string **before** printing anything?
6. Does `"é".isalnum()` return True or False? So what's the more reliable check?

## Then ex07
1. Finish ex06 first (typo, F841).
2. Write `ex07/sos.py`, then test:
```bash
python3 sos.py "sos" | cat -e            # ... --- ...$
python3 sos.py "sos sos" | cat -e        # ... --- ... / ... --- ...$
python3 sos.py "Hello 42" | cat -e
python3 sos.py 'h$llo'                   # AssertionError: the arguments are bad
python3 sos.py "café"                    # AssertionError
python3 sos.py                           # AssertionError
python3 sos.py a b                       # AssertionError
python3 sos.py ""                        # ? (decide and justify)
python3 -c "import sos"                  # no output
```
3. Run `flake8 .` and say "check ex07".
