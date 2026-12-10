"""Bitcoin mining dashboard entry point — simulator / calculator only.

Two modes:
  * No arguments: evaluate the sample scenarios in
    data/sample_scenarios.json and write output/profitability.csv.
  * With arguments: evaluate one custom setup, e.g.
        python3 main.py --hash-rate-th 110 --power-w 3250 \\
            --electricity 0.08 --btc-price 67000 \\
            --difficulty 80000000000000
"""

import argparse
import json
from pathlib import Path

from calculator import daily_profit
from dashboard import print_table, save_chart, write_csv

BASE_DIR = Path(__file__).resolve().parent


def evaluate(name, setup, btc_price, difficulty):
    result = daily_profit(
        hash_rate_ths=setup["hash_rate_ths"],
        power_w=setup["power_w"],
        electricity_per_kwh=setup["electricity_per_kwh"],
        btc_price_usd=btc_price,
        difficulty=difficulty,
    )
    return {"name": name, **result}


def main():
    parser = argparse.ArgumentParser(description="Bitcoin mining profitability calculator")
    parser.add_argument("--hash-rate-th", type=float, help="hash rate in TH/s")
    parser.add_argument("--power-w", type=float, help="power draw in watts")
    parser.add_argument("--electricity", type=float, help="electricity price in $/kWh")
    parser.add_argument("--btc-price", type=float, default=67000, help="BTC price in USD")
    parser.add_argument("--difficulty", type=float, default=80_000_000_000_000,
                        help="network difficulty")
    args = parser.parse_args()

    if args.hash_rate_th is not None:
        if args.power_w is None or args.electricity is None:
            parser.error("--power-w and --electricity are required with --hash-rate-th")
        rows = [evaluate("Custom setup",
                         {"hash_rate_ths": args.hash_rate_th,
                          "power_w": args.power_w,
                          "electricity_per_kwh": args.electricity},
                         args.btc_price, args.difficulty)]
    else:
        with open(BASE_DIR / "data" / "sample_scenarios.json") as f:
            data = json.load(f)
        rows = [evaluate(s["name"], s, data["btc_price_usd"], data["difficulty"])
                for s in data["scenarios"]]

    print("\nBitcoin Mining Profitability — estimates only, not mining software")
    print_table(rows)
    csv_path = write_csv(rows, BASE_DIR / "output" / "profitability.csv")
    print(f"\nResults written to {csv_path}")
    chart_path = save_chart(rows, BASE_DIR / "output" / "profit.png")
    if chart_path:
        print(f"Chart saved to {chart_path}")


if __name__ == "__main__":
    main()
