"""Download the daily closes of the chip index (PHLX Semiconductor) through the data route of the cycles API.

    python fetch_closes.py            # -> data/SOX.csv if it is missing
    python fetch_closes.py --replace  # -> overwrites the snapshot

The series is the one the newsletter scans. Its id is read from the environment variable CYCLESIQ_MARKET_SOX:
the id of the chip index in your account's market data (the search route of the API finds it; market data is
a feature of its own). Without market data, save your own daily closes as data/SOX.csv (a header line, then
one line per day: the date as YYYY-MM-DD, a comma, the close) and skip this script; the other scripts read
that file.

The route, in the order the API wants it: EnsureCompleteDataset and WaitUntilUpdateCompleted (the series
brought up to date on the server), GetDatasetSeries (the bars). The saved file is licensed market data and is
not in the repository; a clean copy of this folder fetches it again with this script.
"""
import json
import os
import sys
import time

from cyclesiq import DATA, get

MARKET_ENV = "CYCLESIQ_MARKET_SOX"
SERIES = {"SOX": os.environ.get(MARKET_ENV, "").strip()}
NO_MARKET = (f"{MARKET_ENV} is not set. Set it to the id of the chip index (PHLX Semiconductor) in your account's "
             "market data; the search route of the cycles API finds it (market data is a feature of its own). "
             "Without market data, save your own daily closes as data/SOX.csv (a header line, then one line per "
             "day: the date as YYYY-MM-DD, a comma, the close) and skip this script; the other scripts read that file.")


def parse_bars(text):
    try:
        out = json.loads(text)
    except json.JSONDecodeError:
        out = json.loads(text[text.index("["): text.rindex("]") + 1])
    return out if isinstance(out, list) else out["bars"]


def fetch(sid, path):
    if not sid:
        raise SystemExit(NO_MARKET)
    state =json.loads(get("/api/data/EnsureCompleteDataset",
                           {"tickerId": sid, "unixFrom": 0, "unixTo": int(time.time()), "lastclose": "true"}))
    if not state.get("isComplete") and state.get("trackingId"):
        for _ in range(6):
            done = json.loads(get("/api/data/WaitUntilUpdateCompleted",
                                  {"requestId": state["trackingId"], "timeoutSeconds": 30}))
            if done.get("status"):
                break
    bars = parse_bars(get("/api/data/GetDatasetSeries",
                          {"tickerid": sid, "from": "2000-01-01 00:00:00Z", "to": "2150-01-01 00:00:00Z",
                           "maxbars": 0}))
    rows = sorted((b["date"][:10], float(b["close"])) for b in bars if b.get("close") is not None)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("observation_date,close\n")
        for d, c in rows:
            f.write(f"{d},{c}\n")
    print("saved", os.path.basename(path), f"{len(rows)} closes from {rows[0][0]} to {rows[-1][0]}")


if __name__ == "__main__":
    os.makedirs(DATA, exist_ok=True)
    for name, sid in SERIES.items():
        path = os.path.join(DATA, f"{name}.csv")
        if os.path.exists(path) and "--replace" not in sys.argv:
            print("kept", path, "(use --replace)")
            continue
        fetch(sid, path)
