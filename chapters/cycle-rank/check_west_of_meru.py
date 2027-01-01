"""How does the land run west of the picture in Figure R2? A check on the open heights.

    python fetch_relief.py            # first: the picture's own relief, data/relief_kilimanjaro.npz
    python check_west_of_meru.py      # downloads data/relief_west.npz on the first run (about 2 MB)

Figure R2 ends about 25 kilometers west of Mount Meru, where the outline still stands at about 2,000 m.
The land goes on. This script joins the relief west of the picture (34.60 to 36.52 degrees east, the same
latitudes) to the picture's own relief and prints

- how low the land falls on the way west: the highest water level at which Mount Meru is still joined by
  land to a line further west, inside this band of latitudes,
- the highest ground on that side,
- for comparison, the water level at which Mount Meru is still joined to Kibo (its saddle).

Measured on 19 Nov 2026: joined to Kibo up to 1,374 m (published saddle 1,392 m); on the way west the land
falls to 1,164 m at 36.01 degrees east, about 80 kilometers west of the summit, and the highest ground on
that side, out to 240 kilometers, is 3,648 m, lower than Mount Meru. So the saddle toward Kibo is the
higher of the two low points, and it is the base.
"""
import os

import numpy as np
from scipy import ndimage

import fetch_relief

BASE = os.path.dirname(os.path.abspath(__file__))


def main():
    fetch_relief.fetch("west", 34.60, 36.52, -3.42, -2.92)
    w = np.load(os.path.join(BASE, "data", "relief_west.npz"))
    k = np.load(os.path.join(BASE, "data", "relief_kilimanjaro.npz"))
    n = min(w["height"].shape[0], k["height"].shape[0])
    assert np.allclose(w["lat"][:n], k["lat"][:n], atol=1e-6)
    new = w["lon"] < k["lon"][0] - 1e-9
    h = np.hstack([w["height"][:n][:, new], k["height"][:n]]).astype(float)
    lon, lat = np.concatenate([w["lon"][new], k["lon"]]), k["lat"][:n]
    rows = (lat <= -2.93) & (lat >= -3.41)                  # the rows Figure R2 draws
    h = h[rows]
    meru = np.unravel_index(np.where((lon >= 36.6) & (lon <= 36.95), h, 0).argmax(), h.shape)
    kibo = np.unravel_index(h.argmax(), h.shape)

    def joined_up_to(target):
        lo, hi = 0.0, float(h[meru])
        for _ in range(30):
            mid = (lo + hi) / 2
            lab, _n = ndimage.label(h >= mid)
            if np.any(lab[target] == lab[meru]):
                lo = mid
            else:
                hi = mid
        return lo

    t = np.zeros(h.shape, bool); t[kibo] = True
    print(f"Mount Meru {h[meru]:.0f} m on the grid at {lon[meru[1]]:.2f} east; joined to Kibo up to a water level of {joined_up_to(t):.0f} m")
    for edge in (36.3, 36.0, 35.5, 34.65):
        t = np.zeros(h.shape, bool); t[:, np.abs(lon - edge).argmin()] = True
        print(f"joined to the line at {edge} east up to {joined_up_to(t):.0f} m")
    sky = h.max(axis=0)
    m = lon < lon[meru[1]]
    j = sky[m].argmin()
    km = (lon[meru[1]] - lon[m][j]) * 111.2
    print(f"lowest point of the outline west of the summit: {sky[m][j]:.0f} m at {lon[m][j]:.2f} east, {km:.0f} km west of it")
    print(f"highest ground west of the picture: {h[:, lon < k['lon'][0]].max():.0f} m, out to {(lon[meru[1]] - lon[0]) * 111.2:.0f} km west of the summit")


if __name__ == "__main__":
    main()
