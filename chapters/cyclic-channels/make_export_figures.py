"""Figure CH4 of the chapter (file channels-f7) from the author's two Cycles IQ exports of the Nasdaq 100
(11 Nov 2026): the dynamic cyclic channels with their stripes, and the stripes alone. The exports and their
calibration file are not in this repository, so the script stops with a message here; it is the record of how the
figure was made. The application's own axis labels print far
too small at the book's width, so this script cuts the chart areas out of the exports (in exports/), removes the
application's gridlines, and sets its own axes and labels at printed size (8 pt, IBM Plex Sans) on the book
canvas. It draws the small arrows again, larger, with the same tips (the author's own marks, set by hand; not signals), and makes only the
light stripes on price twice as strong (AREA_GAIN; 1.0 keeps them as exported). Nothing else in the charts is
changed. The figure is the author's export, cut and labeled by script; it is not drawn by script.

Run from this folder: python make_export_figures.py   (needs the two exports and exports/calibration.json from
calibrate_exports.py, all three in exports/)
Writes ../figures/print/channels-f7_nasdaq100-channels-and-stripes.png, 5.4 x 5.0 inches at 300 dpi: the price
with the channels above, the stripes alone in the middle, the oscillator once below, on one time axis.
The book uses this one figure. python make_export_figures.py --variants also writes two single variants
(each 3.2 inches), which are not in the book, into exports/.
"""
import json, os, sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).parent
EXP = HERE / "exports"
sys.path.insert(0, str(HERE))
os.environ.setdefault("CHART_THEME", "print")
from theme import WIDTH, DPI, FS, INK, INK2, MUTED, GRID, AXIS, RED, GREEN  # noqa: E402
import matplotlib  # noqa: E402
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager as fm  # noqa: E402

for f in ("plex1.ttf", "plex2.ttf"):
    fm.fontManager.addfont(str(HERE / "fonts" / f))
plt.rcParams.update({"font.family": "IBM Plex Sans", "font.size": FS["base"], "text.color": INK2,
                     "axes.unicode_minus": False})

if not (EXP / "calibration.json").exists():
    raise SystemExit("exports/calibration.json is missing. This script needs the author's two Cycles IQ exports of the "
                     "Nasdaq 100 and their calibration file in exports/. They are not in the companion repository, "
                     "so Figure CH4 cannot be redrawn from it. The synthetic figures come from make_figures.py.")
CAL = json.loads((EXP / "calibration.json").read_text(encoding="utf-8"))
GRIDLINE = {(125, 125, 125, 51), (125, 125, 125, 92), (122, 122, 122, 25)}   # the application's gridlines and their crossings
PRICE_ROWS = (20, 652)                                        # the price pane in the export
OSC_ROWS = (657, 800)                                         # the oscillator pane
OSC_LINES = {"80": 709, "-70": 766}                          # rows of the two thresholds the application drew
PLOT_RIGHT = 1540                                             # the chart area ends here; the labels follow
PRICE_TICKS = [12000, 16000, 20000, 24000, 28000, 32000]
AREA_GAIN = 2.0                                               # the light areas twice as strong as on screen


def load(name):
    """The export as an array, the application's gridlines made transparent. Transparent pixels are
    set to white, so that resampling blends the edges of every line toward the paper, not toward black."""
    a = np.array(Image.open(EXP / CAL[name]["file"]).convert("RGBA"))
    for g in GRIDLINE:
        a[(a == np.array(g, dtype=np.uint8)).all(axis=2)] = 0
    DARK_FOUND[name], DARK_ERASED[name] = take_dark(a)        # before the gain, on the export's own opacities
    a[a[:, :, 3] == 0] = (255, 255, 255, 0)
    for mask, color in DARK_ERASED[name]:                     # where a dark stripe was, edges fade toward its colour,
        rgb = [int(round(255 * v)) for v in matplotlib.colors.to_rgb(color)]   # not toward white (no halo over the stroke)
        a[PRICE_ROWS[0]:PRICE_ROWS[1]][mask] = (*rgb, 0)
    # the light areas on price (pale red and pale green, drawn at a quarter opacity) almost vanish on paper;
    # AREA_GAIN makes only them stronger, nothing else (1.0 keeps the export as it is)
    r0, r1 = PRICE_ROWS; pane = a[r0:r1]
    for rgb in ((255, 92, 112), (48, 207, 137)):
        m = (np.abs(pane[:, :, :3].astype(int) - np.array(rgb)).max(axis=2) <= 4) & (pane[:, :, 3] > 0) & (pane[:, :, 3] <= 127)
        pane[:, :, 3][m] = np.minimum(pane[:, :, 3][m].astype(int) * AREA_GAIN, 170).astype(np.uint8)
    if name == "channels":
        emphasize_channels(a)
    return a


