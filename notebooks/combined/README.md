# Combined – all sources joined on `year`

This folder brings the cleaned sources together. Every cleaned file has one row per year, so all files are joined on `year`.

## What goes here

| Step | What happens | Who | Status |
|---|---|---|---|
| 3 · Combine | Join the cleaned files on `year` with `merge(..., validate="one_to_one", indicator=True)`, check the match rate and save the combined dataset to `data/processed/` | Hafssa | in progress |
| 3 · Profile | Describe the combined dataset: what one row is, rows × columns, years, data types, missing values per column and why, `describe()` | Aqsa | in progress |
| 4 · Sub-questions | One notebook per sub-question: table with `groupby()` or `pivot_table()`, one sentence with a number, one chart | everyone | UF 1 and UF 3 in review |

## Input

All cleaned files in [`data/processed/`](../../data/processed/README.md). Data dictionary: [`docs/data_dictionary.md`](../../docs/data_dictionary.md).

## Rules for the join

- Key: `year` (2001–2025). Check with `validate` that every year appears only once.
- Use `indicator=True` and report how many rows matched and why some did not (for example Q1 only has 2021–2025).
- Never fill missing years with 0.
