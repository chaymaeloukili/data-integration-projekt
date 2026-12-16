# Clean Destatis table 12411-0001 -> data/processed/q6_destatis_population.csv. Run: python scripts/q6_clean.py
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw" / "destatis" / "12411-0001_de.csv"
OUT = ROOT / "data" / "processed" / "q6_destatis_population.csv"


def check_q6(clean):
    assert list(clean.columns) == ["year", "population"], "unexpected columns"
    assert len(clean) == 25, "expected 25 years"
    assert clean["year"].is_unique, "a year appears twice"
    assert set(clean["year"]) == set(range(2001, 2026)), "a year is missing"
    assert clean["population"].notna().all(), "missing population values"
    assert pd.api.types.is_integer_dtype(clean["population"]), "population must be whole persons"
    assert clean["population"].between(75_000_000, 90_000_000).all(), "population outside 75-90 million"
    change = clean.sort_values("year")["population"].pct_change().abs().dropna()
    assert (change < 0.03).all(), "population changes by 3 % or more from one year to the next"
    assert clean.loc[clean["year"] == 2025, "population"].item() == 83467117, "2025 value differs from the raw file"


def main():
    log = []

    with open(RAW, encoding="utf-8-sig") as f:
        lines = f.read().splitlines()
    first_data = next(i for i, l in enumerate(lines) if l[:2].isdigit())
    last_data = max(i for i, l in enumerate(lines) if l[:2].isdigit())
    log.append(("read raw file", len(lines)))

    df = pd.read_csv(RAW, sep=";", encoding="utf-8-sig", header=None,
                     skiprows=first_data, nrows=last_data - first_data + 1,
                     names=["date_raw", "population_raw", "value_status"])
    log.append(("keep data rows (drop header and footer)", len(df)))

    df["year"] = pd.to_datetime(df["date_raw"], format="%d.%m.%Y").dt.year
    log.append(("date 31.12.yyyy -> year", len(df)))

    clean = df[df["year"].between(2001, 2025)]
    log.append(("keep years 2001-2025", len(clean)))

    clean = (clean.rename(columns={"population_raw": "population"})
             [["year", "population"]]
             .reset_index(drop=True))
    log.append(("keep columns year, population", len(clean)))

    print("Cleaning log (step: rows)")
    for step, rows in log:
        print(f"  {step}: {rows}")

    check_q6(clean)
    print("All checks passed")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    clean.to_csv(OUT, index=False)
    print("Saved to:", OUT)


if __name__ == "__main__":
    main()