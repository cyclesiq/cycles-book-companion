"""Calibrate the two Cycles IQ exports (Nasdaq 100, 11 Nov 2026) against Nasdaq 100 daily closes.

Run: python calibrate_exports.py <folder>   (the folder holds DJI_full.csv, the US trading calendar,
and NDX.csv, Nasdaq 100 closes; both with the columns date,close; you supply both files, the price
data is not redistributed here). Reads the two exports
from exports/ and writes exports/calibration.json, which make_export_figures.py reads. The exports
are not in the companion repository, so the script stops with a message there; it is the record of
how the calibration was made.

y: the application's price gridlines (every 50 px from y=33) carry known labels, so price(y) is linear.
x: the chart is bar-based, so x = a + s * (trading-day index); a and s are fitted to the blue price line
on the bars from 2 Jan 2024 to the last close in the file. The fit also names the index: the line
matches the Nasdaq 100 closes to within about 10 to 20 index points on average.
"""
import csv, json, sys
from datetime import date
from pathlib import Path
from PIL import Image
import numpy as np

IMG = Path(__file__).parent / "exports"
if len(sys.argv) < 2 or not IMG.is_dir():
    raise SystemExit("Run: python calibrate_exports.py <folder with DJI_full.csv and NDX.csv>. The script also needs the "
                     "author's two Cycles IQ exports in exports/, which are not in the companion repository.")
P = Path(sys.argv[1])
cal = [date.fromisoformat(r["date"]) for r in csv.DictReader(open(P / "DJI_full.csv"))]
cal += [d for d in (date(2026, 11, 9), date(2026, 11, 10), date(2026, 11, 11)) if d > cal[-1]]
idx = {d: i for i, d in enumerate(cal)}
ndx = {date.fromisoformat(r["date"]): float(r["close"]) for r in csv.DictReader(open(P / "NDX.csv"))}

EXPORTS = {  # file, the top two price labels the application printed
    "channels": ("cycles-iq-export_nasdaq100-channels_2026-11-11_raw.png", 32377.77, 30517.02),
    "areas": ("cycles-iq-export_nasdaq100-areas_2026-11-11_raw.png", 32374.02, 30524.30),
}
BLUE = {(31, 119, 180), (30, 118, 181), (32, 120, 179)}
OUT = {}

for name, (f, top, second) in EXPORTS.items():
    im = Image.open(IMG / f).convert("RGBA"); px = im.load()
    step = (top - second) / 50.0
    price = lambda y: top - (y - 33) * step
    cols = {}
    for x in range(12, 1540):
        ys = [y for y in range(20, 660) if px[x, y][:3] in BLUE and px[x, y][3] >= 127]
        if ys: cols[x] = (price(max(ys)), price(min(ys)))  # the line's low and high in this column
    xs = np.array(sorted(cols))
    best = None
    for s in np.arange(1.0, 2.0, 0.0005):
        for last in (date(2026, 11, 6), date(2026, 11, 9), date(2026, 11, 10), date(2026, 11, 11)):
            a = xs.max() - s * idx[last]
            err = []
            for d, c in ndx.items():
                x = int(round(a + s * idx[d]))
                if x in cols:
                    lo, hi = cols[x]
                    err.append(0 if lo <= c <= hi else min(abs(c - lo), abs(c - hi)))
            e = float(np.mean(err)) if len(err) > 500 else 1e9
            if best is None or e < best[0]: best = (e, s, last, a, len(err))
    e, s, last, a, n = best
    first_i = (xs.min() - a) / s
    ticks = {}
    for y in range(2022, 2027):
        for m in (1, 4, 7, 10):
            d = next((c for c in cal if c >= date(y, m, 1)), None)
            if d and d <= last: ticks[f"{y}-{m:02d}"] = round(a + s * idx[d], 2)
    OUT[name] = dict(file=f, a=round(a, 3), px_per_bar=round(s, 5), first_bar=str(cal[int(round(first_i))]), last_bar=str(last),
                     last_bar_x=int(xs.max()), price_top=top, price_step_per_px=round(step, 5), mean_miss_points=round(e, 1),
                     bars_compared=n, ticks=ticks)
    print(f"{name}: mean miss {e:.1f} points on {n} bars; {s:.4f} px per bar; bars {OUT[name]['first_bar']} to {last}")

(IMG / "calibration.json").write_text(json.dumps(OUT, indent=1), encoding="utf-8")
print("written calibration.json")
