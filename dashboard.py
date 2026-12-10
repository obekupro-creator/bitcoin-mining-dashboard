"""Dashboard output: a summary table, a CSV export, and an optional chart.

The chart needs matplotlib; if it is not installed the table and CSV
still work and a note is printed instead of failing.
"""

import csv
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent


def print_table(rows):
    """Print a plain-text summary table of scenario results."""
    header = f"{'Scenario':<18} {'BTC/day':>10} {'Revenue/day':>12} {'Cost/day':>10} {'Profit/day':>11} {'Profit/month':>13}"
    print(header)
    print("-" * len(header))
    for row in rows:
        print(f"{row['name']:<18} {row['btc_per_day']:>10.6f} "
              f"${row['revenue_per_day_usd']:>11.2f} "
              f"${row['electricity_cost_per_day_usd']:>9.2f} "
              f"${row['profit_per_day_usd']:>10.2f} "
              f"${row['profit_per_month_usd']:>12.2f}")


def write_csv(rows, path):
    """Write scenario results to CSV; returns the path written."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = ["name", "btc_per_day", "revenue_per_day_usd",
              "electricity_cost_per_day_usd", "profit_per_day_usd",
              "profit_per_month_usd"]
    with open(path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    return path


def save_chart(rows, path):
    """Save a bar chart of daily profit per scenario, if matplotlib exists."""
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("matplotlib not installed — skipping chart (CSV still written).")
        return None
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    names = [r["name"] for r in rows]
    profits = [r["profit_per_day_usd"] for r in rows]
    plt.figure(figsize=(8, 4))
    plt.bar(names, profits)
    plt.ylabel("Profit per day (USD)")
    plt.title("Bitcoin Mining — Estimated Daily Profit by Scenario")
    plt.tight_layout()
    plt.savefig(path)
    return path
