"""The two figures of the section "Three rules on one evening" in "My recommendations", at the size they print.

    python figures.py   -> ../figures/print/fig-rec-01_gdx-spectra.png   5.4 x 3.2 in (the two spectra side by side)
                           ../figures/print/fig-rec-02_gdx-cycle.png     5.4 x 5.0 in (the price, the 341-day cycle below)

Nothing of the book's methods is computed here. The spectra, the peaks with their Rank and the length and phase
of the 341-day cycle are the cycles API's answers of the Cycle Scanner route for the gold miners ETF (GDX) as
of the close of 8 March 2024, saved in data/gdx_scan_2024-03-08.json (see README.md for the call). The wave in
figure 2 is a plain sine through the scanner's length and phase, drawn only as far as the next projected top.
The closes are in data/gdx_closes_2023-10_2024-10.csv. Neither file is in the companion repository: you supply
both (README.md says what each holds), and the script stops with a message until they are there.

Book size: the canvas is the text width of the page, 5.4 inches; 300 dpi; the fonts are the printed sizes
(ticks and annotations 8 pt, nothing below 7.5 pt). Color on white, checked in grayscale.
"""
import csv
import json
import math
import os
from datetime import datetime

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm

from theme import BG, INK, INK2, MUTED, GRID, AXIS, AMBER, BLUE, AMBERT, SPAN, OUT_DIR

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(BASE, OUT_DIR))
os.makedirs(OUT, exist_ok=True)
for f in ("plex1.ttf", "plex2.ttf"):
    fm.fontManager.addfont(os.path.join(BASE, "fonts", f))
plt.rcParams.update({
    "font.family": "IBM Plex Sans", "font.size": 8, "text.color": INK2,
    "axes.facecolor": BG, "figure.facecolor": BG, "savefig.facecolor": BG,
    "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.5, "axes.axisbelow": True,
    "xtick.major.size": 0, "ytick.major.size": 0, "xtick.major.pad": 2, "ytick.major.pad": 2,
    "axes.titlesize": 9, "axes.titlecolor": INK, "axes.labelsize": 8,
})
WIDTH, SINGLE, WITH_PANEL, DPI = 5.4, 3.2, 5.0, 300
BOX = dict(facecolor=BG, edgecolor="none", pad=0.8)
LEADER = dict(arrowstyle="-", color=MUTED, lw=0.5, shrinkA=0, shrinkB=3)
LAST_CLOSE = "2024-03-08"          # the last close before the show of Monday, 11 March 2024

for _name in ("gdx_scan_2024-03-08.json", "gdx_closes_2023-10_2024-10.csv"):
    if not os.path.exists(os.path.join(BASE, "data", _name)):
        raise SystemExit(f"data/{_name} is missing. The data files are not in the companion repository; "
                         "README.md says what each one holds and how to make it.")
SCAN = json.load(open(os.path.join(BASE, "data", "gdx_scan_2024-03-08.json"), encoding="utf-8"))
with open(os.path.join(BASE, "data", "gdx_closes_2023-10_2024-10.csv"), encoding="utf-8") as f:
    ROWS = [(r[0], float(r[1])) for r in csv.reader(f) if r and r[0][:1].isdigit()]
D, C = [r[0] for r in ROWS], [r[1] for r in ROWS]


def day(s, year=True):
    t = datetime.strptime(s, "%Y-%m-%d")
    return f"{t.day} {t:%b}" + (f" {t.year}" if year else "")


def save(fig, name):
    path = os.path.join(OUT, name)
    fig.savefig(path, dpi=DPI)
    plt.close(fig)
    print("wrote", path)


def spectrum(ax, s, title):
    xs = [s["cycleStart"] + k for k in range(len(s["spectrum"]))]
    keep = [(x, v) for x, v in zip(xs, s["spectrum"]) if 30 <= x <= 400]
    ax.fill_between([x for x, _ in keep], [v for _, v in keep], color="#DCE6F2", lw=0, zorder=1)
    ax.plot([x for x, _ in keep], [v for _, v in keep], color=BLUE, lw=1.0, zorder=2)
    ax.set_xlim(30, 400)
    ax.set_xticks([50, 100, 200, 300, 400])
    ax.set_xlabel("cycle length, trading days")
    ax.set_title(title, loc="left", pad=4)


def fig_spectra():
    w, h = SCAN["w850"], SCAN["his"]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(WIDTH, SINGLE), sharey=True)
    spectrum(a1, w, "The standard window: 850 closes")
    spectrum(a2, h, f"From the top of spring 2016: {h['bars']:,} closes")
    top = max(max(w["spectrum"]), max(h["spectrum"]))
    a1.set_ylim(0, top * 1.28)
    a1.set_ylabel("amplitude in the spectrum")
    hump = next(p for p in w["peaks"] if p["cycleLength"] == 236)
    a1.annotate("the flat plateau:\nno cycle with a Rank here", xy=(236, hump["amplitude"]), xytext=(250, hump["amplitude"] + top * 0.07),
                fontsize=8, color=INK, ha="center", va="bottom", arrowprops=LEADER, bbox=BOX, zorder=6, linespacing=1.2)
    for p in h["peaks"]:
        if p["dominantRank"] in (1, 2):
            L = int(p["cycleLength"])
            a2.scatter([L], [p["amplitude"]], s=16, color=INK, zorder=4, edgecolors=BG, linewidths=0.5)
            dx = 18 if p["dominantRank"] == 1 else -30
            a2.annotate(f"Rank {p['dominantRank']}:\n{L} days", xy=(L, p["amplitude"]), xytext=(L + dx, p["amplitude"] + top * 0.09),
                        fontsize=8, color=INK, ha="center", va="bottom", arrowprops=LEADER, bbox=BOX, zorder=6, linespacing=1.2,
                        fontweight="bold" if p["dominantRank"] == 1 else "normal")
    fig.subplots_adjust(left=0.10, right=0.97, top=0.915, bottom=0.135, wspace=0.07)
    save(fig, "fig-rec-01_gdx-spectra.png")


