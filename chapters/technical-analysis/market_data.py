"""Load the FRED daily closes (data/SP500.csv, data/DJIA.csv) as numpy arrays.

FRED leaves the value empty on market holidays; those days are dropped.
"""
import os
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))


def load_closes(series_id, folder="data"):
    path = os.path.join(BASE, folder, series_id + ".csv")
    if not os.path.exists(path):
        raise SystemExit(f"{path} is missing: run  python fetch_fred.py  first.")
    dates, closes = [], []
    with open(path, encoding="utf-8") as f:
        next(f)                                    # header: observation_date,<ID>
        for line in f:
            d, v = line.strip().split(",")
            if v in ("", "."):
                continue
            dates.append(d)
            closes.append(float(v))
    return np.array(dates, dtype="datetime64[D]"), np.array(closes)
