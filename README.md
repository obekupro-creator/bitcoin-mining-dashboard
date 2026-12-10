# Bitcoin Mining Dashboard

A Python Bitcoin mining **profitability calculator and dashboard simulator**. Give it a miner's hash rate, power draw, electricity cost, the current BTC price and network difficulty, and it estimates daily and monthly revenue, electricity cost, and profit — and compares a few example miner setups.

> ⚠️ **Disclaimer:** This is a **simulator / calculator, not mining software**. It does not mine Bitcoin, connect to a mining pool, or control any hardware. Estimates use the inputs you supply; real earnings depend on difficulty changes, BTC price, pool fees, uptime, and hardware efficiency.

## What it does

- Calculates expected BTC mined per day from hash rate and network difficulty
- Converts that to USD revenue at a BTC price you supply
- Subtracts electricity cost from power draw and your electricity rate
- Shows daily and monthly profit for one setup, or for all sample scenarios
- Writes the results to `output/profitability.csv` and, if `matplotlib` is installed, saves a bar chart to `output/profit.png`

## The maths, explained

```text
network hash rate  ≈ difficulty × 2^32 / 600 seconds
your share         = your hash rate / network hash rate
BTC per day        = your share × 144 blocks/day × 3.125 BTC/block
revenue per day    = BTC per day × BTC price
electricity/day    = power (kW) × 24 h × electricity price ($/kWh)
profit per day     = revenue − electricity cost
```

(3.125 BTC is the block reward after the 2024 halving; 144 blocks is the average per day. Both are in `calculator.py` and easy to update.)

## Tech stack

- Python 3.10+ (standard library only for the calculator and CSV output)
- Optional: `matplotlib` for the chart — the calculator works without it

## Setup

```bash
git clone https://github.com/obekupro-creator/bitcoin-mining-dashboard.git
cd bitcoin-mining-dashboard
python3 -m venv .venv && source .venv/bin/activate  # optional
pip install -r requirements.txt  # installs matplotlib (optional chart); skip for CSV-only
```

## Usage

Run with the sample scenarios:

```bash
python3 main.py
```

Run a single custom calculation:

```bash
python3 main.py --hash-rate-th 110 --power-w 3250 --electricity 0.08 --btc-price 67000 --difficulty 80000000000000
```

Sample output:

```text
Bitcoin Mining Profitability — estimates only, not mining software
Scenario        BTC/day    Revenue/day  Cost/day   Profit/day  Profit/month
Antminer S19     0.000075     $5.00      $6.24      $-1.24       $-37.15
Antminer S19 Pro 0.000086     $5.79      $6.24      $-0.45       $-13.46
Small home rig   0.000024     $1.58      $3.46      $-1.88       $-56.30
Results written to output/profitability.csv
```

At the sample inputs (BTC $67,000, difficulty 80 trillion, electricity $0.08/kWh) these setups lose money — which is exactly what a profitability calculator is for: it shows when *not* to mine, as well as when it pays. Change the BTC price, difficulty, or electricity cost and the result changes.

## Project structure

```text
bitcoin-mining-dashboard/
├── main.py                  # CLI — single calculation or scenario table
├── calculator.py            # Profitability maths, formulas explained
├── dashboard.py             # Summary table, CSV export, optional chart
├── data/
│   └── sample_scenarios.json  # Three example miner setups
├── requirements.txt         # matplotlib (optional)
├── .gitignore
└── LICENSE
```

## Limitations

- Difficulty and BTC price change constantly; a snapshot estimate goes stale fast.
- Pool fees, hardware downtime, cooling, and hardware cost are not in the default calculation — add them as inputs if you need them.
- This tool never mines anything and never asks for wallet or pool credentials.

## License

MIT — see [LICENSE](LICENSE).