# The channel lines of the upper pane are thin pastel lines in the export (a violet, a teal and an amber one) and
# were hard to see in print. They stay where the application drew them; each gets a darker shade of its own color, full
# opacity and one pixel more above and below. The price line, the stripes and the arrows are not touched.
CHANNEL_LINES = {(192, 144, 232): (104, 62, 158), (72, 208, 160): (14, 124, 92), (240, 176, 64): (170, 108, 8)}


def emphasize_channels(a):
    r0, r1 = PRICE_ROWS
    pane = a[r0:r1]
    rgbi = pane[:, :, :3].astype(int)
    blue = (np.abs(rgbi - np.array(PRICE_BLUE)).max(axis=2) <= 60) & (pane[:, :, 3] >= 128)
    for light, dark in CHANNEL_LINES.items():
        m = (np.abs(rgbi - np.array(light)).max(axis=2) <= 14) & (pane[:, :, 3] >= 48)
        thick = m.copy()
        thick[1:] |= m[:-1]
        thick[:-1] |= m[1:]
        thick &= ~blue
        pane[thick] = (*dark, 255)


# The dark stripes are the stripes' own pink and green drawn fully opaque, short and about one point
# thick in print, so on paper they hardly differ from the light ones. They are taken out of the
# export and drawn again, at the same place, in the book's dark red and dark green and three times as thick, under
# the price line. The light stripes stay as they are (with AREA_GAIN).
DARK = {(255, 92, 112): RED, (48, 207, 139): GREEN}
DARK_LW = 3.2                                                  # points
DASH_GAP = 4                                                   # columns of the export
FOOT = 8                                                       # half the stroke's footprint, in pixels of the export
PRICE_BLUE = (31, 119, 180)                                    # the application's price line
DARK_FOUND = {}
DARK_ERASED = {}


def take_dark(a):
    """Find the dark stripes in the raw price pane (before AREA_GAIN), erase them with their soft edges, and return
    (columns, centre rows, colour) per dash. The application draws the stripes as a dash-dot line; gaps of up to
    DASH_GAP columns inside one dark stripe are closed, so each dark stripe is drawn as one stroke."""
    r0, r1 = PRICE_ROWS; pane = a[r0:r1]; found = []; erased = []
    for rgb, color in DARK.items():
        hue = np.abs(pane[:, :, :3].astype(int) - np.array(rgb)).max(axis=2) <= 6
        core = hue & (pane[:, :, 3] >= 200)
        near = core.copy()
        for _ in range(2):                                     # two pixels around the core
            g = near.copy()
            g[1:] |= near[:-1]; g[:-1] |= near[1:]; g[:, 1:] |= near[:, :-1]; g[:, :-1] |= near[:, 1:]
            near = g
        edge = near & hue & (pane[:, :, 3] >= 80)              # the core's soft edge, not the light stripes (alpha 64)
        cols = np.nonzero(core.any(axis=0))[0]
        dashes = []
        for c in cols:
            if dashes and c - dashes[-1][-1] <= DASH_GAP: dashes[-1].append(c)
            else: dashes.append([c])
        for d in dashes:
            rows = [r0 + float(np.mean(np.nonzero(core[:, c])[0])) for c in d]
            found.append((d, rows, color))
        pane[core | edge] = (255, 255, 255, 0)
        erased.append((core | edge, color))
    return found, erased


ARROWS = {(230, 80, 80): "down", (50, 205, 50): "up"}   # the author's hand-set arrows: red above a top, green below a low


