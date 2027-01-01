"""The composite of the five cycles behind the reading of 8 June 2026, as the newsletter's chart of that day drew it.

    python chips_composite.py        # -> data/chips_composite.json

The newsletter's chart of the day adds up the cycles of the camp that makes the reading: on 8 June 2026 the five
cycles of the bearish camp of the chip index. This script takes their lengths from the saved consensus answers
(data/chips_consensus_1150.json, written by chips_consensus.py --bars 1150), sends the same 1,150 closes up to
8 June to the composite route of the cycles API and saves the answer: the composite over the analysed bars and
160 bars ahead, with its turning points, and each cycle's own wave. The dates of the bars ahead are trading days
counted on from the scan (the real calendar where it is known, weekdays after that).

Nothing is computed here: the scan, the waves and their sum are the API's answer.
"""
import datetime as dt
import json
import os

from cyclesiq import DATA, closes, post, window_as_of

DAY = "2026-06-08"
BARS = 1150
AHEAD = 160


def camp_lengths(day):
    with open(os.path.join(DATA, "chips_consensus_1150.json"), encoding="utf-8") as f:
        saved = json.load(f)
    rec = saved[day] if isinstance(saved, dict) else next(r for r in saved if r.get("date") == day)
    cycles = rec.get("toppingCycles", []) + rec.get("fallingCycles", [])
    return sorted(round(c["cycleLength"]) for c in cycles)


def dates_ahead(rows, day, n):
    """The n trading days after `day`: from the saved closes where they exist, weekdays after that."""
    known = [r[0] for r in rows if r[0] > day]
    out = known[:n]
    d = dt.date.fromisoformat(out[-1] if out else day)
    while len(out) < n:
        d += dt.timedelta(days=1)
        if d.weekday() < 5:
            out.append(d.isoformat())
    return out


if __name__ == "__main__":
    rows = closes()
    window = window_as_of(rows, DAY, BARS)
    lengths = camp_lengths(DAY)
    answer = post("/api/cycles/composite", [c for _, c in window],
                  {"cycles": ",".join(str(x) for x in lengths), "ahead": AHEAD, "bartelsLimit": 0,
                   "minCycleLength": 15, "includeWaves": "true"})
    answer["asOf"] = window[-1][0]
    answer["dates"] = [d for d, _ in window] + dates_ahead(rows, window[-1][0], AHEAD)
    with open(os.path.join(DATA, "chips_composite.json"), "w", encoding="utf-8") as f:
        json.dump(answer, f)
    print("cycles", lengths, "| keys", sorted(answer))
    for t in answer.get("turningPoints", []):
        k = t.get("barsFromLast")
        if k is not None and k >= -60:
            print(t, answer["dates"][len(window) - 1 + k] if len(window) - 1 + k < len(answer["dates"]) else "")
