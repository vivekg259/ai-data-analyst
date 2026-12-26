"""Usage: python -m analyst.cli data/sales.csv"""
import sys

from .core import analyze, insights, ascii_bar_chart, load_csv, top_values


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "data/sales.csv"
    report = analyze(path)
    for line in insights(report):
        print(line)
    rows = load_csv(path)
    for col, info in report["columns"].items():
        if info["type"] == "category":
            print(f"\nTop values in {col}:")
            print(ascii_bar_chart(top_values(rows, col)))
            break


if __name__ == "__main__":
    main()
