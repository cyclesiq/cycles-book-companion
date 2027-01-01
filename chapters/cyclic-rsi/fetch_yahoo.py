"""Download daily closes from Yahoo Finance for the markets FRED does not carry.

    python fetch_yahoo.py            # -> data/RUT2000.csv, data/RSP.csv, data/GSPC.csv, data/DJI.csv (only files that are missing)
    python fetch_yahoo.py --replace  # overwrite

Written in the same shape as the FRED files (observation_date,<ID>), so market_data.load_closes reads them.
The S&P 500 and the Dow come from FRED (fetch_fred.py), and so does the Nasdaq Composite (series NASDAQCOM, which
fetch_fred.py does not download; see the README). The Russell 2000 (^RUT) and the
Invesco S&P 500 Equal Weight ETF (RSP, the equal-weight S&P 500) are not on FRED, so they come from Yahoo through
the yfinance package, and so do the S&P 500 (^GSPC) and the Dow (^DJI) back to 2014, because FRED shows only about
the last ten years. The data belong to their index providers and Yahoo: do not redistribute the CSV files; the
companion repository carries this script, and each reader downloads the data for themselves.
Snapshot for the chapter: 9 Nov 2026.
"""
import os, sys
import yfinance as yf

SERIES = {"RUT2000": "^RUT", "RSP": "RSP", "GSPC": "^GSPC", "DJI": "^DJI"}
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
