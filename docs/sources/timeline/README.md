# Timeline: cinema tickets and price in Germany

This folder holds `timeline.csv`: one row per year and metric. The numbers come from our cleaned FFA files and from the FFA booklets "Das Kinojahr". The reasons for ups and downs are collected here, always with a source, a page number and a checked licence.

## Rows

- `tickets_million`: 25 rows, 2001–2025 (tickets sold, from Q3).
- `price_eur`: 25 rows, 2001–2025. Our Q2 revenue data starts in 2003, so 2001 and 2002 have only the FFA price and no approximation (`price_eur_approx` is empty). The change for 2001 uses the FFA price 2000 (5.41 €, Das Kinojahr 2003, p. 1).

## Columns

| Column | Meaning |
|---|---|
| `year` | Year |
| `metric` | `tickets_million` or `price_eur` (see below) |
| `value` | Tickets: value from our cleaned files. Price rows: the official FFA price (same as `price_eur_ffa`) |
| `change_vs_previous_year` | Value minus the value of the previous year (for price rows: FFA price minus FFA price of the previous year) |
| `possible_reason` | What could explain the change, as the source says it. Empty if no source gives a reason |
| `evidence_type` | How strong the support is, see below. Empty if `possible_reason` is empty |
| `source_url` | Link to the source of the reason (FFA PDF) |
| `license_or_permission` | Why we may use the source, and how to cite it |
| `note` | Page numbers, own calculations, uncertainties, and what has been checked and when |
| `price_eur_ffa` | Official average ticket price published by the FFA (price rows only) |
| `price_eur_approx` | Our approximation, only as a check column, see below (price rows only) |
| `price_ffa_source` | Where the FFA price comes from (booklet and page) and whether the value was checked |

## `evidence_type`

- `stated_by_source`: the source itself names the reason (for example the FFA writes that 3D raised the ticket price). This includes cautious FFA wording such as "probably" or "one reason is". The cautious wording stays visible in `possible_reason`.
- `observation`: the numbers show where the change happened, but no source explains why (for example: German films lost 19.0 million visits in 2010). An observation is not a proven reason. Please do not present it as one.
- `hypothesis`: our own guess. Only allowed if a source supports it. Otherwise the cell stays empty. Currently no row uses it.

If we searched for a reason and found none, the row stays an `observation` and the `note` says so (example: price 2020).

## Rules

1. We do not have to find the true reason. We collect what could explain a rise or a fall.
2. Every reason needs a link, a page number and a checked licence.
3. FFA numbers: permission of 27.10.2026 (see `docs/sources/ffa_permission.md`). Cite as "Filmförderungsanstalt (FFA), Das Kinojahr 2022, p. 3".
4. Press texts (for example Filmportal, Horizont) are not covered by the FFA permission. Use them only to find the FFA original, and cite the FFA PDF.
5. This is a working draft. The reasons and quotations are being checked against the FFA booklets during the week of 14.12.2026. The `note` of a row says what has been checked and when. A statement in `possible_reason` counts as final only when it is marked as checked there.
6. Page numbers are the printed numbers of the booklet (the number on the page), not the number of the PDF page. Some booklets (2014, 2015, 2017, 2018) show two booklet pages side by side, so PDF page 2 can carry booklet pages 2 and 3. All other booklets have one page per PDF page.
7. The booklet for 2005 is titled "FFA info 1/06" on its cover. The FFA website lists it as "Das Kinojahr 2005". We cite it as "Das Kinojahr 2005".
8. Long verbatim quotations do not go into `note`. Quotations that have been verified are kept in `verification_log.md` (German original with an English translation), if the team decides to keep that file in the repo.

## Comparing shares (German films, US films, 3D)

When we use market shares or ticket numbers to describe a change, compare each one **separately** with the total change. **Never add them up.**

- German films, US films and films from other countries split the tickets by country of origin. They do not overlap.
- 3D is not a country. It describes how a film is shown, so the 3D tickets of a film are also part of its country's tickets. A US film in 3D counts for the US share and for the 3D share. In 2018 about 97 % of the tickets of 3D starts came from US films, and German films contributed very little.
- Our own calculations ("German films explain about 52 % of the drop") are marked "Own calculation" in `note`. The film numbers come from the distributors' reports, the totals from the official ticket counts. The two bases differ slightly, so the shares are only rough.

## Price: FFA value and approximation

- `price_eur_ffa` is the official average ticket price from the FFA booklets (nominal, gross). It is filled for all 25 price rows and was checked on 2026-12-12. Use this value for statements about the price. The reasons in `possible_reason` also refer to it.
- In the price rows `price_eur_ffa` repeats `value` on purpose: `value` is the column to plot, `price_eur_ffa` stays next to `price_eur_approx` and `price_ffa_source` so that the FFA price, our approximation and the source can be compared in one place.
- `price_eur_approx` = cinema revenue (Q2, `cinema_million_eur`) divided by tickets (Q3). It exists for 2003–2025 only, is nominal (not adjusted for inflation) and only an approximation. It can differ by a few cents from the FFA value (2010: 7.27 vs. our 7.16; 2018: 8.54 vs. 8.47) because Q2 and the FFA count revenue slightly differently.
- **2007:** the FFA revised its 2007 figures. The booklet 2007 says 6.12 € (revenue 767.9 million €). The booklets 2008, 2009 and 2010 say 6.04 € (revenue 757.9 million €). We use the newer value, 6.04 € (checked in Das Kinojahr 2009, p. 1 and Das Kinojahr 2010, p. 3). Consequence: 2007 is +1.3 % against 2006 (5.96 €), and 2008 (6.14 €) is +1.7 % against 2007.
- `value` of the price rows is the FFA price, because it is the official figure and the reasons refer to it. `change_vs_previous_year` is calculated from the FFA prices. Our approximation only shows that the two values are close.

## Open decisions for the team (meeting 15.12.2026)

1. Do we keep `evidence_type`?
2. Threshold for "unremarkable" years: for example changes below ±5 % need no reason.
3. Do years in which a rise or fall only continues (it did not start that year) also need a reason of their own?
4. Does `verification_log.md` go into the repo?

Already decided by us: the FFA price is `value` of the price rows.
