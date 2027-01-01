"""Small client for the cycles API (https://api.cyclesiq.com/apidocs), used by the scripts of this folder.

The key comes from the environment variable CYCLESIQ_API_KEY and is sent in the header X-API-Key. It is never written to disk or printed. Standard library only.

Nothing in this folder computes a cycle, a score or a phase: every such number is the API's answer.
"""
import csv
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

API = "https://api.cyclesiq.com"
UA = "cycles-book-companion/1.0"                 # a plain user agent
HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
WINDOW = 1200                                    # the book's window, and the newsletter's


def api_key():
    key = os.environ.get("CYCLESIQ_API_KEY", "").strip()
    if key:
        return key
    raise SystemExit("No API key: set CYCLESIQ_API_KEY (a key from the API page of the app).")


def _open(request, tries=4):
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(request, timeout=180) as response:
                return response.read().decode("utf-8")
        except urllib.error.HTTPError as e:
            if e.code < 500 and e.code != 429:
                raise SystemExit(f"{e.code} from {request.full_url.split('?')[0]}: "
                                 f"{e.read().decode('utf-8', 'replace')[:400]}")
            if attempt == tries - 1:
                raise
        except (urllib.error.URLError, TimeoutError):
            if attempt == tries - 1:
                raise
        time.sleep(3 * (attempt + 1))


def get(path, params):
    url = f"{API}{path}?{urllib.parse.urlencode(params)}"
    return _open(urllib.request.Request(url, headers={"X-API-Key": api_key(), "Accept": "application/json",
                                                      "User-Agent": UA}))


def post(path, body, params=None):
    url = API + path + ("?" + urllib.parse.urlencode(params) if params else "")
    return json.loads(_open(urllib.request.Request(url, data=json.dumps(body).encode(), method="POST", headers={
        "X-API-Key": api_key(), "Content-Type": "application/json", "Accept": "application/json",
        "User-Agent": UA})))


def closes(name="SOX"):
    """The saved closes of data/<name>.csv as a sorted list of (date, close). Run fetch_closes.py first."""
    rows = []
    with open(os.path.join(DATA, f"{name}.csv"), encoding="utf-8") as f:
        for r in csv.reader(f):
            if r and r[0][:2] in ("19", "20"):
                rows.append((r[0], float(r[1])))
    rows.sort()
    return rows


def window_as_of(rows, day, bars=WINDOW):
    """The last `bars` closes up to and including `day` (the last trading day on or before it)."""
    upto = [r for r in rows if r[0] <= day]
    return upto[-bars:]
