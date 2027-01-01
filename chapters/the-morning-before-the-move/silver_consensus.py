"""The Cycle Consensus Score on the silver futures, day by day, through the cycles API.

    python silver_consensus.py                      # 20 July to 15 September 2026
    python silver_consensus.py 2026-08-01 2026-09-30

The newsletter prints a market only while its score is in the critical zone (beyond 60 either way), so the
days after silver left the bottoming list in late August are not in any issue. This script asks the API's
consensus route for the score at the close of every trading day in the range, each time on the last 1,200
closes up to that day (the book's window; the API's default settings, the cyclic RSI included), and saves the
answers in data/silver_consensus.json. It computes nothing itself; the engine is the API's.

Needs data/SILVER-FUT.csv (fetch_closes.py makes it, or you save your own daily closes of the silver futures
there: two columns, date and close) and the key in CYCLESIQ_API_KEY. The closes go to the API in the request
body, so the script needs no market id.
"""
import csv
import json
import os
import sys
import urllib.error
import urllib.request

API = "https://api.cyclesiq.com"
WINDOW = 1200
BASE = os.path.dirname(os.path.abspath(__file__))


def key():
    k = os.environ.get("CYCLESIQ_API_KEY")
    if not k:
        sys.exit("set CYCLESIQ_API_KEY (an API key from the app's API page)")
    return k


def post(path, body):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode(), method="POST", headers={
        "X-API-Key": key(), "Content-Type": "application/json", "User-Agent": "cycles-book-companion/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        sys.exit(f"{e.code} from {path}: {e.read().decode('utf-8', 'replace')[:400]}")


def main():
    frm = sys.argv[1] if len(sys.argv) > 1 else "2026-07-20"
    to = sys.argv[2] if len(sys.argv) > 2 else "2026-09-15"
    rows = []
    with open(os.path.join(BASE, "data", "SILVER-FUT.csv"), encoding="utf-8") as f:
        for r in csv.reader(f):
            if r[0][:2] == "20":
                rows.append((r[0], float(r[1])))
    rows.sort()
    out = []
    for i, (d, _) in enumerate(rows):
        if d < frm or d > to or i + 1 < WINDOW:
            continue
        window = [p for _, p in rows[i + 1 - WINDOW: i + 1]]
        a = post("/api/CycleConsensus/calculate", {"datapoints": window})
        a.pop("timeSeries", None)
        rec = {"date": d, "close": rows[i][1], "score": a.get("combinedScore"),
               "bullish": a.get("bullishConsensus"), "bearish": a.get("bearishConsensus"),
               "crsi": a.get("crsiSignal"),
               "ncycles": (a.get("bullishCycleCount") or 0) + (a.get("bearishCycleCount") or 0), "raw": a}
        out.append(rec)
        print(f"{d}  close {rows[i][1]:7.2f}  score {rec['score']:+6.1f}  bull {rec['bullish']}  bear {rec['bearish']}  "
              f"crsi {rec['crsi']}  cycles {rec['ncycles']}")
    os.makedirs(os.path.join(BASE, "data"), exist_ok=True)
    with open(os.path.join(BASE, "data", "silver_consensus.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)


if __name__ == "__main__":
    main()
