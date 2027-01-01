"""The Cycle Consensus Score on the chip index (PHLX Semiconductor), day by day, through the cycles API.

    python chips_consensus.py                        # 1 December 2025 to the last close
    python chips_consensus.py 2026-05-01 2026-07-31  # a range; days already saved are kept
    python chips_consensus.py --bars 1150            # the newsletter's window -> data/chips_consensus_1150.json

The newsletter prints a market only while its score is in the critical zone (60 or beyond on either side),
so the days between its articles are in no issue. This script asks the API's consensus route for the score at
the close of every trading day in the range, each time on the last 1,200 closes up to that day (the book's
window; the API's default settings, the cyclic RSI included), and saves the answers in
data/chips_consensus.json. With --bars 1150 it takes the last 1,150 closes instead, the window of the API's
score route for a symbol, which is the one the newsletter's daily scan runs on; on that window the published
readings come back exactly. Saved per day: the score, the stage of the cyclic RSI, and the cycles of the four states
(topping, falling, bottoming, rising) with length, Rank, Stability Score, strength and the two phases.
It computes nothing itself; the engine is the API's.

Needs data/SOX.csv (fetch_closes.py) and the key in CYCLESIQ_API_KEY.
"""
import json
import os
import sys

from cyclesiq import DATA, WINDOW, closes, post

STATES = ("toppingCycles", "fallingCycles", "bottomingCycles", "risingCycles")
KEEP = ("cycleLength", "rank", "stabilityScore", "strength", "amplitude", "contribution", "phase", "avgPhase",
        "avgPhaseStatus", "currentPhaseStatus", "avgPhaseScore", "currentPhaseScore", "minBarNum",
        "minBarNumCurrent")


def reading(rows, i, bars):
    window = [c for _, c in rows[i + 1 - bars: i + 1]]
    a = post("/api/CycleConsensus/calculate", {"datapoints": window})
    rec = {"date": rows[i][0], "close": rows[i][1], "score": a.get("combinedScore"),
           "bullish": a.get("bullishConsensus"), "bearish": a.get("bearishConsensus"),
           "crsi": a.get("crsiSignal"), "crsiScore": a.get("crsiScore"),
           "crsiSourceCycleLength": a.get("crsiSourceCycleLength"), "crsiLength": a.get("crsiLength")}
    for s in STATES:
        rec[s] = [{k: c.get(k) for k in KEEP} for c in a.get(s) or []]
    return rec


def line(rec):
    def camp(*states):
        return ",".join(str(round(c["cycleLength"])) for s in states for c in rec[s]) or "-"
    return (f"{rec['date']}  close {rec['close']:9.2f}  score {rec['score']:+6.0f}  {rec['crsi'] or '':15s} "
            f"T{len(rec['toppingCycles'])}/F{len(rec['fallingCycles'])}/B{len(rec['bottomingCycles'])}"
            f"/R{len(rec['risingCycles'])}  bearish [{camp('toppingCycles', 'fallingCycles')}]  "
            f"bullish [{camp('bottomingCycles', 'risingCycles')}]")


def main():
    args = sys.argv[1:]
    bars = WINDOW
    if "--bars" in args:
        bars = int(args[args.index("--bars") + 1])
        del args[args.index("--bars"): args.index("--bars") + 2]
    out = os.path.join(DATA, "chips_consensus.json" if bars == WINDOW else f"chips_consensus_{bars}.json")
    frm = args[0] if len(args) > 0 else "2025-12-01"
    to = args[1] if len(args) > 1 else "9999"
    rows = closes()
    saved = {}
    if os.path.exists(out):
        with open(out, encoding="utf-8") as f:
            saved = {r["date"]: r for r in json.load(f)}
    for i, (d, _) in enumerate(rows):
        if d < frm or d > to or i + 1 < bars:
            continue
        if d not in saved:
            saved[d] = reading(rows, i, bars)
            with open(out, "w", encoding="utf-8") as f:
                json.dump([saved[k] for k in sorted(saved)], f, indent=1)
        print(line(saved[d]), flush=True)


if __name__ == "__main__":
    main()
