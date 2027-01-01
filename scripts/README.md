# Scripts

Python scripts that clean and check the data. They read from `data/raw/` and write to `data/processed/`.
Run every script from the main folder of the repository, for example `python scripts/q3_clean.py`.

| Script | What it does | Input | Output | Rules |
|---|---|---|---|---|
| `q1_clean.py` | Cleans the FFA key figures (Das Kinojahr) | `data/raw/ffa/ffa_kinojahr_key_figures_2021_2025.csv` | `q1_ffa_kinojahr_key_figures_2021_2025_clean.csv` | 8 |
| `q2_clean.py` | Cleans and joins the FFA visitor data (spending, age, gender, reach) | 3 files in `data/raw/ffa/` | `q2_ffa_visitors_clean.csv` | 6 |
| `q3_clean.py` | Cleans the FFA tickets, with a cleaning log | `data/raw/ffa/ffa_tickets_total_arthouse_2001_2025.csv` | `q3_ffa_tickets.csv` | 6 (7 after PR #41) |
| `q6_clean.py` | Cleans the Destatis population, keeps 2001–2025 | `data/raw/destatis/12411-0001_de.csv` | `q6_destatis_population.csv` | 9 |
| `timeline_check.py` | Checks the timeline files (does not change them) | `timeline_context.csv`, `price_ffa.csv` | – | 14 |
| `combined_dataset.py` | Joins Q3, Q6, the FFA price, the timeline and Q9 on `year` (`validate="one_to_one"`, `indicator=True`) and prints the match rate of each join | `q3_ffa_tickets.csv`, `q6_destatis_population.csv`, `price_ffa.csv`, `timeline_context.csv`, `q9_wikipedia_top_films_clean.csv` | `combined_dataset.csv` | 11 |
| `build_dataset.py` | Pipeline: runs all cleaning scripts, the timeline check, the join and the output check one after another, stops if one fails | all files above | all files in `data/processed/` | – |
| `check_outputs.py` | Checks all 8 files in `data/processed/`: file exists, column `year`, `year` is a whole number, rows × columns, all years, duplicates; counts missing values | `data/processed/` | – | 7 checks per file |
| `data_quality_report.py` | Generates a Markdown data quality report with row and column counts, data types, missing values per column and year ranges for all processed CSV files | `data/processed/*.csv` | `docs/data_quality_report.md` | – (descriptive report) |
| `plot_style.py` | Shared chart style: colours (colour-blind friendly), font sizes, source line, y-axis from 0, PNG with 300 dpi. Used by the notebooks, not run on its own | – | – | – |

Every rule is an `assert`: if a rule fails, the script stops with a message.

**Run everything:** `python scripts/build_dataset.py` rebuilds `data/processed/` from `data/raw/` in 7 steps: the cleaning scripts (Q1, Q2, Q3, Q6), the timeline check, the join (`combined_dataset.py`) and the output check (`check_outputs.py`). It ends with "Pipeline finished: all 7 steps passed".

---
## Chart style (`plot_style.py`)

All final charts use the same style. Add this to a notebook (the path `../../scripts` works from `notebooks/<folder>/`):

```python
import sys
import pandas as pd
import matplotlib.pyplot as plt
sys.path.insert(0, "../../scripts")
import plot_style as ps

df = pd.read_csv("../../data/processed/combined_dataset.csv")

ps.apply_style()                                   # once per notebook
fig, ax = plt.subplots(figsize=ps.FIGSIZE)
ax.plot(df["year"], df["tickets_per_capita"], color=ps.COLORS["main"], marker="o")
ax.axvline(2014, color=ps.COLORS["highlight"], linestyle="--")   # the thing to look at
ps.finish(
    fig, ax,
    title="Cinema visits per person fell from 2.2 (2001) to 1.1 (2025)",
    xlabel="Year",
    ylabel="Visits per person",
    source="FFA (tickets), Destatis (population); own calculation",
    filename="example_chart.png",                    # saved with 300 dpi
)
```

Years on the x-axis are shown as whole numbers (`x_integer=True`). For a scatter plot with decimal values on the x-axis, use `x_integer=False`.

| Colour | Name in the code | Use for |
|---|---|---|
| blue `#0173B2` | `ps.COLORS["main"]` | the normal data series |
| orange `#D55E00` | `ps.COLORS["highlight"]` | the one thing the chart is about (a break, a top film year) |
| grey `#949494` | `ps.COLORS["neutral"]` | comparison, other years |
| dark grey `#333333` | `ps.COLORS["dark"]` | text, trend and reference lines |
| light grey `#E5E7EB` | `ps.COLORS["light"]` | areas, for example the COVID-19 years |

The colours are the "colorblind" palette of seaborn from the course slides (the hex values are copied, so seaborn is not needed). For several groups use `ps.CYCLE` (at most about 7 colours; with more, highlight one and grey out the rest). For heatmaps use a sequential palette such as `sns.color_palette("rocket_r", as_cmap=True)`, for values above and below a midpoint a diverging palette (`cmap="vlag", center=0`). Never use rainbow palettes such as "jet".

**Which chart for which question** (from the course slides):

| I want to … | Chart |
|---|---|
| compare amounts | bar chart, sorted, starting at 0 |
| show change over time | line chart, time on the x-axis |
| show a relationship | scatter plot, maybe with a fit |
| show a distribution | histogram, density, ECDF |
| compare distributions | box or violin plot, small multiples |
| show a matrix | heatmap with a fitting palette |

**Before a chart goes on a slide:**
- One message: the title states the finding (not only the topic).
- Bars start at 0, one y-axis, say what is cut.
- Axis labels with units, direct labels instead of a legend where possible, source named.
- Colour on purpose: grey for context, colour for the point; add a second cue (label, line style); the chart still works in greyscale.
- No pie or 3D charts, no two y-axes, no rainbow colours.