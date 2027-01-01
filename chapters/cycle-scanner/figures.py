"""Figures of the chapter "The Cycle Scanner in short", from the cycles API's answers on the S&P 500.

    python figures.py               # print theme (white paper) -> charts_print/
    python figures.py --screen      # dark screen theme           -> charts/
    python figures.py --to-book     # also copy the figures to ../figures/print (screen: ../figures)

Input: data/scan_gspc_2022-11-22.json, written by scan_with_api.py: the closes' dates, the trend the API's
filter draws, the swing around it, the spectrum, and every peak with its Bartels score and Rank. Nothing in
this script measures a cycle; the measuring is the API's. The one computation here is numpy's FFT of the
swing, for the picture of the grid the FFT offers against the Goertzel grid of lengths.

Both figures are drawn at the size they print (theme.py: 5.4 inches wide, 300 dpi, printed font sizes):
SF1  5.4 x 5.4 in (two by two): the window with its trend, the swing around the trend, the spectrum with its
     peaks (filled: Bartels at least 49, open: below), and the whole list the scanner hands on.
SF2  5.4 x 3.2 in (one chart): why one length at a time: the same swing read on the FFT's grid (one value
     per whole number of waves in the window) and on the Goertzel grid of every day, as the API returns it.
"""
import json, os, shutil, sys, textwrap
from datetime import date

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib import font_manager as fm

if "--screen" in sys.argv:
    os.environ["CHART_THEME"] = "screen"
from theme import (BG, INK, INK2, MUTED, GRID, AXIS, BLUE, AMBER, GRAY, SPAN, WATER, OUT_DIR, THEME,
                   BOOK_W, H_SINGLE, H_GRID, DPI, FS_TITLE, FS_LABEL, FS_NOTE, FS_MIN)

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, OUT_DIR)
os.makedirs(OUT, exist_ok=True)
for f in ("plex1.ttf", "plex2.ttf"):
    fm.fontManager.addfont(os.path.join(BASE, "fonts", f))
plt.rcParams.update({
    "font.family": "IBM Plex Sans", "font.size": FS_LABEL, "text.color": INK2,
    "axes.labelsize": FS_LABEL, "xtick.labelsize": FS_LABEL, "ytick.labelsize": FS_LABEL, "legend.fontsize": FS_NOTE,
    "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "axes.facecolor": BG, "figure.facecolor": BG, "savefig.facecolor": BG,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "ytick.major.width": 0.6,
    "xtick.major.size": 2.5, "ytick.major.size": 2.5, "xtick.major.pad": 2, "ytick.major.pad": 2,
    "axes.labelpad": 2,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.5,
})

DATA = os.path.join(BASE, "data", "scan_gspc_2022-11-22.json")
NB = " "         # a space that never breaks a line (dates stay whole when a note wraps)
MARKET_NOTE = f"S&P{NB}500, daily closes, 20{NB}Feb{NB}2018 to 22{NB}Nov{NB}2022"
GATE = 49            # the scanner's default Bartels limit


def load():
    with open(DATA, encoding="utf-8") as f:
        d = json.load(f)
    t = np.array([date.fromisoformat(s) for s in d["dates"]])
    trend = np.array(d["trend"], dtype=float)
    cycle = np.array(d["cycle"], dtype=float)
    start, end = int(d["cycleStart"]), int(d["cycleEnd"])
    spec = np.array(d["spectrum"], dtype=float)[: end - start + 1]      # one value per length from start to end
    lengths = np.arange(start, start + len(spec))
    peaks = d["peaks"]
    return d, t, trend, cycle, lengths, spec, peaks


def title(ax, text, note=None, wrap=None):
    """Bold title above the axes, with an optional muted note under it (wrapped to `wrap` characters)."""
    lines = textwrap.wrap(note, wrap) if (note and wrap) else ([note] if note else [])
    if lines:
        ax.text(0, 1.03, "\n".join(lines), transform=ax.transAxes, ha="left", va="bottom", color=MUTED,
                fontsize=FS_NOTE, linespacing=1.15)
    ax.set_title(text, loc="left", color=INK, fontsize=FS_TITLE, fontweight="bold",
                 pad=4 + len(lines) * FS_NOTE * 1.2 + (3 if lines else 0))


def save(fig, name):
    path = os.path.join(OUT, name + ".png")
    fig.savefig(path, dpi=DPI)                    # no tight box: the file is exactly the book size
    plt.close(fig)
    print("wrote", path)
    if "--to-book" in sys.argv:
        dest = os.path.join(BASE, "..", "figures", "print" if THEME == "print" else "")
        os.makedirs(dest, exist_ok=True)
        shutil.copy(path, os.path.join(dest, name + ".png"))
        print("copied to", dest)


