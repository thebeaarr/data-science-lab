# Lesson 10: Packaging: PyPI, pip, uv, sdist, wheel, `dist/`

ex09 = **your first package**: `ft_package`, which has one function, `count_in_list`. It has to:

1. build into **two files** in `dist/`:
   - `ft_package-0.0.1.tar.gz` (the **sdist**)
   - `ft_package-0.0.1-py3-none-any.whl` (the **wheel**)
2. install with `pip install ./dist/<either file>`
3. show up in `pip list` and in `pip show -v ft_package` with the subject's metadata
4. work from **any** script:
   ```python
   from ft_package import count_in_list
   print(count_in_list(["toto", "tata", "toto"], "toto"))  # 2
   print(count_in_list(["toto", "tata", "toto"], "tutu"))  # 0
   ```

Files to turn in: `*.py, *.txt, *.toml, README.md, LICENSE`.

This lesson explains each part. The function itself is yours to write; it's the easiest part of the exercise.

---

## Part 1: Module, package, distribution: three different things

Python uses these words for different things, and the exercise depends on telling them apart:

| Word | What it is | Example |
|---|---|---|
| **module** | one `.py` file | `core.py` |
| **import package** | a **folder** of modules you can `import` (usually with an `__init__.py`) | `ft_package/` |
| **distribution package** | an **archive file** that pip can install, holding one or more import packages plus metadata | `ft_package-0.0.1-py3-none-any.whl` |

When people say "package" they can mean either the folder or the file. In this exercise you make **both**: the folder `ft_package/` is the code, and the files in `dist/` are what pip installs.

### `__init__.py`
When Python runs `import ft_package`, it finds the folder `ft_package/` and runs `ft_package/__init__.py`. **Whatever names exist in that file are what `from ft_package import X` can import.**

So if `count_in_list` is defined in `ft_package/count_in_list.py`, then `from ft_package import count_in_list` gives you... the **module** `count_in_list`, not the function. Calling it fails with `TypeError: 'module' object is not callable`. This mistake is very common in ex09. You fix it by **re-exporting** the function in `__init__.py`:

```python
# mypkg/__init__.py  (generic example, not your exact file)
from .core import hello      # the "." means "from this same package"

__all__ = ["hello"]          # optional: the package's public names
```

Now `from mypkg import hello` gives you the function.

> The `.` is a **relative import**. Inside a package, write `from .core import ...`, not `from core import ...`. The second one only works by accident when you run it from inside the folder, and breaks once the package is installed.

---

## Part 2: Where does `import` look? (`sys.path` and `site-packages`)

```bash
python -c "import sys; print('\n'.join(sys.path))"
```
`import` checks these folders in order. One of them is **`.../site-packages`**, and **installing a package means putting its files there.**

That's why the subject wants `pip show` to print `Location: /home/eagle/...`: that line is the site-packages folder where it ended up.

