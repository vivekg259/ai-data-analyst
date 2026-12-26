"""CSV analysis in pure Python.

Built after my IBM Python for Data Science course: load a CSV, understand
each column (numbers vs categories, missing values), and print simple
insights with text charts. No pandas needed, so it runs anywhere.
"""
import csv
import math
from collections import Counter
from pathlib import Path


def load_csv(path):
    """Read a CSV file into a list of dicts (all values as strings)."""
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _to_number(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def column_values(rows, column):
    return [row.get(column) or "" for row in rows]


def is_numeric_column(rows, column):
    values = [v for v in column_values(rows, column) if v.strip() != ""]
    if not values:
        return False
    return all(_to_number(v) is not None for v in values)


def numeric_stats(rows, column):
    numbers = [_to_number(v) for v in column_values(rows, column)]
    numbers = [n for n in numbers if n is not None]
    if not numbers:
        return None
    mean = sum(numbers) / len(numbers)
    ordered = sorted(numbers)
    mid = len(ordered) // 2
    median = ordered[mid] if len(ordered) % 2 else (ordered[mid - 1] + ordered[mid]) / 2
    variance = sum((n - mean) ** 2 for n in numbers) / len(numbers)
    return {
        "count": len(numbers),
        "mean": round(mean, 2),
        "median": round(median, 2),
        "min": min(numbers),
        "max": max(numbers),
        "std": round(math.sqrt(variance), 2),
        "total": round(sum(numbers), 2),
    }


def top_values(rows, column, limit=5):
    values = [v for v in column_values(rows, column) if v.strip() != ""]
    return Counter(values).most_common(limit)


def missing_count(rows, column):
    return sum(1 for v in column_values(rows, column) if v.strip() == "")


def correlation(rows, col_a, col_b):
    """Pearson correlation between two numeric columns, -1 to 1."""
    pairs = []
    for row in rows:
        a, b = _to_number(row.get(col_a)), _to_number(row.get(col_b))
        if a is not None and b is not None:
            pairs.append((a, b))
    if len(pairs) < 2:
        return None
    mean_a = sum(p[0] for p in pairs) / len(pairs)
    mean_b = sum(p[1] for p in pairs) / len(pairs)
    num = sum((a - mean_a) * (b - mean_b) for a, b in pairs)
    den = math.sqrt(
        sum((a - mean_a) ** 2 for a, _ in pairs)
        * sum((b - mean_b) ** 2 for _, b in pairs)
    )
    return round(num / den, 3) if den else None


def ascii_bar_chart(items, width=30):
    """items: list of (label, value). Returns text chart lines."""
    if not items:
        return ""
    biggest = max(value for _, value in items) or 1
    lines = []
    for label, value in items:
        bar = "#" * max(1, round(width * value / biggest))
        lines.append(f"{label:>15} | {bar} {value}")
    return "\n".join(lines)


def analyze(path):
    """Full report for a CSV file as a dict."""
    rows = load_csv(path)
    columns = list(rows[0].keys()) if rows else []
    report = {"file": Path(path).name, "rows": len(rows), "columns": {}}
    for col in columns:
        info = {"missing": missing_count(rows, col)}
        if is_numeric_column(rows, col):
            info["type"] = "numeric"
            info["stats"] = numeric_stats(rows, col)
        else:
            info["type"] = "category"
            info["top"] = top_values(rows, col)
        report["columns"][col] = info
    return report


def insights(report):
    """Plain-language insights from an analyze() report."""
    lines = [f"{report['file']}: {report['rows']} rows"]
    for col, info in report["columns"].items():
        if info["missing"]:
            lines.append(f"- {col}: {info['missing']} missing values")
        if info["type"] == "numeric" and info["stats"]:
            s = info["stats"]
            lines.append(
                f"- {col}: average {s['mean']}, range {s['min']} to {s['max']}, "
                f"total {s['total']}"
            )
        elif info["type"] == "category" and info["top"]:
            label, count = info["top"][0]
            lines.append(f"- {col}: most common is '{label}' ({count} times)")
    return lines