def take_arrows(a):
    """Find the small arrows (the author's marks), erase them, and return (column, tip row, colour, direction) for each,
    so that the same arrows can be drawn again at a size that can be seen in print. Nothing else is touched."""
    found = []
    for rgb, way in ARROWS.items():
        mask = (np.abs(a[:, :, :3].astype(int) - np.array(rgb)).max(axis=2) <= 3) & (a[:, :, 3] > 0)
        seen = np.zeros_like(mask)
        for y0, x0 in zip(*np.nonzero(mask)):
            if seen[y0, x0]: continue
            stack, pix = [(y0, x0)], []
            seen[y0, x0] = True
            while stack:
                y, x = stack.pop(); pix.append((y, x))
                for dy in (-1, 0, 1):
                    for dx in (-1, 0, 1):
                        yy, xx = y + dy, x + dx
                        if 0 <= yy < mask.shape[0] and 0 <= xx < mask.shape[1] and mask[yy, xx] and not seen[yy, xx]:
                            seen[yy, xx] = True; stack.append((yy, xx))
            if len(pix) < 40: continue                      # an arrow has about 100 pixels; anything small is not one
            ys, xs = zip(*pix)
            for y, x in pix: a[y, x] = (255, 255, 255, 0)
            tip = max(ys) if way == "down" else min(ys)
            found.append(((min(xs) + max(xs)) / 2, tip, tuple(c / 255 for c in rgb), way))
    return found


# one time axis for both: the channels export's pixel columns; the areas export sits about 24 px to the right
OFF = float(np.mean([CAL["areas"]["ticks"][k] - CAL["channels"]["ticks"][k] for k in CAL["channels"]["ticks"]]))
X0 = 13                                   # the first bar of the channels export
X1 = int(PLOT_RIGHT - OFF)                # the end of the areas export's chart, in the channels export's columns
COLS = {"channels": (X0, X1), "areas": (int(round(X0 + OFF)), int(round(X0 + OFF)) + (X1 - X0))}
TICKS = CAL["channels"]["ticks"]


def price_of(name, row):
    c = CAL[name]
    return c["price_top"] - (row - 33) * c["price_step_per_px"]


def draw_price(ax, name, arr, tag=None):
    c0, c1 = COLS[name]; r0, r1 = PRICE_ROWS
    arr = arr.copy(); arrows = take_arrows(arr)
    for cols, rows, color in DARK_FOUND[name]:
        if not (c0 <= cols[0] and cols[-1] < c1): continue
        xs = [c - c0 + X0 for c in cols]; ys = [price_of(name, r) for r in rows]
        if len(xs) == 1: xs, ys = [xs[0] - 0.5, xs[0] + 0.5], ys * 2
        ax.plot(xs, ys, color=color, lw=DARK_LW, solid_capstyle="round", zorder=0.9)
        # the export's pale anti-aliasing (of the price line and the thin channel lines) was baked against white
        # paper and would show as light flecks on the dark stroke; inside the stroke's footprint only the price
        # line's solid blue stays, everything else there is cleared
        rgb = [int(round(255 * v)) for v in matplotlib.colors.to_rgb(color)]
        for c in range(cols[0] - FOOT, cols[-1] + FOOT + 1):
            r = int(round(rows[min(range(len(cols)), key=lambda i: abs(cols[i] - c))]))
            box = arr[r - FOOT:r + FOOT + 1, c]
            core = (np.abs(box[:, :3].astype(int) - np.array(PRICE_BLUE)).max(axis=1) <= 60) & (box[:, 3] >= 128)
            box[~core & (box[:, 3] > 0)] = (*rgb, 0)
    ax.imshow(arr[r0:r1, c0:c1], extent=(X0 - 0.5, X1 - 0.5, price_of(name, r1 - 0.5), price_of(name, r0 - 0.5)),
              aspect="auto", interpolation="bilinear", zorder=1)   # lanczos overshoots into light flecks on the dark strokes
    for col, tip, rgb, way in arrows:
        if not (c0 <= col < c1 and r0 <= tip < r1): continue
        ax.annotate("", xy=(col - c0 + X0, price_of(name, tip)), xytext=(0, 8 if way == "down" else -8),
                    textcoords="offset points", zorder=2, annotation_clip=False,
                    arrowprops=dict(arrowstyle="-|>,head_length=0.45,head_width=0.26", color=rgb, lw=1.3, shrinkA=0, shrinkB=0))
    lo, hi = price_of(name, r1 - 0.5), price_of(name, r0 - 0.5)
    ax.set_ylim(lo - 0.06 * (hi - lo), hi + 0.03 * (hi - lo))       # a little room for the arrows at the edges
    ax.set_yticks(PRICE_TICKS); ax.set_yticklabels([f"{p:,}" for p in PRICE_TICKS])
    style(ax)
    if tag:
        ax.text(0.012, 0.965, tag, transform=ax.transAxes, ha="left", va="top", fontsize=FS["label"], color=INK, zorder=3,
                bbox=dict(boxstyle="square,pad=0.15", fc="white", ec="none"))


