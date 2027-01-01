"""Download the S&P 500 daily closes from Yahoo Finance (^GSPC, closes as quoted) into data/sp500_yahoo.csv.

    py fetch_sp500_yahoo.py            keeps the file if it is there
    py fetch_sp500_yahoo.py --replace  fetches again

The scan of 22 November 2022, the book's running example, reads 1,200 closes from 20 February 2018. The closes
come from Yahoo through the yfinance package, the same source for every chapter that uses this scan.
An index has no dividends and no splits, so "as quoted" is the index level. The data belongs to S&P Dow Jones Indices
and Yahoo: the file is not shipped with these scripts, every reader fetches it. Needs: yfinance.
The data/ folder must exist: make_test_series.py creates it.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PATH = HERE / "data" / "sp500_yahoo.csv"

if __name__ == "__main__":
    if PATH.exists() and "--replace" not in sys.argv:
        raise SystemExit("kept data/sp500_yahoo.csv (use --replace)")
    import yfinance as yf
    frame = yf.download("^GSPC", start="2014-01-01", progress=False, auto_adjust=False)
    close = frame["Close"].dropna()
    if hasattr(close, "columns"):
        close = close.iloc[:, 0]
    with open(PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write("date,close\n")
        for day, value in close.items():
            f.write(f"{day.date()},{float(value):.4f}\n")
    print(f"wrote data/sp500_yahoo.csv: {len(close)} days, {close.index[0].date()} to {close.index[-1].date()}")
