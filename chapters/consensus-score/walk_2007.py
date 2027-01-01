"""Walk the Cycle Consensus Score of the Dow day by day from 19 July 2007 to the end of 2007.

    python walk_2007.py           # needs data/reading_2007-07-19.json (run fetch_readings.py first) and an API key
    python walk_2007.py --fixed   # the same walk on a window that starts on 7 October 2002 and grows (a check)

The chapter tells the reading of 19 July 2007 (score -80) and the all-time high of 9 October 2007. This
script asks the cycles API for the score on every trading day in between and after, up to 31 December
2007, each on the last 1,204 closes up to that day (the window of the July reading), with the API's
default settings. It saves data/walk_2007.json: one row per day with the score, the two camps, the
cycle counts, the cyclic RSI's state and the voting cycles. figures.py draws the path of the score
into the figure "After the vote" (cs-c8, Figure CS6 in the book). The closes come from the saved
reading (licensed data, not in the repository).

The key: CYCLESIQ_API_KEY in the environment, never in a file. The market: the id of the Dow in your
account's market data, in the environment variable CYCLESIQ_MARKET_DOW (see fetch_readings.py). This
walk asks the API by that id on every day, so it has no mode for your own closes.
"""
import json, os, sys, time

from fetch_readings import post, MARKET, DATA, BASE, need_market

START, END = "2007-07-19", "2007-12-31"
BARS = 1204
FIXED = "--fixed" in sys.argv          # the window of the July reading, growing day by day, instead of the last 1,204 closes


def walk():
    need_market()                          # stops with a clear message if CYCLESIQ_MARKET_DOW is not set
    with open(os.path.join(DATA, "reading_2007-07-19.json"), encoding="utf-8") as f:
        d = json.load(f)
    closes = dict(d["window"] + d["after"])
    days = [x for x in sorted(closes) if START <= x <= END]
    rows = []
    for i, day in enumerate(days):
        window = "from=2002-10-07" if FIXED else f"maxbars={BARS}"
        q = f"/api/CycleConsensus/calculate?datasetid={MARKET}&to={day}&{window}&includeTimeseries={'true' if i == 0 else 'false'}"
        a = post(q, {})
        ts = a.pop("timeSeries", None)
        if ts:
            print(f"window of the first call: {len(ts)} bars, {ts[0]['date'][:10]} to {ts[-1]['date'][:10]}")
        cycles = {camp: sorted(c["cycleLength"] for c in a.get(camp + "Cycles") or [])
                  for camp in ("topping", "falling", "bottoming", "rising")}
        rows.append({"date": day, "close": closes[day], "score": a["combinedScore"],
                     "bullish": a["bullishConsensus"], "bearish": a["bearishConsensus"],
                     "bullishCount": a["bullishCycleCount"], "bearishCount": a["bearishCycleCount"],
                     "crsiScore": a["crsiScore"], "crsiSignal": a["crsiSignal"], "cycles": cycles})
        print(f"{day}  close {closes[day]:>9,.0f}  score {a['combinedScore']:+6.1f}  bull {a['bullishConsensus']:5.2f} "
              f"({a['bullishCycleCount']})  bear {a['bearishConsensus']:5.2f} ({a['bearishCycleCount']})  crsi {a['crsiSignal']}")
        time.sleep(0.2)
    path = os.path.join(DATA, "walk_2007_fixed.json" if FIXED else "walk_2007.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"market": "Dow Jones Industrial Average, daily closes",
                   "window": "from 7 October 2002, growing" if FIXED else f"the last {BARS} closes up to each day",
                   "settings": "the API's defaults (cycle lengths 15 to 400, Bartels limit 10, the cyclic RSI on)",
                   "rows": rows}, f, indent=1)
    print("wrote", os.path.relpath(path, BASE), len(rows), "days")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    walk()