def years(ax):
    ax.set_xticks([date(y, 1, 1) for y in (2019, 2020, 2021, 2022)])
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))


def fig_sf1(t, trend, cycle, lengths, spec, peaks):
    closes = trend + cycle
    fig, axs = plt.subplots(2, 2, figsize=(BOOK_W, H_GRID))
    fig.subplots_adjust(left=0.1, right=0.975, top=0.885, bottom=0.075, hspace=0.62, wspace=0.42)

    ax = axs[0, 0]
    title(ax, "Step 1: the window", MARKET_NOTE + f" ({len(closes):,} bars)", wrap=40)
    ax.plot(t, closes, color=BLUE, lw=0.6, label="close")
    ax.plot(t, trend, color=AMBER, lw=1.3, label="the trend")
    ax.set_ylabel("index"); ax.legend(frameon=False, loc="upper left", handlelength=1.4, borderaxespad=0.2)
    ax.grid(True, axis="y"); ax.grid(False, axis="x"); years(ax)

    ax = axs[0, 1]
    title(ax, "Step 2: the swing", "around the trend: close minus trend, the series the spectrum reads", wrap=40)
    ax.fill_between(t, cycle, 0, color=WATER, lw=0)
    ax.plot(t, cycle, color=BLUE, lw=0.6)
    ax.axhline(0, color=AXIS, lw=0.6)
    ax.set_ylabel("index points"); ax.grid(True, axis="y"); ax.grid(False, axis="x"); years(ax)

    ax = axs[1, 0]
    lo, hi = 30, 400
    sel = (lengths >= lo) & (lengths <= hi)
    title(ax, "Step 3: the spectrum", f"the Goertzel algorithm asked at every length from {lo} to {hi} days", wrap=40)
    ax.plot(lengths[sel], spec[sel], color=BLUE, lw=1.0)
    for p in peaks:
        L, a = p["cycleLength"], p["amplitude"]
        if p["bartelsValue"] >= GATE:
            ax.plot(L, a, "o", color=AMBER, ms=3.2, zorder=3)
        else:
            ax.plot(L, a, "o", mfc=BG, mec=GRAY, mew=0.8, ms=2.8, zorder=3)
    ranked = sorted((p for p in peaks if p["dominantRank"]), key=lambda p: p["cycleLength"])
    ymax = spec[sel].max() * 1.5
    for i, p in enumerate(ranked):
        L, a = p["cycleLength"], p["amplitude"]
        right = ranked[i + 1] if i + 1 < len(ranked) else None
        left = ranked[i - 1] if i > 0 else None
        style = dict(color=INK, fontsize=FS_NOTE, fontweight="bold")
        if right and right["cycleLength"] - L < 25 and right["amplitude"] > a:
            # close to a taller ranked neighbor: the label goes above that neighbor's tip, with a thin leader
            ax.annotate(f"{L:.0f} d", (L, a), xytext=(L, right["amplitude"] + 0.07 * ymax), textcoords="data",
                        ha="center", va="bottom",
                        arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.5, shrinkA=1, shrinkB=3), **style)
        elif left and L - left["cycleLength"] < 25 and left["amplitude"] < a:
            # the taller one of such a pair: the label goes to the right of its tip
            ax.annotate(f"{L:.0f} d", (L, a), xytext=(4, -2), textcoords="offset points", ha="left", va="center", **style)
        elif left and L - left["cycleLength"] < 60:
            # a ranked neighbor not far to the left: the label sits a line higher, so the two labels keep apart
            ax.annotate(f"{L:.0f} d", (L, a), xytext=(4, 11), textcoords="offset points", ha="center", va="bottom", **style)
        else:
            ax.annotate(f"{L:.0f} d", (L, a), xytext=(0, 4), textcoords="offset points", ha="center", va="bottom", **style)
    ax.set_xlabel("cycle length in trading days"); ax.set_ylabel("amplitude")
    ax.set_xlim(lo, hi); ax.set_ylim(0, ymax)                       # headroom for the labels and the note
    ax.set_xticks([100, 200, 300, 400])
    ax.grid(True, axis="y"); ax.grid(False, axis="x")
    # the gate's number (GATE) stays off the figure: the reader meets the Bartels score only in the Trust part
    ax.text(0.99, 0.98, "filled: passes the gate\nopen: below the gate", transform=ax.transAxes,
            ha="right", va="top", color=MUTED, fontsize=FS_MIN, linespacing=1.15)

    ax = axs[1, 1]
    title(ax, "Step 4: test and rank", f"the list the scanner hands on, sorted by{NB}strength", wrap=40)
    ax.axis("off")
    listed = [p for p in peaks if p["bartelsValue"] >= GATE]
    listed.sort(key=lambda p: -p["strengthListed"])          # strength as the default list (gate 49) shows it
    rows = [[f"{p['cycleLength']:.0f}", f"{p['amplitude']:.0f}", f"{p['strengthListed']:.2f}", f"{p['bartelsValue']:.0f}",
             str(p["dominantRank"]) if p["dominantRank"] else "none"] for p in listed]      # the whole list
    tbl = ax.table(cellText=rows, colLabels=["length", "amplitude", "strength", "Bartels", "Rank"],
                   colWidths=[0.18, 0.25, 0.21, 0.19, 0.17],
                   loc="upper center", cellLoc="center", colLoc="center", bbox=[-0.14, 0.0, 1.12, 1.02])
    tbl.auto_set_font_size(False); tbl.set_fontsize(FS_MIN)
    for (row, col), cell in tbl.get_celld().items():
        cell.set_edgecolor(GRID); cell.set_facecolor(BG); cell.set_linewidth(0.5)
        cell.get_text().set_color(INK if row == 0 else INK2)
        if row == 0:
            cell.get_text().set_fontweight("bold")
        if row > 0 and rows[row - 1][4] == "1":     # the rank-1 cycle, the dominant cycle by the book's rule
            cell.set_facecolor(SPAN)
        if row > 0 and rows[row - 1][4] == "none":
            cell.get_text().set_color(MUTED)
    ax.text(-0.14, -0.05, "strength = amplitude per bar on the scanner's\nscale; Rank = the scanner's Cycle Rank",
            transform=ax.transAxes, va="top", color=MUTED, fontsize=FS_MIN, linespacing=1.15)
    save(fig, "sf1_four-steps")


