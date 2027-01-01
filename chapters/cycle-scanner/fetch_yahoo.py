"""Download the daily S&P 500 and Dow closes from Yahoo Finance, for the book's running example.

    python -m pip install yfinance
    python fetch_yahoo.py            # -> data/GSPC.csv, data/DJI.csv (only files that are missing)
    python fetch_yahoo.py --replace  # overwrite

The running example is the scan of 22 November 2022 on 1,200 daily closes (from 20 February 2018), from
Yahoo Finance (^GSPC and ^DJI, the closes as quoted; an index has no dividends and no splits). The data
belong to their index providers and Yahoo: do not redistribute the CSV files. The companion repository
carries this script, and each reader downloads the data for themselves.
"""
import os, sys
import yfinance as yf

SERIES = {"GSPC": "^GSPC", "DJI": "^DJI"}
BASE = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(BASE, "data")
os.makedirs(out, exist_ok=True)
for sid, sym in SERIES.items():
    path = os.path.join(out, sid + ".csv")
    if os.path.exists(path) and "--replace" not in sys.argv:
        print("kept", sid, "(use --replace)")
        continue
    df = yf.download(sym, start="2014-01-01", progress=False, auto_adjust=False)
    close = df["Close"].dropna()
    if hasattr(close, "columns"):
        close = close.iloc[:, 0]
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(f"observation_date,{sid}\n")
        for d, v in close.items():
            f.write(f"{d.date()},{float(v):.4f}\n")
    print("saved", sid, len(close), "rows", str(close.index[0].date()), "to", str(close.index[-1].date()))
