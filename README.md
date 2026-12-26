# AI Data Analyst

A pure-Python CSV analyzer: give it a CSV file, it tells you what is inside — column types, averages, totals, missing values, top categories — with simple text charts and plain-language insights.

## Why I built it

After IBM's Python for Data Science, AI & Development course, I wanted to practice the basics without hiding behind pandas. Writing mean, median, standard deviation and correlation myself made the concepts clear.

## What it does

- Detects numeric vs category columns automatically
- Numeric stats: count, mean, median, min, max, standard deviation, total
- Category summary: most common values
- Missing value count per column
- Pearson correlation between two numeric columns
- ASCII bar chart in the terminal
- Plain-language insight lines, like "revenue: average 13254.55, range 4500 to 30000"

## Run it

```bash
python -m analyst.cli data/sales.csv
python -m unittest discover tests
```

Sample data (`data/sales.csv`) is a small made-up sales table with one missing value on purpose, to show missing-value detection.

## Example output

```text
sales.csv: 12 rows
- revenue: 1 missing values
- units: average 192.5, range 35 to 500, total 2310
- city: most common is 'Lucknow' (4 times)

Top values in month:
            Jan | ############### 2
```

## What I learned

- Data cleaning (missing values) matters before any analysis
- Mean vs median: median is safer when a few very large values exist
- Correlation shows relation, not cause

## Next steps

- Optional pandas version for large files
- Export report to Markdown/HTML
- Ask questions about the data in plain English
