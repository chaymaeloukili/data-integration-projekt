# Join the cleaned files on year -> data/processed/combined_dataset.csv. Run: python scripts/combined_dataset.py
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / "data" / "processed"
OUT = PROCESSED / "combined_dataset.csv"

YEARS = set(range(2001, 2026))
COLUMNS = ["year", "tickets_total_million", "population", "tickets_per_capita",
           "price_eur_ffa", "price_ffa_source",
           "ffa_reason", "ffa_reason_type", "ffa_citation", "ffa_note",
           "n_clues", "n_stated_by_source",
           "top_films_released", "top_films_titles"]


def load():
    q3 = pd.read_csv(PROCESSED / "q3_ffa_tickets.csv")
    q6 = pd.read_csv(PROCESSED / "q6_destatis_population.csv")
    price = pd.read_csv(PROCESSED / "price_ffa.csv", encoding="utf-8-sig")
    ctx = pd.read_csv(PROCESSED / "timeline_context.csv", encoding="utf-8-sig")
    q9 = pd.read_csv(PROCESSED / "q9_wikipedia_top_films_clean.csv")
    return q3, q6, price, ctx, q9


def timeline_per_year(ctx):
    # the timeline has several rows per year (1:n), so it is turned into one row per year first
    tickets = ctx[ctx["metric"] == "tickets_million"]

    # the FFA reason: exactly one yearly_reason row per year (checked by scripts/timeline_check.py)
    reason = (tickets[tickets["entry_type"] == "yearly_reason"]
              [["year", "description", "link_type", "citation", "note"]]
              .rename(columns={"description": "ffa_reason", "link_type": "ffa_reason_type",
                               "citation": "ffa_citation", "note": "ffa_note"}))

    # all other clues are counted per year; background rows are not used as explanations
    clues = tickets[tickets["link_type"] != "background"]
    counts = (clues.groupby("year")
              .agg(n_clues=("description", "size"),
                   n_stated_by_source=("link_type", lambda s: (s == "stated_by_source").sum()))
              .reset_index())
    return reason, counts


def join_checked(left, right, name, match_rate):
    # one_to_one: stops if a year appears twice on either side
    # indicator=True: adds the column _merge (both / left_only / right_only)
    merged = left.merge(right, on="year", how="outer", validate="one_to_one", indicator=True)
    counts = merged["_merge"].value_counts()
    match_rate.append({"join": name,
                       "both": int(counts.get("both", 0)),
                       "only_left": int(counts.get("left_only", 0)),
                       "only_right": int(counts.get("right_only", 0))})
    return merged.drop(columns="_merge")


def combine(q3, q6, price, ctx, q9):
    reason, counts = timeline_per_year(ctx)
    match_rate = []
    df = join_checked(q3, q6, "Q3 tickets + Q6 population", match_rate)
    df = join_checked(df, price, "+ FFA price", match_rate)
    df = join_checked(df, reason, "+ FFA reason (timeline)", match_rate)
    df = join_checked(df, counts, "+ number of clues (timeline)", match_rate)
    # Q9: only the number of top films and their titles per year
    # (the all-time admissions are not added, because they are not numbers per year)
    q9 = q9[["year", "top_films_released", "top_films_titles"]]
    df = join_checked(df, q9, "+ Q9 top films (Wikipedia)", match_rate)

    # tickets are in millions, population in persons -> multiply by 1,000,000
    df["tickets_per_capita"] = (df["tickets_total_million"] * 1_000_000 / df["population"]).round(3)
    df = df[COLUMNS].sort_values("year").reset_index(drop=True)
    return df, pd.DataFrame(match_rate)


def check_combined(df):
    assert list(df.columns) == COLUMNS, "unexpected columns"
    assert len(df) == 25, "expected 25 years"
    assert df["year"].is_unique, "a year appears twice"
    assert set(df["year"]) == YEARS, "a year is missing"
    numbers = ["tickets_total_million", "population", "tickets_per_capita", "price_eur_ffa",
               "n_clues", "n_stated_by_source", "top_films_released"]
    assert df[numbers].notna().all().all(), "missing value in a number column"
    assert df["ffa_reason"].notna().all(), "a year has no FFA reason"
    assert df["tickets_per_capita"].between(0.3, 3).all(), "tickets per person outside 0.3-3"
    # Q9 rules: 0 means no top film that year (a real value), empty titles mean the same
    assert (df["top_films_released"] >= 0).all(), "negative number of top films"
    assert df["top_films_released"].sum() == 12, "expected 12 top films in total"
    no_film = df["top_films_released"] == 0
    assert df.loc[no_film, "top_films_titles"].isna().all(), "titles in a year without top films"
    assert df.loc[~no_film, "top_films_titles"].notna().all(), "a top-film year has no titles"


def main():
    q3, q6, price, ctx, q9 = load()
    df, match_rate = combine(q3, q6, price, ctx, q9)
    print("Match rate per join (years):")
    print(match_rate.to_string(index=False))
    check_combined(df)
    print("All checks passed")
    df.to_csv(OUT, index=False, encoding="utf-8")
    print("Saved to:", OUT, "|", df.shape[0], "rows x", df.shape[1], "columns")


if __name__ == "__main__":
    main()