"""Scan the S&P 500 as if today were 22 November 2022 (the book's running example) and keep what the figures show.

Reads data/sp500_yahoo.csv (run fetch_sp500_yahoo.py first).
1. Cycle Scanner on the 1,200 daily closes from 20 February 2018 to 22 November 2022, with the book's settings (HP filter,
   lengths of 30 to 400 days, the peak finder and the Stability Score on, no minimum Bartels score): every cycle found
   with length, amplitude, strength, Bartels score, Stability Score, Rank and the two phases
   -> data/sp500_2022-11-22_scan.json
2. Cycle Explorer for eight cycles of that list: for every day the band-passed cycle and the ideal cycle, plus 150
   days of projection -> data/sp500_2022-11-22_explorer.csv
Only these derived values are stored, never the index itself.

Needs your own API key in the environment variable CYCLESIQ_API_KEY (see cyclesiq.py). Standard library only.
"""
import csv
import json
from datetime import date
from pathlib import Path
from cyclesiq import api_key, call

HERE = Path(__file__).resolve().parent
SCAN_DAY, BARS = "2022-11-22", 1200
SCAN = dict(dType=0, minCycleLength=30, maxCycleLength=400, cycleResolution=1.0, bartelsLimit=0,
            sortByStrength="true", dominantPeakFinder="true", useStability="true", includeSpectrum="false")
KEEP = ("cycleLength", "amplitude", "strength", "bartelsValue", "stabilityScore", "dominantRank", "phase", "avgPhase")
CYCLES = (80, 287, 168, 49, 53, 71, 39, 34)          # the three ranked cycles, the strongest, and four weaker ones
FORWARD = 150

if __name__ == "__main__":
    key = api_key()
    with open(HERE / "data" / "sp500_yahoo.csv") as f:
        rows = [r for r in csv.DictReader(f) if r["date"] <= SCAN_DAY][-BARS:]
    assert rows[-1]["date"] == SCAN_DAY
    dates, closes = [r["date"] for r in rows], [float(r["close"]) for r in rows]

    result = call("CycleScanner", SCAN, closes, key)
    peaks = [{k: p.get(k) for k in KEEP} for p in result.get("peaks", [])]
    out = {"fetched": date.today().isoformat(), "scan_day": SCAN_DAY, "scanner_parameters": SCAN,
           "window": {"from": dates[0], "to": dates[-1], "days": len(dates)}, "peaks": peaks}
    (HERE / "data" / "sp500_2022-11-22_scan.json").write_text(json.dumps(out, indent=1))
    print(f"{dates[0]} to {dates[-1]} ({len(dates)} closes): {len(peaks)} peaks, "
          f"{sum(p['bartelsValue'] >= 49 for p in peaks)} with a Bartels score of 49 or more")
    for p in sorted(peaks, key=lambda p: -p["stabilityScore"]):
        print(f"   {p['cycleLength']:5.0f} days  rank {p['dominantRank']}  amplitude {p['amplitude']:6.1f}  strength {p['strength']:5.2f}  "
              f"Bartels {p['bartelsValue']:5.1f}  Stability Score {p['stabilityScore']:.2f}  phase {p['phase']:.2f}  avg {p['avgPhase']:.2f}")

    columns = {}
    for length in CYCLES:
        params = dict(minCycleLength=length - 2, maxCycleLength=length + 2, bartelsLimit=0, plotForward=FORWARD,
                      includeTimeseries="true")
        explored = call("CycleExplorer", params, closes, key)
        series = explored["timeSeries"]
        columns[f"highlighter_{length}"] = [b.get("cycleHighlighter") for b in series]
        columns[f"ideal_{length}"] = [b.get("dominantCycle") for b in series]
        print(f"  Cycle Explorer {length - 2} to {length + 2}: found {explored['length']:.0f} days")
    n = len(next(iter(columns.values())))
    with open(HERE / "data" / "sp500_2022-11-22_explorer.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["bar", "date"] + list(columns))
        for i in range(n):
            cells = ["" if columns[c][i] is None else f"{columns[c][i]:.6f}" for c in columns]
            writer.writerow([i, dates[i] if i < len(dates) else ""] + cells)
    print(f"wrote data/sp500_2022-11-22_explorer.csv ({n} bars, the last {n - len(dates)} are the projection)")
