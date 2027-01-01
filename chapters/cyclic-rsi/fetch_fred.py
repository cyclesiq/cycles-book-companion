"""Download the daily S&P 500 and Dow Jones Industrial Average closes from FRED.

The two series belong to S&P Dow Jones Indices LLC; FRED shows them under their copyright
and only for about the last ten years. Do not redistribute the CSV files: the companion
repository carries this script, and each reader downloads the data for themselves.

    python fetch_fred.py            # -> data/ (only files that are missing)
    python fetch_fred.py --fresh    # -> data_fresh/, leaves the snapshot in data/ alone
    python fetch_fred.py --replace  # -> data/, overwrites the snapshot

The cyclic RSI chapter uses the snapshot downloaded on 4 Oct 2026 (the same as the technical analysis chapter). Fresh data adds
new days and FRED may revise old ones, so the figures can change slightly.
"""
import os, sys, time, urllib.request

SERIES = ["SP500", "DJIA"]
URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={}"

BASE = os.path.dirname(os.path.abspath(__file__))
out = os.path.join(BASE, "data_fresh" if "--fresh" in sys.argv else "data")
os.makedirs(out, exist_ok=True)
for sid in SERIES:
    path = os.path.join(out, sid + ".csv")
    if os.path.exists(path) and out.endswith("data") and "--replace" not in sys.argv:
        print("kept", sid, "(use --replace or --fresh)")
        continue
    req = urllib.request.Request(URL.format(sid), headers={"User-Agent": "cycles-book-companion/1.0 (python urllib)"})
    for attempt in range(1, 4):      # FRED stalls on browser-like user agents; a plain one works
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                body = r.read()
            break
        except OSError as e:
            print(f"  {sid}: attempt {attempt} failed ({e})")
            if attempt == 3:
                raise
            time.sleep(5 * attempt)
    with open(path, "wb") as f:
        f.write(body)
    print("saved", sid, os.path.getsize(path), "bytes")
print("Folder:", out)
