# Timeline: reasons and context for cinema attendance

This folder collects what can explain the ups and downs of German cinema tickets 2001-2025 and, as a side question, the
ticket price. All numbers (tickets, price) come only from the FFA (`Das Kinojahr`). The ticket numbers are in the original
table `q3_ffa_tickets.csv`; they are not repeated here. The timeline files add **reasons and context**, and are joined to
the original tables on `year`.

FFA figures: FFA permission of 2026-10-27 (Das Kinojahr 2000-2025, figures may be used, cite the source). Citation form:
Filmförderungsanstalt (FFA), Das Kinojahr <year>, p. x. Page numbers are the printed booklet numbers (the booklets 2014,
2015, 2017 and 2018 are spreads). Own calculations are marked "Own calculation".

## Files

| File | Rows | Content |
|---|---|---|
| `data/processed/timeline_context.csv` | 118 | Every clue for a change: the FFA reason per year and metric (50 rows) and external events (68 rows) |
| `data/processed/price_ffa.csv` | 25 | FFA average ticket price per year and its source |
| `join_example.py` | | Builds one wide table per year from Q3, Q6, `price_ffa.csv` and the context file |
| `verification_log.md` | | German verbatim FFA quotes with English translations for the rows checked so far |

## `timeline_context.csv`

One row per clue. A year can have several rows (1:n).

| Column | Meaning |
|---|---|
| `year` | Calendar year (2001-2025). Join key. |
| `metric` | `tickets_million` or `price_eur`: which change the clue relates to |
| `entry_type` | `yearly_reason`: the FFA explanation for this year and metric (exactly one per year and metric). `event`: an event from the events list or research. |
| `date` | Date, period or year |
| `scope` | Germany, International, Europe, Film industry |
| `description` | The reason or event. FFA wording is quoted in German in parentheses with an English translation. |
| `source_type` | `ffa` (only FFA documents), `external` (press, authorities, other sites), `mixed` (both) |
| `link_type` | How strong the connection to admissions or price is (see below) |
| `link_note` | Short remark on the link type, for example who states it |
| `citation` | FFA permission and citation (booklet and page); only for `yearly_reason` |
| `source_urls` | One or more URLs, separated by ` ; ` |
| `note` | How the row was checked, rounding, own calculations; only for `yearly_reason` |

`link_type`:
- `stated_by_source`: a source names this as the reason. Only this counts as a reason.
- `observation`: the numbers or a source show the fact or where the change is, but no cause is named.
- `hypothesis`: own idea, only the timing fits. A lead to check, not an explanation.
- `background`: no source links it to admissions (for example 9/11, Iraq war, floods). Not used as an explanation.
- `none`: no reason was searched for (price 2001 and 2002).

External rows are context, not FFA statements. Their dates and facts come from the linked sources and are not checked
against the FFA booklets. Some events appear both as the FFA wording in a `yearly_reason` row and as a dated `event` row.

## `price_ffa.csv`

`year`, `price_eur_ffa` (FFA average ticket price in EUR) and `price_ffa_source` (booklet and page). The year-over-year change is not stored; it can be derived.

## How to join

All files share `year` as key; use the same type (integer) everywhere.

| Join | Type | Note |
|---|---|---|
| Q3 (tickets) + Q6 (Destatis population) | 1:1 | Gives tickets per capita. Use Q6 as the only population source (Q1 has its own `population_ffa`, which differs in 2022 and 2023). |
| Q3 + `price_ffa.csv` | 1:1 | Price and tickets side by side |
| Q3 + `timeline_context.csv` filtered to `entry_type == "yearly_reason"` and one metric | 1:1 | The FFA reason of that year |
| Q3 + `timeline_context.csv` (all rows) | 1:n | A year has several clues. Count or filter first (for example `link_type == "stated_by_source"`), otherwise a year appears several times and sums are counted twice. |
| Q1 (2021-2025), Q2 (2003-2025) | 1:1 | Only for the years they cover; use a left join from Q3. Q2 `tickets_panel_million` is a panel value, not the FFA ticket count. |

Example (pandas):

```python
reason = ctx[(ctx.entry_type == "yearly_reason") & (ctx.metric == "tickets_million")]
wide = q3.merge(q6, on="year", how="left").merge(reason, on="year", how="left")
stated = ctx[ctx.link_type == "stated_by_source"]          # only real reasons
```

`join_example.py` builds one table with 25 rows (one year per row): tickets, population, price, the FFA reason, the number
of clues and the number of clues with `stated_by_source`, and tickets per capita. It stops if a join changes the number
of rows.

## Changes compared to the first version (`timeline.csv`)

The first version was one table with 16 columns. It repeated the ticket numbers from Q3, kept the events as long text in
single cells and had columns that were filled only in some rows. Now the numbers stay in the original tables, the price is
a separate small table, and all clues are rows of one context file. All 50 FFA reasons and all 68 events are kept.