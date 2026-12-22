# Python for Data Science

![Python](https://img.shields.io/badge/Python-3.10-3776AB?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557c)
![Code style: flake8](https://img.shields.io/badge/code%20style-flake8-informational)
![Status](https://img.shields.io/badge/status-completed-success)

My solutions to the **Python for Data Science** piscine from the 42 Network curriculum: five modules that go from the basics of Python to images, data tables, object-oriented programming and data-oriented design.

Each exercise is a small program that follows strict rules: no code at global scope, a `main()` entry point, error handling, a docstring on every function and class, and code that passes `flake8`.

---

## Modules

| # | Module | Focus | Exercises |
|---|---|---|---|
| 00 | [**Starting**](module-00/) | Python basics | 10 |
| 01 | [**Array**](module-01/) | NumPy arrays and image processing | 6 |
| 02 | [**DataTable**](module-02/) | Loading, cleaning and plotting datasets with Pandas | 4 |
| 03 | [**Object-Oriented Programming**](module-03/) | Classes, inheritance, operator overloading | 5 |
| 04 | [**Data Oriented Design**](module-04/) | `*args`/`**kwargs`, closures, decorators, dataclasses | 4 |

### Module 00: Starting
Python syntax, built-in types and writing standalone programs.

| Ex | Program | What it covers |
|---|---|---|
| 00 | `Hello.py` | Built-in data structures: list, tuple, set and dict, and which of them can be changed |
| 01 | `format_ft_time.py` | The `time` module and string formatting |
| 02 | `find_ft_type.py` | Type checking with `type()` and `isinstance()` |
| 03 | `NULL_not_found.py` | `None`, `NaN`, `0`, `""` and `False` |
| 04 | `whatis.py` | Even/odd checker: command-line arguments (`sys.argv`) and error handling |
| 05 | `building.py` | Counting character classes in a text |
| 06 | `ft_filter.py`, `filterstring.py` | Re-implementing `filter`; list comprehensions and lambdas |
| 07 | `sos.py` | Morse-code encoder using a dictionary |
| 08 | `Loading.py` | A `tqdm`-style progress bar built with a generator (`yield`) |
| 09 | `ft_package/` | Building and installing a Python package (`pyproject.toml`) |

### Module 01: Array
Working with lists, NumPy arrays and images.

| Ex | Program | What it covers |
|---|---|---|
| 00 | `give_bmi.py` | Computing BMI over lists, with input validation |
| 01 | `array2D.py` | Slicing 2D arrays |
| 02 | `load_image.py` | Loading an image as a NumPy array of pixels |
| 03 | `zoom.py` | Zooming in on an image by slicing the array |
| 04 | `rotate.py` | Transposing an image by hand (no `numpy.transpose`) |
| 05 | `pimp_image.py` | Colour filters: invert, red, green, blue, grey |

### Module 02: DataTable
Loading real-world CSV datasets and turning them into charts.

| Ex | Program | What it covers |
|---|---|---|
| 00 | `load_csv.py` | A safe CSV loader returning a Pandas `DataFrame` |
| 01 | `aff_life.py` | Life expectancy of a country over time |
| 02 | `aff_pop.py` | Comparing the population of two countries (parsing values like `"36.2M"`) |
| 03 | `projection_life.py` | Life expectancy vs. GDP per capita (scatter plot, log scale, correlation) |

### Module 03: Object-Oriented Programming
Classes, inheritance and operator overloading.

| Ex | Program | What it covers |
|---|---|---|
| 00 | `S1E9.py` | Abstract base classes (`abc`) |
| 01 | `S1E7.py` | Inheritance, `__str__`/`__repr__` and class methods |
| 02 | `DiamondTrap.py` | Multiple inheritance, the MRO, getters and setters |
| 03 | `ft_calculator.py` | Overloading the `+ - * /` operators for vector/scalar maths |
| 04 | `ft_calculator.py` | Static methods: dot product, vector addition and subtraction |

### Module 04: Data Oriented Design
Flexible function signatures, functions that keep state, and classes built around data.

| Ex | Program | What it covers |
|---|---|---|
| 00 | `statistics.py` | Mean, median, quartiles, variance and standard deviation from `*args`, chosen through `**kwargs`, with no imports |
| 01 | `in_out.py` | Closures and `nonlocal`: a function that remembers its last result |
| 02 | `callLimit.py` | A decorator that takes an argument and limits how many times a function can be called |
| 03 | `new_student.py` | `@dataclass` with generated fields (`field(init=False)`, `default_factory`, `__post_init__`) |

---

## Skills

- **Python:** data structures, generators, comprehensions, lambdas, error handling, packaging
- **Functions:** `*args`/`**kwargs`, scope (LEGB), closures, decorators
- **OOP:** abstract classes, inheritance, multiple inheritance and the MRO, operator overloading, static and class methods, dataclasses
- **NumPy:** array creation, slicing, shapes, pixel-level image manipulation
- **Pandas:** loading CSVs, indexing, cleaning and converting data, merging tables
- **Matplotlib:** line charts, scatter plots, log scales, labels and legends
- **Statistics:** descriptive statistics written from scratch, correlation
- **Code quality:** PEP 8 with `flake8`, type hints, docstrings, `main()` entry points

## Getting started

**Requirements:** Python 3.10+

```bash
git clone <repo-url>
cd data-science-lab/01-python-for-data-science

python3 -m venv .venv
source .venv/bin/activate
pip install numpy pandas matplotlib pillow flake8
```

Run an exercise from its own folder, because programs load their data files with relative paths:

```bash
cd module-02/ex03
python projection_life.py
```

Build and install the module-00 package:

```bash
cd module-00/ex09
pip install build
python -m build
pip install ./dist/ft_package-0.0.1.tar.gz
```

Check the code style:

```bash
flake8 .
```

## Repository structure

```text
01-python-for-data-science/
├── README.md
├── lessons/              # my own notes and defense prep, per module
│   ├── module00/
│   └── module01/
├── module-00/            # Starting
│   ├── en.subject.pdf
│   └── ex00/ … ex09/
├── module-01/            # Array
├── module-02/            # DataTable (includes the CSV datasets)
├── module-03/            # Object-Oriented Programming
└── module-04/            # Data Oriented Design
```

Each module holds its subject (`*.pdf`) and one folder per exercise. The [`lessons/`](lessons/) folder holds notes I wrote while studying: the concepts behind each exercise and questions to prepare for peer evaluations.

## Progress

- [x] Module 00: Starting
- [x] Module 01: Array
- [x] Module 02: DataTable
- [x] Module 03: Object-Oriented Programming
- [x] Module 04: Data Oriented Design

**Next:** Piscine Data Science (SQL, data warehousing, analysis and machine learning).
