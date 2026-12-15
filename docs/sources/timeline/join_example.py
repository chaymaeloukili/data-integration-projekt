"""Build one wide table per year from the original sources and the timeline context.

Usage: python join_example.py q3_ffa_tickets.csv q6_destatis_population.csv price_ffa.csv timeline_context.csv out.csv

All files are joined on `year`. Numbers come only from Q3, Q6 and price_ffa.csv; the context file only adds
reasons and events. The context file has several rows per year (1:n), so it is aggregated before the join.
"""
import sys
import pandas as pd

q3_path, q6_path, price_path, ctx_path, out_path = sys.argv[1:6]

q3 = pd.read_csv(q3_path)
q6 = pd.read_csv(q6_path)
price = pd.read_csv(price_path, encoding="utf-8-sig")
ctx = pd.read_csv(ctx_path, encoding="utf-8-sig")

tickets = ctx[(ctx.metric == "tickets_million") & (ctx.link_type != "background")]

# the FFA statement per year (entry_type == "yearly_reason": exactly one row per year and metric)
ffa_reason = (ctx[(ctx.metric == "tickets_million") & (ctx.entry_type == "yearly_reason")]
              [["year", "description", "link_type", "citation", "note"]]
              .rename(columns={"description": "ffa_reason", "link_type": "ffa_reason_type",
                               "citation": "ffa_citation", "note": "ffa_note"}))

# 1:n context rows are counted first, so the wide table keeps one row per year
counts = (tickets.groupby("year")
          .agg(n_clues=("description", "size"),
               n_stated_by_source=("link_type", lambda s: (s == "stated_by_source").sum()))
          .reset_index())

wide = (q3.merge(q6, on="year", how="left")
          .merge(price, on="year", how="left")
          .merge(ffa_reason, on="year", how="left")
          .merge(counts, on="year", how="left"))
wide[["n_clues", "n_stated_by_source"]] = wide[["n_clues", "n_stated_by_source"]].fillna(0).astype(int)
assert len(wide) == len(q3), "join changed the number of rows"
wide["tickets_per_capita"] = wide.tickets_total_million * 1e6 / wide.population
wide.to_csv(out_path, index=False, encoding="utf-8-sig")
print(wide.shape)
