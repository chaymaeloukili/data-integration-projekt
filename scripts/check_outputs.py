# Check all files in data/processed/
# Run from the main folder: python scripts/check_outputs.py

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent.parent  # main folder of the project
PROCESSED = ROOT / 'data' / 'processed'

# What we expect for every file: rows, columns, first year, last year, one row per year?
EXPECTED = {
    'q1_ffa_kinojahr_key_figures_2021_2025_clean.csv': (5, 8, 2021, 2025, True),
    'q2_ffa_visitors_clean.csv': (23, 24, 2003, 2025, True),
    'q3_ffa_tickets.csv': (25, 2, 2001, 2025, True),
    'q6_destatis_population.csv': (25, 2, 2001, 2025, True),
    'q9_wikipedia_top_films_clean.csv': (25, 4, 2001, 2025, True),
    'price_ffa.csv': (25, 3, 2001, 2025, True),
    'timeline_context.csv': (118, 12, 2001, 2025, False),
    'combined_dataset.csv': (25, 14, 2001, 2025, True),
}



def check_file(name, rows, cols, first_year, last_year, one_row_per_year):
    """Check one file and return a list of problems (empty list = all good)."""
    problems = []
    path = PROCESSED / name

    # 1. the file exists
    if not path.exists():
        return ['file is missing']
    data = pd.read_csv(path, encoding='utf-8-sig')

    # 2. there is a column year
    if 'year' not in data.columns:
        return ['no column year']

    # 3. year is a whole number
    if not pd.api.types.is_integer_dtype(data['year']):
        problems.append(f'year is not a whole number (type: {data["year"].dtype})')

    # 4. rows and columns
    if data.shape != (rows, cols):
        problems.append(f'expected {rows} rows x {cols} columns, found {data.shape[0]} x {data.shape[1]}')

    # 5. all years in the period, no year too much
    expected_years = set(range(first_year, last_year + 1))
    found_years = set(data['year'])
    missing_years = sorted(expected_years - found_years)
    extra_years = sorted(found_years - expected_years)
    if missing_years:
        problems.append(f'missing years: {missing_years}')
    if extra_years:
        problems.append(f'years outside {first_year}-{last_year}: {extra_years}')

    # 6. duplicates on the key
    if one_row_per_year:
        double_years = sorted(data.loc[data['year'].duplicated(), 'year'])
        if double_years:
            problems.append(f'years that appear twice: {double_years}')
    else:
        double_rows = data.duplicated().sum()
        if double_rows:
            problems.append(f'{double_rows} duplicate rows')

    # 7. missing values: only counted, not an error
    print(f'  {name}: {data.shape[0]} rows, {data.shape[1]} columns, {data.isna().sum().sum()} empty cells')

    return problems



all_problems = {}
print('Checking data/processed/ ...')
for name, expected in EXPECTED.items():
    problems = check_file(name, *expected)
    if problems:
        all_problems[name] = problems

print()
if all_problems:
    print('Problems found:')
    for name, problems in all_problems.items():
        for problem in problems:
            print(f'  {name}: {problem}')
    sys.exit(1)  # tells the terminal (and later the pipeline) that something is wrong
else:
    print(f'All checks passed ({len(EXPECTED)} files)')