def fig_cycle():
    p = next(q for q in SCAN["his"]["peaks"] if q["dominantRank"] == 1)
    L, phase = p["cycleLength"], p["phase"]
    i = D.index(LAST_CLOSE)
    a, b = next(k for k, x in enumerate(D) if x >= "2023-10-02"), max(k for k, x in enumerate(D) if x <= "2024-10-31")
    i_top, i_low = i + p["next_top"], i + p["last_low"]
    wave = lambda k: math.sin(phase + 2 * math.pi * (k - i - 1) / L)          # the bar after the last close carries the scanner's phase
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(WIDTH, WITH_PANEL), sharex=True, gridspec_kw=dict(height_ratios=[3, 1.3]))
    seg = C[a:b + 1]
    lo, hi = min(seg) - (max(seg) - min(seg)) * 0.10, max(seg) + (max(seg) - min(seg)) * 0.16
    for ax in (a1, a2):
        ax.axvspan(a, i, color=SPAN, zorder=0)
        ax.axvline(i, color=INK, lw=1.0, zorder=2)
        ax.axvline(i_top, color=AMBERT, lw=0.7, ls=(0, (4, 4)), zorder=2)
    a1.plot(range(a, b + 1), seg, color=BLUE, lw=0.9, zorder=3)
    a1.set_xlim(a, b + 4)
    a1.set_ylim(lo, hi)
    a1.set_ylabel("Gold miners ETF (GDX), dollars")
    a1.text(a + 3, hi - (hi - lo) * 0.02, "what the scan saw", color=INK2, fontsize=8, va="top")
    a1.text(i + 4, hi - (hi - lo) * 0.02, "after the show: data the scan never saw", color=INK, fontsize=8, fontweight="bold", va="top", bbox=BOX, zorder=7)
    a1.text(i + 4, lo + (hi - lo) * 0.02, "the last close before the show:\n8 Mar 2024, 29.64", color=INK, fontsize=8, ha="left", va="bottom", linespacing=1.2)
    for date, label, dx, dy, ha, va in (("2024-02-28", "low of the year\n28 Feb, 25.78", -6, 0.0, "right", "center"),
                                        ("2024-10-22", "top 22 Oct\n44.09", -5, 0.0, "right", "center")):
        k = D.index(date)
        a1.scatter([k], [C[k]], s=20, color=INK, zorder=6, edgecolors=BG, linewidths=0.6)
        a1.annotate(label, xy=(k, C[k]), xytext=(k + dx, C[k] + (hi - lo) * dy), color=INK, fontsize=8, ha=ha, va=va, arrowprops=LEADER, bbox=BOX, zorder=7, linespacing=1.15)
    xs_in, xs_out = list(range(a, i + 1)), list(range(i, i_top + 1))
    a2.plot(xs_in, [wave(k) for k in xs_in], color=AMBER, lw=0.9, ls=(0, (5, 3)), zorder=3)
    a2.plot(xs_out, [wave(k) for k in xs_out], color=AMBER, lw=1.5, zorder=3)
    a2.axhline(0, color=AXIS, lw=0.5)
    a2.set_ylim(-1.75, 1.75)
    a2.set_yticks([])
    a2.set_ylabel(f"{L:.0f}-day cycle")
    a2.scatter([i_low], [wave(i_low)], s=16, color=AMBERT, zorder=5)
    a2.text(i_low - 4, -1.62, "the cycle's low\n" + day(D[i_low]), color=AMBERT, fontsize=8, ha="right", va="bottom", linespacing=1.2)
    a2.text(i_top - 4, 1.62, "projected top\n" + day(D[i_top]), color=AMBERT, fontsize=8, ha="right", va="top", linespacing=1.2, fontweight="bold")
    a2.text(i + 5, -1.62, "the projection, drawn to the next top only", color=AMBERT, fontsize=8, va="bottom")
    ticks = [k for k in range(a + 1, b + 1) if D[k][5:7] != D[k - 1][5:7] and D[k][5:7] in ("01", "04", "07", "10")]
    a2.set_xticks(ticks)
    a2.set_xticklabels([datetime.strptime(D[k], "%Y-%m-%d").strftime("%b %Y") for k in ticks])
    fig.subplots_adjust(left=0.115, right=0.985, top=0.985, bottom=0.06, hspace=0.06)
    save(fig, "fig-rec-02_gdx-cycle.png")
    print("cycle", L, "low", D[i_low], "projected top", D[i_top])


if __name__ == "__main__":
    fig_spectra()
    fig_cycle()
