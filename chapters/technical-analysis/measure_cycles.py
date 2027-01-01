"""Measure the dominant cycle of the S&P 500 and the Dow once, as of the measurement date.

The figures F8 and F9 use the lengths given in the README, measured once
with the cycles API before the plotted year starts (no hindsight). This script lets a
reader repeat the measurement with their own API key (https://api.cyclesiq.com/apidocs; the
dominant-peak finder needs the PRO level, without it every dominantRank is 0). The key goes in
the header X-API-Key and is read from the environment, never from a file:

    set CYCLESIQ_API_KEY=...          (Windows)   or   export CYCLESIQ_API_KEY=...
    python fetch_fred.py              # first: the closes, and the data/ folder
    python measure_cycles.py          # -> data/dominant_cycles_fresh.json

Settings (the same as for the book's measurement): CycleScanner on the daily closes from the
first FRED day up to the measurement date, HP-filter detrending (dType 0, as in the
WhenToTrade app), cycles from 30 to 400 days, Bartels limit 49, dominant-peak finder and
stability score on. The dominant cycle is the peak ranked 1 by the dominant-peak finder.
"""
import json, os, sys, urllib.parse, urllib.request
from datetime import date

from market_data import load_closes

MEASURE_DATE = "2025-09-30"            # last day of the in-sample data
SETTINGS = dict(dType=0, minCycleLength=30, maxCycleLength=400, bartelsLimit=49,
                sortByStrength="true", dominantPeakFinder="true", useStability="true")
URL = "https://api.cyclesiq.com/api/cycles/CycleScanner"

BASE = os.path.dirname(os.path.abspath(__file__))


def scan(closes, key):
    q = urllib.parse.urlencode(SETTINGS)
    req = urllib.request.Request(f"{URL}?{q}", data=json.dumps(list(map(float, closes))).encode(),
                                 headers={"Content-Type": "application/json", "Accept": "application/json",
                                          "X-API-Key": key, "User-Agent": "cycles-book-companion/1.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        text = r.read().decode()
    if "quota exceeded" in text.lower() and not text.lstrip().startswith("{"):
        sys.exit("API quota exceeded: " + text[:200])
    return json.loads(text)


def main():
    key = os.environ.get("CYCLESIQ_API_KEY")
    if not key:
        sys.exit("Set the environment variable CYCLESIQ_API_KEY first (a key from the app's API page).")
    out = {}
    for sid in ("SP500", "DJIA"):
        dates, closes = load_closes(sid)
        keep = dates <= MEASURE_DATE
        res = scan(closes[keep], key)
        peaks = res.get("peaks", [])
        ranked = [p for p in peaks if p.get("dominantRank") == 1] or sorted(peaks, key=lambda p: -p["strength"])
        top = ranked[0]
        out[sid] = dict(length=top["cycleLength"], strength=top["strength"],
                        stability=top.get("stabilityScore"), bartels=top.get("bartelsValue"),
                        dominant_rank=top.get("dominantRank"),
                        in_sample=[str(dates[keep][0]), str(dates[keep][-1])], bars=int(keep.sum()),
                        measured_on=str(date.today()), tool="api.cyclesiq.com CycleScanner",
                        settings=SETTINGS,
                        all_peaks=[{k: p.get(k) for k in ("cycleLength", "strength", "stabilityScore",
                                                          "bartelsValue", "dominantRank")} for p in peaks])
        print(f"{sid}: dominant cycle {top['cycleLength']} days (strength {top['strength']}, "
              f"stability {top.get('stabilityScore')}), {keep.sum()} bars up to {dates[keep][-1]}")
    path = os.path.join(BASE, "data", "dominant_cycles_fresh.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print("wrote", path)


if __name__ == "__main__":
    main()
