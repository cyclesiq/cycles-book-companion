"""Small client for the Cycles IQ REST API (https://api.cyclesiq.com/apidocs), used by the fetch scripts of this folder.

The key comes from the environment variable CYCLESIQ_API_KEY and is sent
in the header X-API-Key. It is never written to disk or printed. Standard library only.
"""
import json
import os
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://api.cyclesiq.com/api/cycles/"
UA = "cycles-book-companion/1.0"                 # a plain user agent


def api_key():
    key = os.environ.get("CYCLESIQ_API_KEY", "").strip()
    if key:
        return key
    raise SystemExit("No API key: set CYCLESIQ_API_KEY (a key from the API page of the app).")


def call(route, params, values, key, tries=4):
    """POST the values (a list of numbers) to a route of the cycles API with the given query parameters."""
    url = BASE + route + "?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(url, data=json.dumps([float(v) for v in values]).encode(), method="POST",
                                     headers={"Content-Type": "application/json", "Accept": "application/json",
                                              "X-API-Key": key, "User-Agent": UA})
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(request, timeout=180) as response:
                return json.loads(response.read().decode())
        except (urllib.error.URLError, TimeoutError):
            if attempt == tries - 1:
                raise
            time.sleep(3 * (attempt + 1))