def draw_osc(ax, name, arr):
    c0, c1 = COLS[name]; r0, r1 = OSC_ROWS
    ax.imshow(arr[r0:r1, c0:c1], extent=(X0 - 0.5, X1 - 0.5, r1 - 0.5, r0 - 0.5), aspect="auto", interpolation="lanczos", zorder=1)
    ax.set_ylim(r1 - 0.5, r0 - 0.5)
    ax.set_yticks(list(OSC_LINES.values())); ax.set_yticklabels(list(OSC_LINES))
    style(ax, ygrid=False)


def style(ax, ygrid=True):
    ax.set_xlim(X0 - 0.5, X1 - 0.5)
    years = {k: v for k, v in TICKS.items() if k.endswith("-01") and X0 <= v <= X1}
    quarters = [v for k, v in TICKS.items() if not k.endswith("-01") and X0 <= v <= X1]
    ax.set_xticks(list(years.values())); ax.set_xticklabels([k[:4] for k in years])
    ax.set_xticks(quarters, minor=True)
    ax.yaxis.tick_right()
    ax.tick_params(axis="both", labelsize=FS["tick"], colors=INK2, length=3, width=0.6)
    ax.tick_params(axis="x", which="minor", length=2, width=0.5, color=AXIS)
    ax.tick_params(axis="both", which="major", color=AXIS)
    ax.grid(axis="x", which="major", color=GRID, lw=0.6, zorder=0.5)
    if ygrid: ax.grid(axis="y", color=GRID, lw=0.6, zorder=0.5)
    ax.set_axisbelow(True)
    for s in ("left", "top"): ax.spines[s].set_visible(False)
    for s in ("right", "bottom"): ax.spines[s].set_color(AXIS); ax.spines[s].set_linewidth(0.6)


def figure(height, panes):
    """panes: list of (kind, name, tag, relative height); stacked on one time axis."""
    fig = plt.figure(figsize=(WIDTH, height), dpi=DPI, facecolor="white")
    left, right, top, bottom, gap = 0.10, 0.50, 0.06, 0.26, 0.08          # inches
    hs = [p[3] for p in panes]; avail = height - top - bottom - gap * (len(panes) - 1)
    y = height - top; axes = []
    for (kind, name, tag, h) in panes:
        hh = avail * h / sum(hs)
        ax = fig.add_axes([left / WIDTH, (y - hh) / height, (WIDTH - left - right) / WIDTH, hh / height])
        arr = load(name)
        draw_price(ax, name, arr, tag) if kind == "price" else draw_osc(ax, name, arr)
        axes.append(ax); y -= hh + gap
    for ax in axes[:-1]: ax.tick_params(axis="x", labelbottom=False)
    return fig


PRICE_H, OSC_H = PRICE_ROWS[1] - PRICE_ROWS[0], OSC_ROWS[1] - OSC_ROWS[0]
PRINT = HERE.parent / "figures" / "print"
OUT = {   # the book figure
    PRINT / "channels-f7_nasdaq100-channels-and-stripes.png":
        (5.0, [("price", "channels", "With the channels", PRICE_H), ("price", "areas", "The stripes alone", PRICE_H), ("osc", "areas", None, OSC_H * 1.5)]),
}
VARIANTS = {   # two single variants, not in the book
    EXP / "channels-export_nasdaq100_channels.png": (3.2, [("price", "channels", None, PRICE_H), ("osc", "channels", None, OSC_H * 1.5)]),
    EXP / "channels-export_nasdaq100_areas.png": (3.2, [("price", "areas", None, PRICE_H), ("osc", "areas", None, OSC_H * 1.5)]),
}
if __name__ == "__main__":
    print(f"time offset of the areas export: {OFF:.2f} px; window columns {COLS}")
    todo = dict(OUT, **VARIANTS) if "--variants" in sys.argv else OUT
    for path, (h, panes) in todo.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        fig = figure(h, panes); fig.savefig(path, dpi=DPI, facecolor="white"); plt.close(fig)
        w, hh = Image.open(path).size; print(f"written {path.relative_to(HERE.parent)}: {w} x {hh} px = {w / DPI:.2f} x {hh / DPI:.2f} in")
