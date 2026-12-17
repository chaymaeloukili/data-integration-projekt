# How we work in this repository

This guide keeps the repository easy to understand for people outside the team. Please read it before you add or change files.

## 1. Every new file is documented

When you add, rename or move a file, update **all** places that list it:

| You add … | Update … |
|---|---|
| a raw data file | `data/raw/<source>/README.md` and `data/raw/README.md` |
| a cleaned file in `data/processed/` | `data/processed/README.md` (rows × columns, years, created by) and the data dictionary in `docs/` |
| a script in `scripts/` | `scripts/README.md` (what it does, input, output, number of rules) |
| a notebook | the README of its folder and `notebooks/README.md` |
| a document in `docs/` | `docs/README.md` |
| a new source | `docs/sources/README.md` (licence, limitations) |

## 2. Every folder has a README

Template (see `notebooks/q3_ffa_tickets/README.md`):

1. Title + one sentence: what is this folder or source?
2. **Source:** publisher, link, licence, how to cite
3. **Data:** raw file and cleaned file (path, columns, rows, years)
4. **Used for:** which sub-question
5. **Steps:** file, what was done, status, link to the pull request
6. **Validation:** number of rules and which ones
7. **How to run:** for example `python scripts/q3_clean.py` from the main folder
8. **Known issues:** breaks, rounding, COVID-19, …

## 3. Names

- Files and columns: English, lower case, with underscore (`q3_ffa_tickets.csv`, `tickets_total_million`).
- The year column is always called `year`.
- Names say what is inside: `timeline_checks.ipynb`, not `check.ipynb`.
- Notebooks per source: `01_explore.ipynb`, `02_clean.ipynb`.

## 4. Links

- Use relative links, for example `[Q3](../q3_ffa_tickets/README.md)`.
- After your change, open the README on GitHub and click every link once.

## 5. Data

- Never change files in `data/raw/`.
- Never fill missing values with 0. Explain them.
- Cleaned files are created by a script or notebook, not by hand (exception: the timeline, which is checked by `scripts/timeline_check.py`).

## 6. Charts

The title states the finding, axes have units, the y-axis starts at 0, the source is below the chart, and the image is saved from code.

## 7. Workflow

1. `git switch main` and `git pull`
2. Issue → branch `feature/<issue-number>-<topic>` → commits → push
3. Pull request with `Closes #<issue-number>` and one reviewer
4. Merge only after **Approve**
5. Add every use of AI to `AI_USAGE.md`

## 8. Before you open a pull request

- [ ] The notebook runs from top to bottom (Restart & Run All).
- [ ] All new or changed files are listed in the READMEs (see section 1).
- [ ] All links work.
- [ ] `AI_USAGE.md` is updated.