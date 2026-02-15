# Package Sorter

A function that dispatches packages to the correct stack based on volume and mass.

## Rules

| Condition | Stack |
|---|---|
| Not bulky and not heavy | **STANDARD** |
| Bulky or heavy (not both) | **SPECIAL** |
| Both bulky and heavy | **REJECTED** |

- **Bulky**: volume >= 1,000,000 cm³ or any dimension >= 150 cm
- **Heavy**: mass >= 20 kg

## Usage

```python
from sort import sort

sort(100, 100, 100, 20)  # "REJECTED"
sort(50, 50, 50, 10)     # "STANDARD"
sort(150, 10, 10, 5)     # "SPECIAL"
```

## Running Tests

```bash
pip install pytest
pytest test_sort.py -v
```