⚠️ **The testing trap:** if you run your test script **from inside `ex09/`**, `import ft_package` finds the **local folder** `ft_package/` (the script's own folder comes first in `sys.path`), not the installed one. Your test passes even when the install is broken. **Always test from a different folder**, e.g. `cd /tmp`.

---

## Part 3: PyPI, pip, uv

- **PyPI** (Python Package Index, https://pypi.org) is the public server that holds packages. `pip install requests` downloads `requests` from there. You **don't** upload anything to PyPI for this exercise. The subject's "Allowed: PyPI" just means you may use tools that come from PyPI (setuptools, build...).
- **pip** is the standard installer. It installs from PyPI, a local file, or a folder:
  ```bash
  pip install requests                    # from PyPI
  pip install ./dist/x-0.0.1.tar.gz       # from a local sdist
  pip install ./dist/x-0.0.1-py3-none-any.whl  # from a local wheel
  pip install .                           # build the current folder, then install it
  pip install -e .                        # "editable": links to your source, edits show up right away
  pip list            # what's installed
  pip show -v NAME    # metadata of one package
  pip uninstall NAME
  ```
- **uv** is a newer, much faster tool (written in Rust) that does pip's job and more: venvs, building, locking. You already use it for the task-api (`uv.lock`, `uvx flake8`). Equivalents:
  ```bash
  uv venv                 # python -m venv .venv
  uv pip install X        # pip install X
  uv build                # python -m build   -> fills dist/
  ```

⚠️ The subject checks with **`pip`**, and `pip show` prints `Installer: pip`. If you install with `uv pip install`, that line says `Installer: uv`. **Build with whatever you like, but install with `pip`** for the evaluation.

### Use a venv
Never `pip install` into the system Python (Arch blocks it anyway: `externally-managed-environment`). You already have `python_modules/.modules_venv`, so use its `pip`:
```bash
source ~/Desktop/in-progrss/task-api/python_modules/.modules_venv/bin/activate
which pip   # should point inside .modules_venv
```

---

## Part 4: sdist vs wheel (what goes in `dist/`)

Building turns your project folder into **distribution files** in `dist/`:

### sdist: `ft_package-0.0.1.tar.gz` (source distribution)
- A tarball of your **source**: the code, `pyproject.toml`, README, LICENSE, `PKG-INFO`.
- To install it, pip has to **build it first** (it runs your build backend, makes a wheel, and installs that wheel).
- Look inside: `tar tzf dist/*.tar.gz`

### wheel: `ft_package-0.0.1-py3-none-any.whl` (built distribution)
- Ready to install: really just a **zip** that pip unpacks into site-packages. No build step, so it's fast.
- Look inside: `unzip -l dist/*.whl`. You'll see your `ft_package/` folder and a `ft_package-0.0.1.dist-info/` folder (METADATA, RECORD, WHEEL, LICENSE).
- **The file name means something**: `{name}-{version}-{python tag}-{abi tag}-{platform tag}.whl`

  | tag | value | meaning |
  |---|---|---|
  | python | `py3` | works on any Python 3 |
  | abi | `none` | no compiled C extension, no ABI requirement |
  | platform | `any` | works on any OS or CPU |

  A pure-Python package always gets `py3-none-any`. numpy gets something like `cp312-cp312-manylinux_x86_64` because it has compiled C code.

So the subject's two install commands check that you built **both** formats.

---

## Part 5: `pyproject.toml`: describing your package

Modern packaging uses **one config file**, `pyproject.toml` (that's your `*.toml`). It has three parts:

### 5.1 `[build-system]`: which tool builds it
```toml
[build-system]
requires = ["setuptools>=61"]
build-backend = "setuptools.build_meta"
```
pip, `python -m build` and `uv build` are **frontends**: they don't know how to build your package themselves. They read this table, install the **backend** (here setuptools) in a temporary environment, and ask it to make the sdist and the wheel. Other backends: `hatchling`, `flit_core`, `uv_build`, `poetry-core`. Any of them works. setuptools is the classic one and what most ex09 write-ups use.

### 5.2 `[project]`: the metadata (what `pip show` prints)
Each `pip show` line comes from a field:

| `pip show` line | `pyproject.toml` field |
|---|---|
| `Name` | `name` |
| `Version` | `version` |
| `Summary` | `description` |
| `Home-page` | `[project.urls]` table, key `Homepage` |
| `Author` / `Author-email` | `authors` |
| `License` | `license` |
| `Requires` | `dependencies` (empty for you) |
| `Classifiers` | `classifiers` (optional) |

There's also `readme = "README.md"` and `requires-python = ">=3.10"` (the subject says 3.10).

**Details I checked on this machine** (setuptools + pip 26):

- `authors = [{ name = "x", email = "y" }]` (name and email in **one** entry) prints `Author:` **empty** and `Author-email: x <y>`. To get the subject's two separate lines, use **two entries**: one with only `name`, one with only `email`.
- `license = "MIT"` (the new SPDX string form) prints `License-Expression: MIT` instead of `License: MIT`. The old table form `license = {text = "MIT"}` prints `License: MIT` like the subject, but setuptools shows a deprecation warning when building. Either is fine. Just know why the output differs, so you can explain it at the defense.
- `Metadata-Version` will be **2.4** (or 2.2), not 2.1. The subject's PDF is from when tools wrote 2.1. That's not your mistake. It depends on the setuptools version.
- `pip list` shows the name **normalized**: `ft-package` with a dash. PyPI treats `_`, `-` and `.` as the same in names, and `pip show ft_package` still works.

### 5.3 `[tool.setuptools]`: which folders are code
setuptools has to know which folder(s) to put in the wheel. Either list them:
```toml
[tool.setuptools]
packages = ["mypkg"]
```
or let it auto-discover them. Auto-discovery can also pick up stray folders (`tests/`, `dist/`...) or refuse to build when it finds several top-level folders, so **listing it explicitly is safer.**

### What about `setup.py` / `setup.cfg` / `requirements.txt`?
- **`setup.py`** is the **old** way (before ~2021): a Python script calling `setuptools.setup(name=..., version=...)`. Lots of older ex09 guides use it. It still works, but `pyproject.toml` is the modern standard, so use that.
- **`requirements.txt`** is for listing what an **app** needs (`pip install -r requirements.txt`). It's *not* package metadata. The subject's `*.txt` probably expects one; yours can be empty or just list `setuptools` / `build`. A package's runtime deps go in `dependencies = [...]` in `pyproject.toml`.

---

## Part 6: Suggested layout

```
ex09/
├── pyproject.toml
├── README.md            # a few lines: what it is, how to build/install/use
├── LICENSE              # the standard MIT license text (choosealicense.com/licenses/mit)
├── requirements.txt     # optional, see 5.3
└── ft_package/
    ├── __init__.py      # re-exports count_in_list
    └── <your module>.py # defines count_in_list
```
(`dist/` appears when you build.)

Another common option is the **src layout** (`src/ft_package/...`). It avoids the "imports the local folder by accident" trap from Part 2. It's optional here.

---

## Part 7: Build → install → check (the steps)

```bash
cd ~/Desktop/in-progrss/task-api/python_modules/01/ex09
source ../../.modules_venv/bin/activate

# 1. build both formats into dist/
uv build                         # or: pip install build && python -m build

ls dist/                         # expect the .tar.gz AND the -py3-none-any.whl
unzip -l dist/*.whl              # is ft_package/__init__.py really in there?

# 2. install the wheel and check
pip install ./dist/ft_package-0.0.1-py3-none-any.whl
pip list | grep ft
pip show -v ft_package

# 3. test from somewhere ELSE (Part 2 trap)
cd /tmp && python -c "from ft_package import count_in_list; print(count_in_list(['toto','tata','toto'], 'toto'))"

# 4. do it again with the sdist
pip uninstall -y ft_package
pip install ./dist/ft_package-0.0.1.tar.gz
```

### When something goes wrong
| Symptom | Likely cause |
|---|---|
| `TypeError: 'module' object is not callable` | `__init__.py` doesn't re-export the function (Part 1) |
| works in `ex09/`, `ModuleNotFoundError` in `/tmp` | the wheel has no code: check `unzip -l`, fix `packages` (5.3) |
| changed code but nothing changed | the old version is still installed: rebuild, then `pip install --force-reinstall ./dist/...whl`. Also delete old `build/` and `*.egg-info/` |
| `Multiple top-level packages discovered` | auto-discovery saw extra folders: list `packages` explicitly |
| `externally-managed-environment` | you're on the system pip: activate the venv |
| `Installer: uv` in `pip show` | you installed with `uv pip`: reinstall with `pip` |

### What to commit
Add `build/`, `*.egg-info/` and `__pycache__/` to `.gitignore`: they're generated. Whether to commit `dist/` is up to you. The evaluator can run `uv build` themselves, but committing it means the subject's `pip install ./dist/...` commands work right after cloning.

---

## Part 8: The function

`count_in_list(lst, item)` returns how many times `item` appears in `lst`. Two lines. Things to decide:
- a docstring (you've done those since ex04), and run `uvx flake8` on it
- what happens with an empty list (it should return `0`, not crash)
- there's a built-in list method that does almost all of it

---

## Part 9: Link to FastAPI / task-api

This is the same system your task-api uses: the `pyproject.toml` at the repo root is a `[project]` table, `uv.lock` pins the exact versions, and `uv sync` installs them into `.venv`. Every library you'll import (`fastapi`, `pydantic`, `sqlalchemy`...) is a wheel from PyPI, unpacked into site-packages the same way `ft_package` will be. After ex09 you'll understand what `uv add fastapi` actually does.

---

## Checklist before you say "done"
- [ ] `dist/` has both `ft_package-0.0.1.tar.gz` and `ft_package-0.0.1-py3-none-any.whl`
- [ ] both install with plain `pip install ./dist/...`
- [ ] `pip list` shows it; `pip show -v ft_package` has the right Name/Version/Summary/Home-page/Author/Author-email/License
- [ ] the subject's script prints `2` and `0` **when run from outside `ex09/`**
- [ ] README.md and LICENSE exist; flake8 is clean
- [ ] you can explain sdist vs wheel, what `py3-none-any` means, and why `Metadata-Version` says 2.4 instead of 2.1
