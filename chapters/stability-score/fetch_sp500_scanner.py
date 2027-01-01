"""Scan the S&P 500 window of the talk (1 Feb 2022 to 6 Jun 2025) with the Cycles API and keep what the figures show.

Reads data/sp500_fred.csv (run fetch_sp500.py first).
1. Cycle Scanner: every cycle found, with length, strength, Bartels score and Stability Score -> data/sp500_scanner_scores.json
2. Cycle Explorer for the four cycles of the talk (about 173, 119, 52 and 140 days): for every day the band-passed
   cycle and the ideal cycle, plus 150 days of projection -> data/sp500_explorer.csv
Only these derived values are stored, never the index itself.

Needs your own API key (https://api.cyclesiq.com/apidocs) in the environment variable CYCLESIQ_API_KEY:
    set CYCLESIQ_API_KEY=...          (Windows; export on Linux and macOS)
The key goes into the header X-API-Key and is never printed or saved (cyclesiq.py).
"""
import csv
import json
from datetime import date
from pathlib import Path
from cyclesiq import api_key, call

HERE = Path(__file__).resolve().parent
WINDOW = ("2022-02-01", "2025-06-06")
SCAN = dict(minCycleLength=5, maxCycleLength=400, bartelsLimit=0, dType=0, useStability="true", sortByStrength="true")
# search ranges for the Cycle Explorer, one per cycle of the talk (its slide showed 171, 120, 52 and 142 days)
CYCLES = {"173": (165, 180), "119": (110, 128), "52": (48, 56), "140": (135, 146)}
FORWARD = 150


if __name__ == "__main__":
    key = api_key()
    with open(HERE / "data" / "sp500_fred.csv") as f:
        rows = [r for r in csv.DictReader(f) if WINDOW[0] <= r["date"] <= WINDOW[1]]
    dates, closes = [r["date"] for r in rows], [float(r["close"]) for r in rows]

    result = call("CycleScanner", SCAN, closes, key)
    peaks = [{k: p.get(k) for k in ("cycleLength", "amplitude", "strength", "bartelsValue", "stabilityScore", "phase", "avgPhase")}
             for p in result.get("peaks", [])]
    out = {"fetched": date.today().isoformat(), "window": {"from": dates[0], "to": dates[-1], "days": len(dates)},
           "scanner_parameters": SCAN, "peaks": peaks}
    (HERE / "data" / "sp500_scanner_scores.json").write_text(json.dumps(out, indent=1))
    print(f"scanned {dates[0]} to {dates[-1]} ({len(dates)} days): {len(peaks)} cycles -> data/sp500_scanner_scores.json")

    columns = {}
    for name, (low, high) in CYCLES.items():
        params = dict(minCycleLength=low, maxCycleLength=high, bartelsLimit=0, plotForward=FORWARD, includeTimeseries="true")
        explored = call("CycleExplorer", params, closes, key)
        series = explored["timeSeries"]
        columns[f"highlighter_{name}"] = [b.get("cycleHighlighter") for b in series]
        columns[f"ideal_{name}"] = [b.get("dominantCycle") for b in series]
        print(f"  Cycle Explorer {low} to {high}: found {explored['length']:.0f} days, {len(series)} bars incl. projection")
    n = len(next(iter(columns.values())))
    with open(HERE / "data" / "sp500_explorer.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["bar", "date"] + list(columns))
        for i in range(n):
            cells = ["" if columns[c][i] is None else f"{columns[c][i]:.6f}" for c in columns]
            writer.writerow([i, dates[i] if i < len(dates) else ""] + cells)
    print(f"wrote data/sp500_explorer.csv ({n} bars, the last {n - len(dates)} are the projection)")
