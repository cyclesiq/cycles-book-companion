"""What came after the talk: the S&P 500's four cycles of the talk, projected on 6 Jun 2025, against the cycle as the data holds it later.

Reads data/sp500_fred.csv (run fetch_sp500.py first).
1. As on the stage: the Cycle Explorer on the talk window (1 Feb 2022 to 6 Jun 2025), the ideal cycle projected forward.
2. Later: the Cycle Explorer on 1 Feb 2022 to 2 Oct 2026, the band-passed cycle as the data holds it.
Writes data/sp500_followup.csv (for every day: the projection of 6 Jun 2025 and the later band-passed cycle) and
data/sp500_followup.json (the lengths found and the next projected turns). Only these derived values are stored, never the index.

Needs your own API key (https://api.cyclesiq.com/apidocs) in the environment variable CYCLESIQ_API_KEY:
    set CYCLESIQ_API_KEY=...          (Windows; export on Linux and macOS)
The key goes into the header X-API-Key and is never printed or saved (cyclesiq.py).
"""
import csv
import json
from datetime import date
from fetch_sp500_scanner import HERE, CYCLES, WINDOW, api_key, call

LATER = "2026-10-02"                                    # the last day of the later window (fixed, so a rerun gives the same data)
LENGTHS = ("173", "119", "52", "140")                   # the four cycles of the talk (the book figure shows the two steady ones)

if __name__ == "__main__":
    key = api_key()
    with open(HERE / "data" / "sp500_fred.csv") as f:
        rows = [r for r in csv.DictReader(f) if WINDOW[0] <= r["date"] <= LATER]
    if rows[-1]["date"] != LATER:
        raise SystemExit(f"data/sp500_fred.csv ends {rows[-1]['date']}; run fetch_sp500.py for data up to {LATER}.")
    dates, closes = [r["date"] for r in rows], [float(r["close"]) for r in rows]
    cut = dates.index(WINDOW[1]) + 1                     # bars in the talk window

    columns, meta = {}, {"fetched": date.today().isoformat(), "talk_window": list(WINDOW), "later_window": [WINDOW[0], LATER],
                         "cycles": {}}
    for name in LENGTHS:
        low, high = CYCLES[name]
        talk = call("CycleExplorer", dict(minCycleLength=low, maxCycleLength=high, bartelsLimit=0, plotForward=len(dates) - cut,
                                          includeTimeseries="true"), closes[:cut], key)
        later = call("CycleExplorer", dict(minCycleLength=low, maxCycleLength=high, bartelsLimit=0, plotForward=0,
                                           includeTimeseries="true"), closes, key)
        columns[f"projection_{name}"] = [b.get("dominantCycle") for b in talk["timeSeries"]][:len(dates)]
        columns[f"later_{name}"] = [b.get("cycleHighlighter") for b in later["timeSeries"]][:len(dates)]
        meta["cycles"][name] = {"length_on_stage": talk["length"], "length_later": later["length"],
                                "next_top_bars": talk["nexttop"], "next_low_bars": talk["nextlow"]}
        print(f"  {name}: {talk['length']:.0f} days on 6 Jun 2025 (next top in {talk['nexttop']:.1f} bars), {later['length']:.0f} days later")
    with open(HERE / "data" / "sp500_followup.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["date"] + list(columns))
        for i, d in enumerate(dates):
            writer.writerow([d] + ["" if columns[c][i] is None else f"{columns[c][i]:.6f}" for c in columns])
    (HERE / "data" / "sp500_followup.json").write_text(json.dumps(meta, indent=1))
    print(f"wrote data/sp500_followup.csv ({len(dates)} days, {len(dates) - cut} after the talk) and data/sp500_followup.json")
