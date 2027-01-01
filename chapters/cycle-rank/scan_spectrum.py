"""Scan a market's cycle spectrum with the cycles API and save it for the figures.

The book's figures use data/spectrum_sp500_2022-11-22.json, written by this script on 19 Nov 2026.
It runs the scan through the REST API with your own key
(https://api.cyclesiq.com/apidocs; the dominant-peak finder needs the PRO level):

    export CYCLESIQ_API_KEY=...        (Windows: set CYCLESIQ_API_KEY=...)
    python fetch_yahoo.py              # the closes, if data/GSPC.csv is not there yet
    python scan_spectrum.py            # -> data/spectrum_sp500_2022-11-22_fresh.json
    python scan_spectrum.py DJI        # the Dow instead -> data/spectrum_dow_2022-11-22_fresh.json
    python scan_spectrum.py GSPC 2024-04-30 2261   # another last day and another count of closes

Settings, the same as for the book's file: HP-filter detrending (dtype 0), cycles from 30 to 400
days, Bartels limit 49, sorted by strength, dominant-peak finder and stability score on, the
full spectrum included. The key goes into the header X-API-Key and never into this file.

Run on 19 Nov 2026 against the live API for the book's file (see README.md).
"""
import csv, json, os, sys, urllib.parse, urllib.request
from datetime import date

URL = "https://api.cyclesiq.com/api/cycles/CycleScanner"
SETTINGS = dict(dtype=0, minCycleLength=30, maxCycleLength=400, bartelsLimit=49, cycleResolution=1.0,
                sortByStrength="true", dominantPeakFinder="true", useStability="true", includeSpectrum="true")
BARS = 1200                         # the book's window: the 1,200 daily closes up to the last day
NAMES = {"GSPC": "sp500", "DJI": "dow"}

BASE = os.path.dirname(os.path.abspath(__file__))


def load_closes(sid, last, bars):
    path = os.path.join(BASE, "data", sid + ".csv")
    if not os.path.exists(path):
        sys.exit(f"{path} is missing: run fetch_yahoo.py first")
    dates, closes = [], []
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.reader(f):
            if not row or not row[0][:1].isdigit() or row[1] in ("", "."):
                continue                                  # header, or a holiday without a value
            if row[0] <= last:
                dates.append(row[0]); closes.append(float(row[1]))
    return dates[-bars:], closes[-bars:]


def scan(closes, key):
    q = urllib.parse.urlencode(SETTINGS)
    req = urllib.request.Request(f"{URL}?{q}", data=json.dumps(closes).encode(),
                                 headers={"Content-Type": "application/json", "Accept": "application/json",
                                          "X-API-Key": key, "User-Agent": "cycles-book-companion/1.0"})
    with urllib.request.urlopen(req, timeout=180) as r:
        return json.loads(r.read().decode())


def main():
    key = os.environ.get("CYCLESIQ_API_KEY")
    if not key:
        sys.exit("Set the environment variable CYCLESIQ_API_KEY first (a key from the app's API page).")
    sid = sys.argv[1] if len(sys.argv) > 1 else "GSPC"
    last = sys.argv[2] if len(sys.argv) > 2 else "2022-11-22"
    bars = int(sys.argv[3]) if len(sys.argv) > 3 else BARS
    dates, closes = load_closes(sid, last, bars)
    res = scan(closes, key)
    if res.get("statusCode") not in (None, "OK"):
        sys.exit("API answer: " + str(res.get("statusCode")) + " " + str(res.get("license", ""))[:200])
    keep = ("cycleLength", "amplitude", "bartelsValue", "strength", "dominantRank", "stabilityScore")
    out = dict(
        note=f"Cycle Scanner answer of the cycles API for {sid} (Yahoo Finance closes), daily closes {dates[0]} to {dates[-1]} "
             f"({len(closes)} bars), scanned on {date.today()} with scan_spectrum.py.",
        market=sid, window=dict(first=dates[0], last=dates[-1], bars=len(closes)),
        settings=SETTINGS, obtained=str(date.today()),
        cycleStart=res.get("cycleStart"), cycleEnd=res.get("cycleEnd"), cycleResolution=res.get("cycleResolution"),
        peaks=[{k: p.get(k) for k in keep} for p in res.get("peaks", [])],
        spectrum=res.get("spectrum", []),
    )
    path = os.path.join(BASE, "data", f"spectrum_{NAMES.get(sid, sid.lower())}_{last}_fresh.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=1)
    ranked = sorted((p for p in out["peaks"] if p.get("dominantRank")), key=lambda p: p["dominantRank"])
    print(f"{sid}: {len(out['peaks'])} peaks, ranked:", ", ".join(f"{p['dominantRank']}: {p['cycleLength']:.0f}" for p in ranked))
    print("wrote", path, "(rename it to replace the book's file)")


if __name__ == "__main__":
    main()
