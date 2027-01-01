"""Walk-forward scans of the dominant cycle for the real-market figures of the cyclic RSI chapter.

For every market and every year from 2019 to 2025, the cycles API's Cycle Scanner runs on the last 1,200 daily
closes up to 30 September (the book's in-sample window: three repetitions of the longest cycle you want to find,
about 1,200 bars for cycles up to 400 days). The cycle ranked first is used for the following twelve months,
1 October to 30 September, which the scan has not seen. No hindsight.

    set CYCLESIQ_API_KEY=...          (Windows)   or   export CYCLESIQ_API_KEY=...
    python scan_markets.py                 # -> data/walkforward_cycles_1200.json (resumes; skips stored scans)
    python scan_markets.py SP500 NASDAQCOM  # only these markets

The closes come from fetch_fred.py and fetch_yahoo.py. data/NASDAQCOM.csv (the FRED series NASDAQCOM) is not made by
either of them: download it yourself, or name the markets you have.

Settings as for every scan in the book: HP-filter detrending (dType 0), cycles from 30 to 400 days, Bartels limit 49,
dominant-peak finder and stability score on. The key goes in the header X-API-Key and is read from the environment,
never from a file.
"""
import json, os, sys, time, urllib.parse, urllib.request
from datetime import date

import numpy as np
from market_data import load_closes

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "data", "walkforward_cycles_1200.json")
MARKETS = ["SP500", "DJIA", "NASDAQCOM", "RUT2000", "RSP", "GSPC", "DJI"]
YEARS = range(2019, 2026)
BARS = 1200
SETTINGS = dict(dType=0, minCycleLength=30, maxCycleLength=400, bartelsLimit=49,
                sortByStrength="true", dominantPeakFinder="true", useStability="true")
URL = "https://api.cyclesiq.com/api/cycles/CycleScanner"


def scan(closes, key):
    q = urllib.parse.urlencode(SETTINGS)
    req = urllib.request.Request(f"{URL}?{q}", data=json.dumps([float(c) for c in closes]).encode(),
                                 headers={"Content-Type": "application/json", "Accept": "application/json",
                                          "X-API-Key": key, "User-Agent": "cycles-book-companion/1.0"})
    for attempt in range(1, 4):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                text = r.read().decode()
            break
        except OSError as e:
            print("   attempt", attempt, "failed:", e)
            if attempt == 3:
                raise
            time.sleep(5 * attempt)
    if not text.lstrip().startswith("{"):
        sys.exit("unexpected answer: " + text[:200])
    return json.loads(text)


def main():
    key = os.environ.get("CYCLESIQ_API_KEY")
    if not key:
        sys.exit("Set the environment variable CYCLESIQ_API_KEY first.")
    markets = [m for m in sys.argv[1:] if not m.startswith("--")] or MARKETS
    store = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {
        "description": "Rank-1 cycle of the cycles API Cycle Scanner on the last 1,200 daily closes up to 30 September "
                       "of each year (HP-filter detrending, cycles 30 to 400 days, Bartels limit 49, dominant-peak "
                       "finder and stability score on). Each year's cycle serves the following twelve months, "
                       "1 October to 30 September, which the scan has not seen.",
        "fields": "year: {length, strength, stability, bartels, in_sample [first, last], peaks [all peaks]}"}
    for m in markets:
        dates, close = load_closes(m)
        store.setdefault(m, {})
        for y in YEARS:
            if str(y) in store[m]:
                continue
            keep = np.flatnonzero(dates <= np.datetime64(f"{y}-09-30"))
            idx = keep[-BARS:]
            res = scan(close[idx], key)
            peaks = res.get("peaks", [])
            top = ([p for p in peaks if p.get("dominantRank") == 1] or sorted(peaks, key=lambda p: -p["strength"]))[0]
            store[m][str(y)] = dict(length=top["cycleLength"], strength=top["strength"],
                                    stability=top.get("stabilityScore"), bartels=top.get("bartelsValue"),
                                    in_sample=[str(dates[idx[0]]), str(dates[idx[-1]])], bars=int(len(idx)),
                                    scanned_on=str(date.today()),
                                    peaks=[{k: p.get(k) for k in ("cycleLength", "strength", "stabilityScore",
                                                                  "bartelsValue", "dominantRank")} for p in peaks])
            print(f"{m} {y}: rank 1 = {top['cycleLength']} days (strength {top['strength']}, "
                  f"stability {top.get('stabilityScore')}, Bartels {top.get('bartelsValue')}), "
                  f"{len(idx)} bars {dates[idx[0]]} to {dates[idx[-1]]}")
            with open(OUT, "w", encoding="utf-8") as f:
                json.dump(store, f, indent=1)
    print("wrote", os.path.relpath(OUT, BASE))


if __name__ == "__main__":
    main()
