"""Bitcoin mining profitability maths.

All formulas are explained here so the numbers can be checked by hand.
This is a calculator, not mining software: it estimates earnings from
inputs you supply; it mines nothing.
"""

BLOCK_REWARD_BTC = 3.125   # BTC per block after the 2024 halving
BLOCKS_PER_DAY = 144       # on average, one block every ~10 minutes
SECONDS_PER_BLOCK = 600


def network_hash_rate_ths(difficulty):
    """Estimated network hash rate in TH/s from difficulty.

    network_hash_rate = difficulty * 2**32 / 600 seconds
    """
    hashes_per_second = difficulty * (2 ** 32) / SECONDS_PER_BLOCK
    return hashes_per_second / 1e12


def btc_per_day(hash_rate_ths, difficulty):
    """Expected BTC mined per day for a given hash rate and difficulty."""
    network_ths = network_hash_rate_ths(difficulty)
    if network_ths == 0:
        return 0.0
    share = hash_rate_ths / network_ths
    return share * BLOCKS_PER_DAY * BLOCK_REWARD_BTC


def daily_profit(hash_rate_ths, power_w, electricity_per_kwh,
                 btc_price_usd, difficulty):
    """Return a dict with daily revenue, cost and profit in USD.

    electricity cost = power (kW) * 24 hours * price per kWh.
    """
    btc = btc_per_day(hash_rate_ths, difficulty)
    revenue = btc * btc_price_usd
    cost = (power_w / 1000.0) * 24 * electricity_per_kwh
    return {
        "btc_per_day": round(btc, 6),
        "revenue_per_day_usd": round(revenue, 2),
        "electricity_cost_per_day_usd": round(cost, 2),
        "profit_per_day_usd": round(revenue - cost, 2),
        "profit_per_month_usd": round((revenue - cost) * 30, 2),
    }
