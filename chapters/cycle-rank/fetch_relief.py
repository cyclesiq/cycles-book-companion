"""Download the relief of Mount Meru and Kilimanjaro for Figure R2 (and around Mount Everest and K2 for the figure that
was not chosen) and save each as one small grid of heights.

    python fetch_relief.py            # -> data/relief_kilimanjaro.npz, relief_everest.npz, relief_k2.npz (only files that are missing)
    python fetch_relief.py --replace  # overwrite

Source: the Terrain Tiles of the Registry of Open Data on AWS (the former Mapzen terrain tiles,
https://registry.opendata.aws/terrain-tiles/), "terrarium" PNG tiles at zoom 11. In these regions the
tiles are built from NASA's SRTM heights, which are in the public domain. A pixel is about 76 meters
wide near the equator and about 65 meters in the Himalaya. The height in meters is red * 256 + green + blue / 256 - 32768.

Each saved file holds the heights in whole meters (int16) with the longitude of each column and the
latitude of each row, so a figure script needs no network.
"""
import io, math, os, sys, urllib.request

import numpy as np
from PIL import Image

ZOOM = 11
BOXES = {   # west, east, south, north
    "kilimanjaro": (36.52, 37.60, -3.42, -2.92),  # Figure R2: Mount Meru in the west, Kibo and Mawenzi in the east, the plain between
    "everest": (86.80, 87.05, 27.88, 28.08),      # Mount Everest, the South Col and Lhotse
    "k2": (76.38, 76.65, 35.78, 35.98),           # K2
}
URL = "https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"
BASE = os.path.dirname(os.path.abspath(__file__))


def tile_xy(lon, lat, z):
    """Fractional tile numbers of a point (Web Mercator)."""
    n = 2 ** z
    x = (lon + 180.0) / 360.0 * n
    y = (1.0 - math.asinh(math.tan(math.radians(lat))) / math.pi) / 2.0 * n
    return x, y


def lon_of(x, z):
    return x / 2 ** z * 360.0 - 180.0


def lat_of(y, z):
    return math.degrees(math.atan(math.sinh(math.pi * (1 - 2 * y / 2 ** z))))


def fetch(name, west, east, south, north):
    out = os.path.join(BASE, "data", f"relief_{name}.npz")
    if os.path.exists(out) and "--replace" not in sys.argv:
        print("kept", out, "(use --replace)")
        return
    x0, y0 = tile_xy(west, north, ZOOM)
    x1, y1 = tile_xy(east, south, ZOOM)
    txs, tys = range(int(x0), int(x1) + 1), range(int(y0), int(y1) + 1)
    grid = np.zeros((len(tys) * 256, len(txs) * 256), dtype=float)
    for j, ty in enumerate(tys):
        for i, tx in enumerate(txs):
            req = urllib.request.Request(URL.format(z=ZOOM, x=tx, y=ty), headers={"User-Agent": "cycles-book-companion/1.0 (python urllib)"})
            with urllib.request.urlopen(req, timeout=120) as r:
                a = np.asarray(Image.open(io.BytesIO(r.read())).convert("RGB"), dtype=float)
            grid[j * 256:(j + 1) * 256, i * 256:(i + 1) * 256] = a[:, :, 0] * 256 + a[:, :, 1] + a[:, :, 2] / 256 - 32768
            print("tile", ZOOM, tx, ty)
    c0, c1 = int((x0 - txs[0]) * 256), int((x1 - txs[0]) * 256) + 1
    r0, r1 = int((y0 - tys[0]) * 256), int((y1 - tys[0]) * 256) + 1
    h = np.rint(grid[r0:r1, c0:c1]).astype(np.int16)
    lon = np.array([lon_of(txs[0] + (c + 0.5) / 256, ZOOM) for c in range(c0, c1)])
    lat = np.array([lat_of(tys[0] + (r + 0.5) / 256, ZOOM) for r in range(r0, r1)])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    np.savez_compressed(out, height=h, lon=lon, lat=lat,
                        source="Terrain Tiles, Registry of Open Data on AWS (terrarium, zoom 11); SRTM heights, NASA, public domain")
    print("saved", out, h.shape, "heights from", h.min(), "to", h.max(), "m")


if __name__ == "__main__":
    for name, box in BOXES.items():
        fetch(name, *box)
