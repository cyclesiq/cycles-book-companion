"""The cycles of the chip index as the API found them on a row of days in 2026: the two questions of the method page.

    python chips_cycles.py                # every Friday from 24 April to 20 November 2026 plus the key days
    python chips_cycles.py --bars 1150    # the newsletter's window -> data/chips_cycles_1150.json

For each day (only the closes up to that day are sent) and each of four bands of cycle length, the script asks
the Cycle Explorer of the cycles API for the cycle it finds in the band: its length, the state of its phase and
the bars the API gives to its last and next top and low. The bar counts are turned into dates on the index's own
trading calendar. That is all: the script reads the API's answers and prints them side by side, so that one can
see whether a cycle found in June is still the same cycle in September and in November (the same length, and
turns that stay on the same dates), or only a cycle of the same length.

Needs data/SOX.csv (fetch_closes.py) and the key in CYCLESIQ_API_KEY.
"""
import datetime as dt
import json
import os
import sys

from cyclesiq import DATA, WINDOW, closes, post

BANDS = {"80": (74, 90), "120": (112, 128), "185": (176, 200), "255": (245, 270)}
KEY_DAYS = ["2026-03-30", "2026-05-07", "2026-06-05", "2026-06-08", "2026-06-22", "2026-07-29", "2026-09-14",
            "2026-10-06", "2026-11-04", "2026-11-13", "2026-11-20"]


def trading_day(rows, i, offset):
    """The date `offset` bars from bar i: on the calendar of the saved closes, beyond it on weekdays."""
    j = i + round(offset)
    if 0 <= j < len(rows):
        return rows[j][0]
    d = dt.date.fromisoformat(rows[-1][0])
    for _ in range(j - (len(rows) - 1)):
        d += dt.timedelta(days=1)
        while d.weekday() > 4:
            d += dt.timedelta(days=1)
    return d.isoformat() + "*"                       # * = beyond the saved closes, weekdays only


def main():
    args = sys.argv[1:]
    bars = int(args[args.index("--bars") + 1]) if "--bars" in args else WINDOW
    out = os.path.join(DATA, "chips_cycles.json" if bars == WINDOW else f"chips_cycles_{bars}.json")
    rows = closes()
    index = {d: i for i, (d, _) in enumerate(rows)}
    fridays = [d for i, (d, _) in enumerate(rows) if "2026-04-24" <= d <= "2026-11-20"
               and (i + 1 == len(rows) or dt.date.fromisoformat(rows[i + 1][0]).isocalendar()[1]
                    != dt.date.fromisoformat(d).isocalendar()[1])]
    days = sorted(set(fridays) | set(KEY_DAYS))
    saved = {}
    if os.path.exists(out):
        with open(out, encoding="utf-8") as f:
            saved = json.load(f)
    for day in days:
        i = index[day]
        values = [c for _, c in rows[i + 1 - bars: i + 1]]
        if day not in saved:
            saved[day] = {}
            for name, (lo, hi) in BANDS.items():
                a = post("/api/cycles/CycleExplorer", values,
                         dict(minCycleLength=lo, maxCycleLength=hi, bartelsLimit=0, includeTimeseries="false"))
                saved[day][name] = {k: a.get(k) for k in ("length", "amplitude", "phase", "phase_status", "lasttop",
                                                           "lastlow", "nexttop", "nextlow", "phasingScore")}
            with open(out, "w", encoding="utf-8") as f:
                json.dump(saved, f, indent=1)
        cells = []
        for name in BANDS:
            c = saved[day][name]
            cells.append(f"{c['length']:5.0f}d {c['phase_status'][:18]:18s} lastT {trading_day(rows, i, c['lasttop'])[5:]}"
                         f" lastL {trading_day(rows, i, c['lastlow'])[5:]} nextT {trading_day(rows, i, c['nexttop'])[5:]}"
                         f" nextL {trading_day(rows, i, c['nextlow'])[5:]}")
        print(day, " | ".join(cells), flush=True)


if __name__ == "__main__":
    main()
