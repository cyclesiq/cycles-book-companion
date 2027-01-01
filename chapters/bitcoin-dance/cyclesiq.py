"""Small client for the Cycles IQ REST API (https://api.cyclesiq.com/apidocs).

The key comes from the environment variable CYCLESIQ_API_KEY and is sent in the
header X-API-Key. It is never written to disk or printed. Every call counts on the
account like a call in the app; results are cached in data/cache/ so a re-run of
the figures does not call the API again.
"""
import hashlib
import json
import os
import urllib.parse
import urllib.request
from pathlib import Path

BASE = "https://api.cyclesiq.com"
CACHE = Path(__file__).resolve().parent / "data" / "cache"
UA = "cycles-book-companion/1.0"


def _key():
    k = os.environ.get("CYCLESIQ_API_KEY")
    if not k:
        raise SystemExit("set CYCLESIQ_API_KEY (an API key from the app's API page)")
    return k


def _call(method, path, params=None, body=None, cache=True):
    q = urllib.parse.urlencode({k: v for k, v in (params or {}).items() if v is not None})
    url = f"{BASE}{path}" + (f"?{q}" if q else "")
    tag = hashlib.sha1((method + url + json.dumps(body or "")).encode()).hexdigest()[:16]
    cfile = CACHE / f"{tag}.json"
    if cache and cfile.exists():
        return json.loads(cfile.read_text())
    data = json.dumps(body).encode() if body is not None else (b"" if method == "POST" else None)
    req = urllib.request.Request(url, data=data, method=method,
                                 headers={"X-API-Key": _key(), "User-Agent": UA,
                                          "Content-Type": "application/json", "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        out = json.loads(r.read().decode())
    if cache:
        CACHE.mkdir(parents=True, exist_ok=True)
        cfile.write_text(json.dumps(out))
    return out


def datasets():
    return _call("GET", "/api/datasets", cache=False)


def bars(name, maxbars=0):
    """All bars of a dataset as a list of (date 'YYYY-MM-DD', close)."""
    out = _call("GET", f"/api/datasets/{name}", {"maxbars": maxbars})
    return [(b["date"][:10], float(b["close"])) for b in out["bars"]]


def store(name, rows):
    """Create or replace a dataset from (date, close) rows. Dates are UTC midnight."""
    import datetime as dt
    body = [{"dateUnix": int(dt.datetime.fromisoformat(d).replace(tzinfo=dt.timezone.utc).timestamp()),
             "close": float(c)} for d, c in rows]
    return _call("PUT", f"/api/datasets/{name}", body=body, cache=False)


def scan(name, start, end, min_len=5, max_len=400, **kw):
    """Cycle Scanner on the window [start, end] of a dataset. Returns the API answer."""
    params = {"datasetid": name, "from": start, "to": end, "minCycleLength": min_len,
              "maxCycleLength": max_len, "useStability": "true", "dominantPeakFinder": "true",
              "sortByStrength": "true"}
    params.update(kw)
    return _call("POST", "/api/cycles/CycleScanner", params)


def dominant(answer, lo=150, hi=260):
    """The strongest peak within [lo, hi] days, with dominantRank 1 preferred."""
    peaks = [p for p in answer.get("peaks", []) if lo <= p["cycleLength"] <= hi]
    if not peaks:
        raise ValueError("no peak in the nominal band")
    ranked = [p for p in peaks if p.get("dominantRank") == 1]
    return ranked[0] if ranked else max(peaks, key=lambda p: p["strength"])
