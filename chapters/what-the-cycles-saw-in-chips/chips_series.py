"""The series the figures draw, fetched from the cycles API: single cycles with their projection, and the cyclic RSI.

    python chips_series.py     # -> data/chips_series.json

1. Cycle Explorer, with its time series: for a day and a band of cycle length, the ideal cycle the API finds on
   the last 1,200 closes up to that day, bar by bar, carried forward 130 bars. Saved with the API's own dates of
   the last and the next top and low. Figure SX2 uses the three cycles as of 8 June 2026; figure SX4 uses the
   80-day cycle as of a day shortly after each turn of the index.
2. The cyclic RSI with its bands (route DSP/CRSI) on the last 1,150 closes up to 20 November 2026, with the
   length the consensus score passes for the 79-day cycle (39), so that the line crosses its band on the days
   the published readings name. No figure of the printed chapter draws it; its numbers are on the method page.

Nothing is computed here; the projected bars get dates on the index's own trading calendar (weekdays beyond the
saved closes).

Needs data/SOX.csv (fetch_closes.py) and the key in CYCLESIQ_API_KEY.
"""
import json
import os

from chips_cycles import BANDS, trading_day
from cyclesiq import DATA, WINDOW, closes, post

FORWARD = 130
EXPLORE = [("2026-06-08", "80"), ("2026-06-08", "120"), ("2026-06-08", "185"),
           ("2026-04-07", "80"), ("2026-06-26", "80"), ("2026-07-31", "80"), ("2026-09-14", "80"),
           ("2026-10-09", "80"), ("2026-11-20", "80")]
CRSI_DAY, CRSI_BARS, CRSI_LENGTH = "2026-11-20", 1150, 39


def main():
    rows = closes()
    index = {d: i for i, (d, _) in enumerate(rows)}
    out = {"explorer": [], "crsi": {}}
    for day, band in EXPLORE:
        i = index[day]
        values = [c for _, c in rows[i + 1 - WINDOW: i + 1]]
        lo, hi = BANDS[band]
        a = post("/api/cycles/CycleExplorer", values,
                 dict(minCycleLength=lo, maxCycleLength=hi, bartelsLimit=0, plotForward=FORWARD,
                      includeTimeseries="true"))
        cyc = [b.get("dominantCycle") for b in a["timeSeries"]]
        first = i + 1 - WINDOW
        dates = [trading_day(rows, first, k).rstrip("*") for k in range(len(cyc))]
        rec = {"day": day, "band": band, "length": a["length"], "phase_status": a["phase_status"],
               "turns": {k: trading_day(rows, i, a[k]).rstrip("*") for k in ("lasttop", "lastlow", "nexttop", "nextlow")},
               "dates": dates[-(FORWARD + 260):], "cycle": cyc[-(FORWARD + 260):]}
        out["explorer"].append(rec)
        print(day, band, f"{a['length']:.0f} days", a["phase_status"], rec["turns"])
    i = index[CRSI_DAY]
    win = rows[i + 1 - CRSI_BARS: i + 1]
    a = post("/api/DSP/CRSI", [c for _, c in win], dict(length=CRSI_LENGTH))
    keep = [k for k, (d, _) in enumerate(win) if d >= "2026-03-01"]
    out["crsi"] = {"length": CRSI_LENGTH, "dates": [win[k][0] for k in keep],
                   "crsi": [a["crsi"][k] for k in keep], "ub": [a["ub"][k] for k in keep],
                   "lb": [a["lb"][k] for k in keep]}
    print("cyclic RSI:", len(keep), "days from", win[keep[0]][0])
    with open(os.path.join(DATA, "chips_series.json"), "w", encoding="utf-8") as f:
        json.dump(out, f)


if __name__ == "__main__":
    main()
