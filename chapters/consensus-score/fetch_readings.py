"""Fetch the three Dow readings of the consensus chapter from the cycles API.

    python fetch_readings.py                  # the Dow through the API's market data (needs that feature)
    python fetch_readings.py --csv dow.csv    # your own daily closes of the Dow (columns: date, close)

The readings, each the Cycle Consensus Score at the last bar of its window, with the API's default
settings (cycle lengths 15 to 400 bars, Bartels limit 10, the cyclic RSI included):

    19 July 2007   window 7 October 2002 to 19 July 2007     (the 2007 top)
    5 March 2009   window 28 February 2003 to 5 March 2009   (the 2009 bottom)
    12 June 2017   window 1 September 2012 to 12 June 2017   (a quiet score in a running trend)

For each reading the script saves data/reading_<date>.json: the API's answer (the score, the two camps,
the voting cycles), the bars of the window and the bars after it, up to the date in AFTER_TO, so that
figures.py can draw what the score saw and what came after.

The key: an API key of your own (app.cyclesiq.com, page "API"), in the environment variable
CYCLESIQ_API_KEY. It is sent in the X-API-Key header and never written to a file.

Market data: the script asks the API for the Dow Jones Industrial Average by the market's id in your
account's market data. Put that id into the environment variable CYCLESIQ_MARKET_DOW (the search route
of the API finds it). Market data by id is a feature of its own that the API grants on request
(MarketDataAccess); without it, give the script your own daily closes with --csv, and it sends them
in the request body instead. The bars are licensed data: the json files stay on your computer and
are not part of the companion repository.
"""
import csv, json, os, sys, urllib.error, urllib.request

API = "https://api.cyclesiq.com"
MARKET_VAR = "CYCLESIQ_MARKET_DOW"
MARKET = os.environ.get(MARKET_VAR, "").strip()   # the id of the Dow in your account's market data
READINGS = {
    # reading date: (first bar of the window, last bar shown after the reading)
    "2007-07-19": ("2002-10-07", "2009-03-31"),
    "2009-03-05": ("2003-02-28", "2014-12-31"),
    "2017-06-12": ("2012-09-01", "2018-01-31"),
}
BASE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(BASE, "data")


def api_key():
    key = os.environ.get("CYCLESIQ_API_KEY")
    if not key:
        raise SystemExit("Set the environment variable CYCLESIQ_API_KEY to your cycles API key.")
    return key


def need_market():
    """The id of the Dow in your account's market data; stops with a clear message if it is not set."""
    if not MARKET:
        raise SystemExit(
            f"Set the environment variable {MARKET_VAR} to the id of the Dow Jones Industrial Average in your "
            "account's market data.\n"
            "The search route of the API (/api/data/SearchSymbols) finds the id. Market data is a feature of "
            "its own.\n"
            "Without it, fetch_readings.py also works on your own daily closes (--csv dow.csv); walk_2007.py "
            "needs the market's id.")
    return MARKET


def post(path, body):
    req = urllib.request.Request(API + path, data=json.dumps(body).encode(), method="POST", headers={
        "X-API-Key": api_key(), "Content-Type": "application/json", "User-Agent": "cycles-book-companion/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=180) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raise SystemExit(f"{e.code} from {path}: {e.read().decode('utf-8', 'replace')[:400]}")


def consensus_market(frm, to):
    """The consensus at the last bar of the window, with the window's bars (date and price)."""
    q = f"/api/CycleConsensus/calculate?datasetid={need_market()}&from={frm}&to={to}&includeTimeseries=true"
    answer = post(q, {})
    bars = [[b["date"], b["price"]] for b in answer.pop("timeSeries")]
    return answer, bars


def day_after(date):
    import datetime as dt
    return (dt.date.fromisoformat(date) + dt.timedelta(days=1)).isoformat()


def from_market():
    for reading, (frm, after_to) in READINGS.items():
        answer, window = consensus_market(frm, reading)
        # The API serves a market's bars with an analysis; the second call is made for the bars after
        # the reading only, and its own score is not used.
        _, after = consensus_market(day_after(reading), after_to)
        save(reading, answer, window, after)


def from_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = [(r["date"][:10], float(r["close"])) for r in csv.DictReader(f) if r.get("close")]
    rows.sort()
    for reading, (frm, after_to) in READINGS.items():
        window = [[d, p] for d, p in rows if frm <= d <= reading]
        after = [[d, p] for d, p in rows if reading < d <= after_to]
        answer = post("/api/CycleConsensus/calculate", {"datapoints": [p for _, p in window]})
        answer.pop("timeSeries", None)
        save(reading, answer, window, after)


def save(reading, answer, window, after):
    os.makedirs(DATA, exist_ok=True)
    path = os.path.join(DATA, f"reading_{reading}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"market": "Dow Jones Industrial Average, daily closes", "reading": reading,
                   "answer": answer, "window": window, "after": after}, f, indent=1)
    print(f"{reading}: score {answer['combinedScore']:+.1f}, bullish {answer['bullishConsensus']}, "
          f"bearish {answer['bearishConsensus']}, {len(window)} bars in the window -> {os.path.relpath(path, BASE)}")


if __name__ == "__main__":
    if "--csv" in sys.argv:
        from_csv(sys.argv[sys.argv.index("--csv") + 1])
    else:
        from_market()
