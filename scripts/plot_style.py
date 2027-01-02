"""Shared chart style for all notebooks of the project.

Use it in every notebook that makes a final chart, so that all charts look the same:

    import sys
    sys.path.insert(0, "../../scripts")   # path from notebooks/<folder>/ to scripts/
    import plot_style as ps

    ps.apply_style()                      # once per notebook, before the chart
    fig, ax = plt.subplots(figsize=ps.FIGSIZE)
    ax.plot(df["year"], df["tickets_per_capita"], color=ps.COLORS["main"])
    ps.finish(fig, ax, title="...", xlabel="Year", ylabel="Visits per person",
              source="FFA (tickets), Destatis (population); own calculation",
              filename="example_chart.png")   # use your own name

What the style does: colour-blind-friendly colours (seaborn "colorblind" palette, as in the course), readable font
sizes, light grid on the y-axis, no box on top and right, the y-axis starts at 0 when all
values are positive, the source line below the chart, and the PNG is saved with 300 dpi.
"""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

# Colours: the "colorblind" palette of seaborn, as used in the course (Data Science Packages,
# "Colour with a purpose"). Hex values are copied, so seaborn is not needed to use this file.
# Rule of the course: grey for context, colour for the point.
# "highlight" marks the one thing the chart is about (for example a break or a top film year).
COLORS = {
    "main": "#0173B2",       # blue: the normal data series
    "highlight": "#D55E00",  # vermillion: the thing to look at
    "neutral": "#949494",    # grey: comparison, other years, periods that are not in focus
    "muted": "#6B7280",      # dark grey: small text such as the source line
    "dark": "#333333",       # text, reference and trend lines
    "light": "#E5E7EB",      # light grey areas (for example the COVID-19 years)
}

# Colour cycle for charts with several groups: sns.color_palette("colorblind"), first 7 colours.
# Use at most about 7 categories; with more, highlight one and grey out the rest.
CYCLE = ["#0173B2", "#DE8F05", "#029E73", "#D55E00", "#CC78BC", "#CA9161", "#FBAFE4"]

FIGSIZE = (9, 4.5)  # width and height in inches, fits one slide
DPI = 300           # resolution of the saved PNG files


def apply_style():
    """Set the style for all charts that are drawn after this call."""
    plt.rcParams.update({
        # fonts
        "font.size": 11,
        "axes.titlesize": 13,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.labelsize": 11,
        "xtick.labelsize": 10,
        "ytick.labelsize": 10,
        "legend.fontsize": 10,
        # colours
        "axes.prop_cycle": plt.cycler(color=CYCLE),
        "text.color": COLORS["dark"],
        "axes.labelcolor": COLORS["dark"],
        "xtick.color": COLORS["dark"],
        "ytick.color": COLORS["dark"],
        "axes.edgecolor": COLORS["dark"],
        # frame and grid
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.grid.axis": "y",
        "grid.color": COLORS["light"],
        "grid.linewidth": 0.8,
        "axes.axisbelow": True,
        # lines and legend
        "lines.linewidth": 2,
        "lines.markersize": 5,
        "legend.frameon": False,
        # figure
        "figure.figsize": FIGSIZE,
        "figure.dpi": 100,
        "savefig.dpi": DPI,
        "savefig.bbox": "tight",
        "savefig.facecolor": "white",
    })


def add_source(fig, source):
    """Write the source line in small grey letters at the bottom left of the figure."""
    fig.text(0.01, 0.01, f"Source: {source}", fontsize=8, color=COLORS["muted"], ha="left", va="bottom")


def finish(fig, ax, title, source, xlabel=None, ylabel=None, filename=None, y_from_zero=True,
           x_integer=True):
    """Last step of every chart: title, axis labels, y-axis from 0, source line, saving.

    - title: one sentence that states the result of the chart, not only its topic
    - source: where the numbers come from, without the word "Source:" (it is added)
    - filename: if given, the chart is saved there as PNG with 300 dpi (for the slides)

    The y-axis starts at 0 if all values are positive. If the chart shows values below 0
    (for example a deviation in %), it is left as it is. Bar charts must always start at 0.
    For a line chart where 0 hides the change, set y_from_zero=False and say in the title or
    a note that the axis is cut.

    x_integer: only whole numbers on the x-axis, so a short time series shows 2021, 2022, ...
    and not 2021.5. It is skipped for text and date axes. For a scatter plot with decimal
    values on the x-axis, set x_integer=False.
    """
    ax.set_title(title)
    if xlabel is not None:
        ax.set_xlabel(xlabel)
    if ylabel is not None:
        ax.set_ylabel(ylabel)

    if x_integer and not ax.xaxis.have_units():  # have_units: text or date axis
        ax.xaxis.set_major_locator(MaxNLocator(integer=True, steps=[1, 2, 5, 10]))

    bottom, top = ax.get_ylim()
    if y_from_zero and bottom > 0:
        ax.set_ylim(0, top)

    add_source(fig, source)
    fig.tight_layout(rect=(0, 0.04, 1, 1))  # leave room for the source line

    if filename is not None:
        path = Path(filename)
        fig.savefig(path, dpi=DPI)
        print(f"Saved: {path} ({DPI} dpi)")