"""Ask the cycles API for the four steps on one market and save its answers for the figures.

    export CYCLESIQ_API_KEY=...        (Windows: set CYCLESIQ_API_KEY=...)
    python fetch_yahoo.py              # the closes, if data/GSPC.csv is not there yet
    python scan_with_api.py            # -> data/scan_gspc_2022-11-22.json (the S&P 500)
    python scan_with_api.py DJI        # the Dow instead
    python scan_with_api.py GSPC 2026-10-02   # another last day of the window

Two routes of the API (https://api.cyclesiq.com/apidocs), the key in the header X-API-Key, never in a file:

    POST /api/DSP/Detrend          the trend the filter draws (ret=true) and the swing around it (ret=false),
                                   dtype 0, the Hodrick-Prescott filter with the scanner's own setting (lbda 0)
    POST /api/cycles/CycleScanner  the spectrum (one amplitude per cycle length from 5 to 400 days) and every
                                   peak with its length, amplitude, phase, strength, Bartels score, Stability
                                   Score and Rank; bartelsLimit 0 here, so that the peaks that fail the
                                   default gate of 49 are listed too and the figure can show them as open dots.
                                   A second call with the default gate (bartelsLimit 49) adds strengthListed:
                                   the strength as the default list shows it (the scanner scales strength
                                   within the list it returns, so the two calls give different numbers and
                                   the same order)

The book's files data/scan_gspc_2022-11-22.json and data/scan_dji_2022-11-22.json were written on
19 Nov 2026 with this script: the 1,200 closes that end on the given day (20 February 2018 to 22 November
2022). The
closes are sent as a JSON array in the body (oldest first); a reader with a stored dataset can pass datasetid instead.
The dominant-peak finder needs the PRO level; without it every dominantRank is 0.
"""
import csv, json, os, sys, urllib.parse, urllib.request
from datetime import date

API = "https://api.cyclesiq.com"
SCAN = dict(dType=0, minCycleLength=30, maxCycleLength=400, cycleResolution=1.0, bartelsLimit=0,
            sortByStrength="true", dominantPeakFinder="true", useStability="true", includeSpectrum="true")
BARS = 1200                         # the book's window: about 1,200 daily closes, ending on the scan day
BASE = os.path.dirname(os.path.abspath(__file__))


def load_closes(sid, last):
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
    return dates[-BARS:], closes[-BARS:]


def call(route, params, closes, key):
    req = urllib.request.Request(f"{API}{route}?{urllib.parse.urlencode(params)}", data=json.dumps(closes).encode(),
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
    dates, closes = load_closes(sid, last)

    trend = call("/api/DSP/Detrend", dict(dtype=0, ret="true"), closes, key)
    cycle = call("/api/DSP/Detrend", dict(dtype=0, ret="false"), closes, key)
    scan = call("/api/cycles/CycleScanner", SCAN, closes, key)
    listed = call("/api/cycles/CycleScanner", dict(SCAN, bartelsLimit=49, includeSpectrum="false"), closes, key)
    on_screen = {p["cycleLength"]: p["strength"] for p in listed.get("peaks", [])}     # the default list's strength
    if scan.get("statusCode") not in (None, "OK"):
        sys.exit("API answer: " + str(scan.get("statusCode")) + " " + str(scan.get("license", ""))[:200])
    assert len(trend) == len(cycle) == len(closes), (len(trend), len(cycle), len(closes))
    assert max(abs(t + c - x) for t, c, x in zip(trend, cycle, closes)) < 1e-6      # trend + swing = close

    keep = ("cycleLength", "amplitude", "phase", "avgPhase", "bartelsValue", "strength", "dominantRank", "stabilityScore")
    out = dict(
        note=f"Answers of the cycles API for {sid}, daily closes {dates[0]} to {dates[-1]} ({len(closes)} bars), "
             f"obtained on {date.today()} with scan_with_api.py: the Detrend route (dtype 0, the trend and the swing "
             f"around it) and the Cycle Scanner route (settings below; bartelsLimit 0 lists every peak with its "
             f"Bartels score; the spectrum holds one amplitude per cycle length from cycleStart on).",
        market=sid, window=dict(first=dates[0], last=dates[-1], bars=len(closes)),
        settings=SCAN, obtained=str(date.today()),
        dates=dates, trend=[round(v, 4) for v in trend], cycle=[round(v, 4) for v in cycle],
        cycleStart=scan.get("cycleStart"), cycleEnd=scan.get("cycleEnd"), cycleResolution=scan.get("cycleResolution"),
        peaks=[dict({k: p.get(k) for k in keep}, strengthListed=on_screen.get(p.get("cycleLength")))
               for p in scan.get("peaks", [])],
        spectrum=scan.get("spectrum", []),
    )
    path = os.path.join(BASE, "data", f"scan_{sid.lower()}_{last}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f)
    ranked = sorted((p for p in out["peaks"] if p.get("dominantRank")), key=lambda p: p["dominantRank"])
    print(f"{sid}: {len(closes)} bars, {len(out['peaks'])} peaks listed, ranked:",
          ", ".join(f"{p['dominantRank']}: {p['cycleLength']:.0f}" for p in ranked))
    print("wrote", path)


if __name__ == "__main__":
    main()
