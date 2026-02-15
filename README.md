# Package Sorter

A robotic arm dispatch function that sorts packages into the correct handling stack based on their physical dimensions and mass.

## Rules

A package is classified by two properties:

- **Bulky** — volume (W × H × L) >= 1,000,000 cm³ **or** any single dimension >= 150 cm
- **Heavy** — mass >= 20 kg

| Bulky | Heavy | Stack        |
|-------|-------|--------------|
| No    | No    | **STANDARD** |
| Yes   | No    | **SPECIAL**  |
| No    | Yes   | **SPECIAL**  |
| Yes   | Yes   | **REJECTED** |

## Usage

```python
from sort import sort

sort(50, 50, 50, 10)     # → "STANDARD"
sort(150, 10, 10, 5)     # → "SPECIAL"  (bulky by dimension)
sort(100, 100, 100, 20)  # → "REJECTED" (bulky by volume + heavy)
```

Input validation is built in — the function raises `TypeError` for non-numeric inputs and `ValueError` for negative values.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install pytest pytest-cov
```

## Running Tests

```bash
pytest test_sort.py -v
```

## Test Coverage

```bash
pytest test_sort.py --cov=sort --cov-report=term-missing
```

41 tests | 100% line coverage across 6 test classes:
- `TestStandard` — standard (non-bulky, non-heavy) packages
- `TestSpecialBulky` — bulky-only packages
- `TestSpecialHeavy` — heavy-only packages
- `TestRejected` — both bulky and heavy
- `TestBoundaryPrecision` — exact threshold boundary validation (>= vs >)
- `TestInputValidation` — TypeError and ValueError error paths
- `TestEdgeCases` — floats, zeros, mixed types, degenerate dimensions
