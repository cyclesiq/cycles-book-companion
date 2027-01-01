"""Download the S&P 500 daily closes from FRED (series SP500) into data/sp500_fred.csv.

The index data belongs to S&P Dow Jones Indices, so it is not shipped with these scripts; this script fetches it.
FRED keeps about the last ten years of this series. Standard library only. Run: py fetch_sp500.py
The data/ folder must exist: make_test_series.py creates it.
"""
import csv
import io
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500"

if __name__ == "__main__":
    with urllib.request.urlopen(URL, timeout=60) as response:
        text = response.read().decode()
    rows = [r for r in csv.reader(io.StringIO(text))][1:]
    rows = [(d, v) for d, v in rows if v not in ("", ".")]
    path = HERE / "data" / "sp500_fred.csv"
    with open(path, "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["date", "close"])
        out.writerows(rows)
    print(f"wrote data/sp500_fred.csv: {len(rows)} days, {rows[0][0]} to {rows[-1][0]}")
