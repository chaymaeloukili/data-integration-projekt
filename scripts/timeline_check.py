# Check data/processed/timeline_context.csv and price_ffa.csv. Run: python scripts/timeline_check.py
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CTX = ROOT / "data" / "processed" / "timeline_context.csv"
PRICE = ROOT / "data" / "processed" / "price_ffa.csv"

YEARS = set(range(2001, 2026))
CTX_COLUMNS = ["year", "metric", "entry_type", "date", "scope", "description", "source_type",
               "link_type", "link_note", "citation", "source_urls", "note"]


def check_timeline(ctx, price):
    assert list(ctx.columns) == CTX_COLUMNS, "unexpected columns in timeline_context.csv"
    assert set(ctx["year"]) == YEARS, "timeline_context.csv does not cover every year 2001-2025"
    assert set(ctx["metric"]) <= {"tickets_million", "price_eur"}, "unknown metric"
    assert set(ctx["entry_type"]) <= {"yearly_reason", "event"}, "unknown entry_type"
    assert set(ctx["source_type"]) <= {"ffa", "external", "mixed"}, "unknown source_type"
    assert set(ctx["link_type"]) <= {"stated_by_source", "observation", "hypothesis", "background", "none"}, "unknown link_type"
    key = ["year", "metric", "entry_type", "date", "scope", "description", "source_type", "link_type", "source_urls"]
    assert ctx[key].notna().all().all(), "missing value in a required column"
    assert not ctx.duplicated().any(), "duplicate row in timeline_context.csv"
    reasons = ctx[ctx["entry_type"] == "yearly_reason"]
    assert (reasons.groupby(["year", "metric"]).size() == 1).all() and len(reasons) == 50, \
        "not exactly one yearly_reason per year and metric"
    assert reasons["citation"].notna().all(), "a yearly_reason row has no FFA citation"

    assert list(price.columns) == ["year", "price_eur_ffa", "price_ffa_source"], "unexpected columns in price_ffa.csv"
    assert len(price) == 25 and set(price["year"]) == YEARS, "price_ffa.csv must have one row for every year 2001-2025"
    assert price["price_eur_ffa"].notna().all(), "missing FFA price"
    assert price["price_eur_ffa"].between(5, 12).all(), "FFA price outside 5-12 EUR"


def main():
    ctx = pd.read_csv(CTX, encoding="utf-8-sig")
    price = pd.read_csv(PRICE, encoding="utf-8-sig")
    print("timeline_context.csv:", ctx.shape, "| price_ffa.csv:", price.shape)
    check_timeline(ctx, price)
    print("All checks passed")


if __name__ == "__main__":
    main()