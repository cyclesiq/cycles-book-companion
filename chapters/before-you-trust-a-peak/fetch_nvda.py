"""Download the daily closes of Nvidia (NVDA, the US listing) through the data route of the cycles API.

    python fetch_nvda.py            # -> data/NVDA.csv, only if the file is missing
    python fetch_nvda.py --fresh    # -> data_fresh/NVDA.csv, leaves the snapshot in data/ alone
    python fetch_nvda.py --replace  # -> data/NVDA.csv, overwrites the snapshot

The key comes from the environment variable CYCLESIQ_API_KEY and is sent in the header X-API-Key; it is
never written to disk or printed. The data route needs market data in your account, which is a feature of
its own. The route, in the order the API wants it:
SearchSymbols (the symbol's id), EnsureCompleteDataset and WaitUntilUpdateCompleted (the series brought up to
date on the server), GetDatasetSeries (the bars). The book's figure T4 uses the snapshot of 5 November 2026
(closes to 4 November 2026, adjusted for the stock splits). Standard library only.
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request

API = "https://api.cyclesiq.com"
SYMBOL, EXCHANGE = "NVDA", "US"
BASE = os.path.dirname(os.path.abspath(__file__))


def key():
    k = os.environ.get("CYCLESIQ_API_KEY")
    if not k:
        sys.exit("set CYCLESIQ_API_KEY (an API key from the app's API page)")
    return k


def get(path, params):
    url = f"{API}{path}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"X-API-Key": key(), "Accept": "application/json",
                                               "User-Agent": "cycles-book-companion/1.0"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return r.read().decode()


def parse_bars(text):
    """GetDatasetSeries answers with a JSON array; if text comes with it, take the array between the outer brackets."""
    try:
        out = json.loads(text)
    except json.JSONDecodeError:
        out = json.loads(text[text.index("["): text.rindex("]") + 1])
    return out if isinstance(out, list) else out["bars"]


def main():
    out_dir = os.path.join(BASE, "data_fresh" if "--fresh" in sys.argv else "data")
    path = os.path.join(out_dir, f"{SYMBOL}.csv")
    if os.path.exists(path) and out_dir.endswith("data") and "--replace" not in sys.argv:
        print("kept", path, "(use --replace or --fresh)")
        return
    hits = json.loads(get("/api/data/SearchSymbols", {"search": SYMBOL, "limit": 20}))
    sid = next(h["symbolId"] for h in hits if h["symbol"] == SYMBOL and h["exchange"] == EXCHANGE)
    state = json.loads(get("/api/data/EnsureCompleteDataset",
                           {"tickerId": sid, "unixFrom": 0, "unixTo": int(time.time()), "lastclose": "true"}))
    if not state.get("isComplete") and state.get("trackingId"):
        for _ in range(6):
            done = json.loads(get("/api/data/WaitUntilUpdateCompleted",
                                  {"requestId": state["trackingId"], "timeoutSeconds": 30}))
            if done.get("status"):
                break
    bars = parse_bars(get("/api/data/GetDatasetSeries",
                          {"tickerid": sid, "from": "2000-01-01 00:00:00Z", "to": "2150-01-01 00:00:00Z", "maxbars": 0}))
    rows = sorted((b["date"][:10], float(b["close"])) for b in bars if b.get("close") is not None)
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("observation_date,close\n")
        for d, c in rows:
            f.write(f"{d},{c}\n")
    print("saved", path, f"{len(rows)} closes from {rows[0][0]} to {rows[-1][0]}")


if __name__ == "__main__":
    main()
