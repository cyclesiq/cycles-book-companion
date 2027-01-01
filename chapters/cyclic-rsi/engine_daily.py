"""Walk the consensus engine over every trading day: one call of POST /api/CycleConsensus/calculate per day.

For the question whether the engine's divergence flags (hasBearishDivergence, hasBullishDivergence) and its
cRSI states come before a market turn more often than chance. The route reports both only for the last bar
of the window, so the test needs one call per trading day: S&P 500 and Dow, 1 Oct 2019 to 30 Sep 2026,
about 3,500 calls. Each call analyses a stored dataset up to that day. The datasets are yours: store the FRED
closes of the two markets once in your own account under the names in DATASETS (BOOK_SP500, BOOK_DJIA), with
PUT /api/datasets/{name} (see api-reference/ in this repository) or through the Cycles IQ connector.

On this route `to` is INCLUSIVE (a date alone is the whole UTC day), so the script must pass the day itself:
run it with --inclusive. Until the API release of October 2026 `to` was EXCLUSIVE, and without the flag the
script still passes the following calendar day. The book's results were made with that older convention and
are valid as they are (every row's `last` equals its `day`).

Settings: the engine's defaults (bartelsLimit 10, cycles 15 to 400, CRSI included), that is, the product as it
runs; the yearly cRSI test used a 30 to 400 scan, which is a different choice and is noted in the results.

The key is read from the environment variable CYCLESIQ_API_KEY and never written anywhere. Output:
data/engine_daily.jsonl, one compact line per market and day (no cycle arrays); the script resumes where it
stopped, so it can be re-run after an interruption.

    CYCLESIQ_API_KEY=... python engine_daily.py --inclusive    # all days, 4 requests in flight; `to` = the day itself
    python engine_daily.py --inclusive --workers 2 --limit 50  # a short trial
"""
import argparse, json, os, sys, time, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
import numpy as np
from market_data import load_closes

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, "data", "engine_daily.jsonl")
URL = "https://api.cyclesiq.com/api/CycleConsensus/calculate"
DATASETS = {"SP500": "BOOK_SP500", "DJIA": "BOOK_DJIA"}
START, END = np.datetime64("2019-10-01"), np.datetime64("2026-10-01")
KEEP = ("combinedScore", "bullishConsensus", "bearishConsensus", "bullishCycleCount", "bearishCycleCount",
        "crsiScore", "crsiSignal", "crsiLength", "crsiSourceCycleLength", "hasBearishDivergence", "hasBullishDivergence",
        "breadthFactor")


def call(key, dataset, day, inclusive=False):
    to = day if inclusive else str(np.datetime64(day) + np.timedelta64(1, "D"))   # old API: exclusive end, the day after
    url = URL + "?" + urllib.parse.urlencode({"datasetid": dataset, "to": to})
    req = urllib.request.Request(url, data=b"{}", method="POST",
                                 headers={"X-API-Key": key, "Content-Type": "application/json",
                                          "User-Agent": "cycles-book-companion/1.0"})
    for attempt in range(6):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                j = json.loads(r.read())
            row = {k: j.get(k) for k in KEEP}
            w = j.get("analysedWindow") or {}
            row["last"], row["bars"] = w.get("last"), w.get("bars")
            return row
        except urllib.error.HTTPError as e:
            body = e.read()[:200].decode("utf-8", "replace")
            if e.code in (429, 500, 502, 503, 504) and attempt < 5:
                time.sleep(5 * (attempt + 1))
                continue
            return {"error": f"HTTP {e.code}: {body}"}
        except (urllib.error.URLError, TimeoutError, OSError) as e:
            if attempt < 5:
                time.sleep(5 * (attempt + 1))
                continue
            return {"error": str(e)[:200]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--inclusive", action="store_true", help="API release Oct 2026 and later: `to` is inclusive, pass the day itself")
    args = ap.parse_args()
    key = os.environ.get("CYCLESIQ_API_KEY")
    if not key:
        sys.exit("CYCLESIQ_API_KEY is not set")
    done = set()
    if os.path.exists(OUT):
        for line in open(OUT, encoding="utf-8"):
            try:
                r = json.loads(line)
                if "error" not in r:
                    done.add((r["market"], r["day"]))
            except json.JSONDecodeError:
                pass
    jobs = []
    for market, dataset in DATASETS.items():
        dates, _ = load_closes(market)
        for d in dates[(dates >= START) & (dates < END)]:
            day = str(d)
            if (market, day) not in done:
                jobs.append((market, dataset, day))
    if args.limit:
        jobs = jobs[:args.limit]
    print(f"{len(done)} rows already done, {len(jobs)} to go, {args.workers} in flight", flush=True)
    t0 = time.time()
    n_ok = n_err = 0
    with open(OUT, "a", encoding="utf-8") as f, ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(call, key, ds, day, args.inclusive): (m, day) for m, ds, day in jobs}
        for i, fut in enumerate(as_completed(futs), 1):
            m, day = futs[fut]
            row = {"market": m, "day": day, **fut.result()}
            f.write(json.dumps(row) + "\n")
            f.flush()
            if "error" in row:
                n_err += 1
            else:
                n_ok += 1
                if row.get("last") != day:
                    print(f"  window mismatch {m} {day}: last bar {row.get('last')}", flush=True)
            if i % 100 == 0:
                print(f"  {i}/{len(jobs)} ({n_ok} ok, {n_err} errors), {time.time() - t0:.0f} s", flush=True)
    print(f"done: {n_ok} ok, {n_err} errors, {time.time() - t0:.0f} s", flush=True)


if __name__ == "__main__":
    main()
