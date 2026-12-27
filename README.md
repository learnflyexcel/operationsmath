# operationsmath

Basic math operations in Python, with no third-party dependencies.

## Functions

Both functions are in `src/operations.py` and accept integers or decimals.

| Function | Returns | Example |
| --- | --- | --- |
| `add(a, b)` | `a + b` | `add(2, 3)` returns `5` |
| `subtract(a, b)` | `a - b` | `subtract(5, 3)` returns `2` |

## Requirements

Python 3.15 or later.

## Installation

Get the code:

```
git clone https://github.com/learnflyexcel/operationsmath.git
cd operationsmath
```

Create a virtual environment:

```
python -m venv .venv
```

Activate it on Windows (PowerShell):

```
.venv\Scripts\Activate.ps1
```

Or on macOS and Linux:

```
source .venv/bin/activate
```

Then install the project:

```
python -m pip install .
```

If you use [uv](https://docs.astral.sh/uv/), run `uv venv` to create the environment and `uv pip install .` to install.

To have changes to the source take effect without reinstalling, add `-e` before the dot: `python -m pip install -e .`

## Usage

The project is called `operationsmath`, but the module you import is `operations`:

```python
>>> from operations import add, subtract
>>> add(2, 3)
5
>>> subtract(5, 3)
2
```

Decimal results follow normal floating-point rules, so `add(0.1, 0.2)` returns `0.30000000000000004`, not exactly `0.3`.

## Running the tests

The tests use Python's built-in `unittest` and work without installing the project. Run these commands from the project root.

Run all tests:

```
python -m unittest discover -v tests
```

Run one test file:

```
python tests/test_add.py
python tests/test_subtract.py
```

Run a single test:

```
python tests/test_subtract.py TestSubtract.test_integers
```

## Project structure

```
src/
  operations.py       add and subtract
tests/
  test_add.py         tests for add
  test_subtract.py    tests for subtract
```
