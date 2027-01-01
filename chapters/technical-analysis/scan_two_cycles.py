"""Ask the cycles API which cycle it ranks first on the two-cycle series S2 (360 and 120 days).

The chapter's two-cycle example (figure F5) takes the cycle the Cycle Scanner ranks first, as a
reader would on a real chart. This script asks the scanner with the same settings as for the
markets (measure_cycles.py) on the last 1,000 to 3,000 bars of S2 and writes the answers to
data/scan_two_cycles.json. Your own key, from the environment, in the header X-API-Key:

    set CYCLESIQ_API_KEY=...          (Windows)   or   export CYCLESIQ_API_KEY=...
    python scan_two_cycles.py

The script writes into the folder data/. If it is not there yet, make it first (fetch_fred.py does).
"""
import json, os, sys
from datetime import date

from measure_cycles import SETTINGS, scan
from series import s2_two_cycles

WINDOWS = (1000, 1200, 1500, 2000, 3000)     # the last n bars of S2
BASE = os.path.dirname(os.path.abspath(__file__))


def main():
    key = os.environ.get("CYCLESIQ_API_KEY")
    if not key:
        sys.exit("Set the environment variable CYCLESIQ_API_KEY first (a key from the app's API page).")
    price, _ = s2_two_cycles()
    out = dict(note="Cycle Scanner answers for the two-cycle series S2 (series.py), the last n bars, "
                    "settings as in measure_cycles.py.",
               obtained=str(date.today()), settings=SETTINGS, windows={})
    for n in WINDOWS:
        res = scan(price[-n:], key)
        peaks = [{k: p.get(k) for k in ("cycleLength", "amplitude", "strength", "bartelsValue",
                                        "stabilityScore", "dominantRank")} for p in res.get("peaks", [])]
        out["windows"][str(n)] = dict(dominantPeakFinder=res.get("dominantPeakFinder"), peaks=peaks)
        first = [p for p in peaks if p["dominantRank"] == 1]
        print(f"last {n} bars: ranked first {first[0]['cycleLength'] if first else '-'} days; "
              + ", ".join(f"{p['cycleLength']:.0f} d (rank {p['dominantRank']}, strength {p['strength']:.2f})"
                          for p in peaks))
    path = os.path.join(BASE, "data", "scan_two_cycles.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, indent=2)
    print("wrote", path)


if __name__ == "__main__":
    main()
