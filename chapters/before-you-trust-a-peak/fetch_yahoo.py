"""Download the daily closes of the S&P 500 from Yahoo Finance.

    python fetch_yahoo.py            # -> data/GSPC.csv, only if the file is missing
    python fetch_yahoo.py --replace  # overwrites the snapshot

The chapter's window is the book's running example: the 1,200 closes from 20 February 2018 to 22 November 2022.
FRED serves the S&P 500 only for about the last ten years, so the
closes come from Yahoo (^GSPC, the closes as quoted; an index has no dividends and no splits) through the
yfinance package. The index belongs to S&P Dow Jones Indices LLC: do not redistribute the CSV file. The
companion repository carries this script, and each reader downloads the data for themselves.
The book's figures T1 to T3 use the snapshot of 15 November 2026.
"""
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "data")
SERIES = {"GSPC": "^GSPC"}

if __name__ == "__main__":
    import yfinance as yf
    os.makedirs(OUT, exist_ok=True)
    for sid, sym in SERIES.items():
        path = os.path.join(OUT, sid + ".csv")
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
        print("saved", sid, f"({sym}, Yahoo) {len(close)} closes from {close.index[0].date()} to {close.index[-1].date()}")
