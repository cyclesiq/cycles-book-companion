"""Fetch everything the chapter's test-series figures show from the Cycles API, and store it in data/.

1. Cycle Scanner on the test series: for every cycle found, its length, amplitude, strength, Bartels score,
   Stability Score and its two phase readings (current and average, in radians at the bar after the last),
   plus the full spectrum (one value per cycle length)  -> data/scanner_scores.json
2. Cycle Explorer on the in-sequence series, looking for the 110-bar cycle: for every bar the value,
   the band-passed cycle (Millard's "cycle highlighter") and the ideal cycle, plus the projection
   -> data/explorer_set3_110.csv
3. Cycle Explorer on the in-sequence series again, now looking for its 30-bar cycle  -> data/explorer_set3_30.csv
4. Cycle Explorer on the made-up example series with its 30-bar cycle, the same columns
   -> data/explorer_example_30.csv

Needs your own API key (https://api.cyclesiq.com/apidocs) in the environment variable CYCLESIQ_API_KEY:
    set CYCLESIQ_API_KEY=...          (Windows; export on Linux and macOS)
The key goes into the header X-API-Key and is never printed or saved (cyclesiq.py).
"""
import csv
import json
from datetime import date, timedelta
from pathlib import Path
from cyclesiq import api_key, call

HERE = Path(__file__).resolve().parent
SERIES = {"set2_parallel": "data/set2_three_cycles_parallel.csv", "set3_in_sequence": "data/set3_three_cycles_in_sequence.csv",
          "flipped_cycle_110": "data/flipped_cycle_110.csv"}
SCAN = dict(minCycleLength=5, maxCycleLength=400, bartelsLimit=0, dType=0, useStability="true", sortByStrength="true",
            includeSpectrum="true")
EXPLORE = dict(minCycleLength=100, maxCycleLength=120, bartelsLimit=0, plotForward=150, includeTimeseries="true")
EXAMPLE = dict(minCycleLength=25, maxCycleLength=35, bartelsLimit=0, plotForward=60, includeTimeseries="true")
EXPLORE_30 = dict(minCycleLength=25, maxCycleLength=35, bartelsLimit=0, plotForward=150, includeTimeseries="true")
EXPLORE_50 = dict(minCycleLength=45, maxCycleLength=55, bartelsLimit=0, plotForward=150, includeTimeseries="true")


def explore(name, params, key, out_name):
    dates, values = load(name)
    result = call("CycleExplorer", params, values, key)
    start = date.fromisoformat(dates[0])
    with open(HERE / "data" / out_name, "w", newline="") as f:
        out = csv.writer(f)
        out.writerow(["date", "value", "cycle_highlighter", "ideal_cycle"])
        for i, bar in enumerate(result["timeSeries"]):
            value = values[i] if i < len(values) else ""
            highlighter = bar.get("cycleHighlighter")
            out.writerow([(start + timedelta(days=i)).isoformat(), value,
                          "" if highlighter is None else f"{highlighter:.6f}", f"{bar['dominantCycle']:.6f}"])
    print(f"wrote data/{out_name} (cycle length {result['length']:.0f}, {len(result['timeSeries'])} bars incl. projection)")


def load(path):
    with open(HERE / path) as f:
        rows = list(csv.DictReader(f))
    return [r["date"] for r in rows], [float(r["value"]) for r in rows]


if __name__ == "__main__":
    key = api_key()

    scores = {"fetched": date.today().isoformat(), "scanner_parameters": {k: v for k, v in SCAN.items()}, "series": {}}
    for name, path in SERIES.items():
        _, values = load(path)
        result = call("CycleScanner", SCAN, values, key)
        peaks = [{k: p.get(k) for k in ("cycleLength", "amplitude", "strength", "bartelsValue", "stabilityScore", "phase", "avgPhase")}
                 for p in result.get("peaks", [])]
        scores["series"][name] = {"peaks": peaks, "spectrum": result.get("spectrum")}
        print(name)
        for p in peaks[:3]:
            print(f"  length {p['cycleLength']:6.1f}  Bartels {p['bartelsValue']:6.2f}  Stability Score {p['stabilityScore']:.2f}")
    (HERE / "data" / "scanner_scores.json").write_text(json.dumps(scores, indent=1))
    print("wrote data/scanner_scores.json")

    explore(SERIES["set3_in_sequence"], EXPLORE, key, "explorer_set3_110.csv")
    explore(SERIES["set3_in_sequence"], EXPLORE_30, key, "explorer_set3_30.csv")
    explore(SERIES["set3_in_sequence"], EXPLORE_50, key, "explorer_set3_50.csv")
    for params, length in ((EXPLORE_30, 30), (EXPLORE_50, 50), (EXPLORE, 110)):
        explore(SERIES["set2_parallel"], params, key, f"explorer_set2_{length}.csv")
    explore("data/example_price_30.csv", EXAMPLE, key, "explorer_example_30.csv")
