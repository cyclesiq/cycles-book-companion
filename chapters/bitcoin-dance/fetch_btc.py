"""Fetch daily BTC-USD closes and write data/btc_daily.csv (date,close).

Tries yfinance first (ticker BTC-USD, from 2010-07-17), then the CoinGecko
public API. No price data is stored in the repository.
"""
import csv
import os
import sys
from datetime import datetime, timezone

OUT = os.path.join(os.path.dirname(__file__), "data", "btc_daily.csv")


def via_yfinance():
    import yfinance as yf  # noqa: WPS433
    df = yf.download("BTC-USD", start="2010-07-17", auto_adjust=False, progress=False)
    rows = [(d.strftime("%Y-%m-%d"), float(c)) for d, c in zip(df.index, df["Close"].squeeze())]
    return rows


def via_coingecko():
    import json
    import urllib.request
    url = "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart?vs_currency=usd&days=max&interval=daily"
    with urllib.request.urlopen(url, timeout=60) as r:
        data = json.load(r)
    rows = []
    for ts, price in data["prices"]:
        d = datetime.fromtimestamp(ts / 1000, tz=timezone.utc).strftime("%Y-%m-%d")
        rows.append((d, float(price)))
    return rows


def main():
    rows = None
    for fn in (via_yfinance, via_coingecko):
        try:
            rows = fn()
            if rows:
                break
        except Exception as exc:  # noqa: BLE001
            print(f"{fn.__name__} failed: {exc}", file=sys.stderr)
    if not rows:
        sys.exit("no data source reachable")
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "close"])
        w.writerows(rows)
    print(f"wrote {len(rows)} rows to {OUT}")


if __name__ == "__main__":
    main()
