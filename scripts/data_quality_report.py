from pathlib import Path
import pandas as pd

# Define project paths
ROOT = Path(__file__).resolve().parent.parent
PROCESSED = ROOT / "data" / "processed"
REPORT = ROOT / "docs" / "data_quality_report.md"


def analyse_file(file_path):
    """Collect basic quality information about one CSV file."""

    df = pd.read_csv(file_path, encoding="utf-8-sig")

    # Basic information
    rows, columns = df.shape
    missing_total = df.isna().sum().sum()

    # Find year range
    if "year" in df.columns:
        years = pd.to_numeric(df["year"], errors="coerce").dropna()
        year_range = (
            f"{int(years.min())}–{int(years.max())}"
            if not years.empty else "Not available"
        )
    else:
        year_range = "No year column"

    # Create a table with column information
    column_details = []

    for column in df.columns:
        column_details.append(
            f"| {column} | {df[column].dtype} | "
            f"{df[column].isna().sum()} |"
        )

    return rows, columns, missing_total, year_range, column_details


def main():
    """Generate a Markdown quality report for all processed CSV files."""

    csv_files = sorted(PROCESSED.glob("*.csv"))

    if not csv_files:
        raise FileNotFoundError("No CSV files found in data/processed/")

    report = [
        "# Data Quality Report",
        "",
        "This report summarises the structure and missing values "
        "of all CSV files in `data/processed/`.",
        "",
        "Missing values are reported but not automatically changed.",
        "",
        "## Dataset Overview",
        "",
        "| Dataset | Rows | Columns | Missing values | Years |",
        "|---|---:|---:|---:|---|",
    ]

    details = []

    for file_path in csv_files:
        rows, columns, missing_total, years, column_details = analyse_file(
            file_path
        )

        report.append(
            f"| {file_path.name} | {rows} | {columns} | "
            f"{missing_total} | {years} |"
        )

        details.extend([
            "",
            f"## {file_path.name}",
            "",
            "| Column | Data type | Missing values |",
            "|---|---|---:|",
            *column_details,
        ])

    report.extend(details)

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    REPORT.write_text("\n".join(report) + "\n", encoding="utf-8")

    print(f"Report generated: {REPORT}")
    print(f"Files analysed: {len(csv_files)}")


if __name__ == "__main__":
    main()