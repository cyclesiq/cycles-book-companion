"""Download the daily closes behind the chapter's figures through the data route of the cycles API.

    python fetch_closes.py            # -> data/<name>.csv for every series that is missing
    python fetch_closes.py --replace  # -> overwrites the files in data/

Series: the silver futures (the continuous contract, the series the newsletter scans) for figure CP3, the
Euro FX futures (the continuous contract) for figure CP5, and the S&P 500 Financials sector index for figure
CP4. WTI crude for figures CP1 and CP2 is FRED's public series DCOILWTICO; you download it yourself (see the
README).

Each market is asked for by its id in your account's market data. Set three environment variables to those
ids: CYCLESIQ_MARKET_SILVER, CYCLESIQ_MARKET_EURO and CYCLESIQ_MARKET_FINANCIALS. The search route of the API
(/api/data/SearchSymbols) finds an id. Market data is a feature of its own; without it, save your own daily
closes as data/SILVER-FUT.csv, data/EURO-FUT.csv and data/SP500-40.csv (two columns: date, close), and
figures.py reads those files.

The key comes from the environment variable CYCLESIQ_API_KEY and is sent in the header X-API-Key; it is never
written to disk or printed. The route, in the order the API wants it: EnsureCompleteDataset and
WaitUntilUpdateCompleted (the series brought up to date on the server), GetDatasetSeries (the bars). Standard
library only. The saved files are licensed market data and are not part of the repository; a clean copy of
this folder fetches them again with this script.
"""
import json
import os
import sys
import time
import urllib.parse
import urllib.request

API = "https://api.cyclesiq.com"
# name of the file in data/ -> (the market in words, the environment variable that holds its id)
SERIES = {"SILVER-FUT": ("the silver futures (the continuous contract)", "CYCLESIQ_MARKET_SILVER"),
          "EURO-FUT": ("the Euro FX futures (the continuous contract)", "CYCLESIQ_MARKET_EURO"),
          "SP500-40": ("the S&P 500 Financials sector index", "CYCLESIQ_MARKET_FINANCIALS")}
BASE = os.path.dirname(os.path.abspath(__file__))


def key():
    k = os.environ.get("CYCLESIQ_API_KEY")
    if not k:
        sys.exit("set CYCLESIQ_API_KEY (an API key from the app's API page)")
    return k


def market_id(name, market, var):
    """The market's id in your account's market data, from the environment; stops with a clear message without it."""
    sid = os.environ.get(var, "").strip()
    if not sid:
        sys.exit(f"Set the environment variable {var} to the id of {market} in your account's market data.\n"
                 "The search route of the API (/api/data/SearchSymbols) finds the id. Market data is a feature "
                 "of its own.\n"
                 f"Without it, save your own daily closes as data/{name}.csv (two columns: date, close); "
                 "figures.py reads that file.")
    return sid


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


def fetch(sid, path):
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
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("observation_date,close\n")
        for d, c in rows:
            f.write(f"{d},{c}\n")
    print("saved", path, f"{len(rows)} closes from {rows[0][0]} to {rows[-1][0]}")


def main():
    out_dir = os.path.join(BASE, "data")
    os.makedirs(out_dir, exist_ok=True)
    for name, (market, var) in SERIES.items():
        path = os.path.join(out_dir, f"{name}.csv")
        if os.path.exists(path) and "--replace" not in sys.argv:
            print("kept", path, "(use --replace)")
            continue
        fetch(market_id(name, market, var), path)


if __name__ == "__main__":
    main()
