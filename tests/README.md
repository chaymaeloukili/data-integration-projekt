# Tests

Automatic tests with [pytest](https://docs.pytest.org/). Run them from the main folder:

`python -m pytest -v`

| File | What it tests |
|---|---|
| `test_combined_rules.py` | The rules of the combined dataset in `scripts/combined_dataset.py`: the real data passes all rules, and 6 broken copies are stopped (year twice, missing year, missing population, tickets per person above 3, negative number of top films, titles in a year without top films) |

Expected result: `7 passed`.