def fig_sf2(cycle, lengths, spec):
    n = len(cycle)
    # the FFT grid: whole numbers of waves in the window, lengths n/k; amplitudes on the same scale as the API's
    X = np.fft.rfft(cycle)
    k = np.arange(len(X))
    with np.errstate(divide="ignore"):
        fft_len = np.where(k > 0, n / np.maximum(k, 1), np.inf)
    fft_amp = 2.0 * np.abs(X) / n
    lo, hi = 60, 400
    fsel = (fft_len >= lo) & (fft_len <= hi)
    gsel = (lengths >= lo) & (lengths <= hi)

    fig, ax = plt.subplots(figsize=(BOOK_W, H_SINGLE))
    fig.subplots_adjust(left=0.1, right=0.965, top=0.855, bottom=0.135)
    title(ax, "Why one length at a time", MARKET_NOTE + ", the swing around the trend read two ways")
    ax.plot(lengths[gsel], spec[gsel], color=BLUE, lw=1.1, label="Goertzel: asked at every length, one day apart")
    ax.vlines(fft_len[fsel], 0, fft_amp[fsel], color=AMBER, lw=1.0, alpha=0.9)
    ax.plot(fft_len[fsel], fft_amp[fsel], "o", color=AMBER, ms=3, label="FFT: only the lengths its grid offers")
    i287 = int(np.argmin(np.abs(lengths - 287)))        # the cycle the FFT's grid has no point for
    ax.annotate("287 days", (287, spec[i287]), xytext=(0, 5), textcoords="offset points", ha="center",
                color=INK, fontsize=FS_LABEL, fontweight="bold")
    for L, a in zip(fft_len[fsel], fft_amp[fsel]):
        if 230 < L < 310:                             # the FFT bins next to 287 days
            ax.annotate(f"{L:.0f}", (L, a), xytext=(0, -11), textcoords="offset points", ha="center", color=AMBER,
                        fontsize=FS_NOTE, bbox=dict(boxstyle="square,pad=0.1", fc=BG, ec="none"), zorder=4)
    ax.set_xlim(lo, hi); ax.set_ylim(0, spec[gsel].max() * 1.6)    # headroom: legend and note stay above the peaks
    ax.set_xlabel("cycle length in trading days"); ax.set_ylabel("amplitude")
    ax.grid(True, axis="y"); ax.grid(False, axis="x")
    ax.legend(frameon=False, loc="upper left", handlelength=1.4, borderaxespad=0.2)
    ax.text(0.99, 0.98, f"the FFT's grid is set by the window\n({n:,} bars divided by a whole\nnumber of waves): "
                        "5 days apart near\n80 days, 60 days apart near 287",
            transform=ax.transAxes, ha="right", va="top", color=MUTED, fontsize=FS_MIN, linespacing=1.15)
    save(fig, "sf2_why-goertzel")


def main():
    d, t, trend, cycle, lengths, spec, peaks = load()
    print("ranked by the API:", {int(p["cycleLength"]): p["dominantRank"] for p in peaks if p["dominantRank"]})
    fig_sf1(t, trend, cycle, lengths, spec, peaks)
    fig_sf2(cycle, lengths, spec)


if __name__ == "__main__":
    main()
