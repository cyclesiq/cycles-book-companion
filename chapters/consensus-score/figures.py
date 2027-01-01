"""Figures of the consensus score chapter: four concept drawings and three Dow readings.

    python figures.py               # print theme (white paper) -> charts_print/
    python figures.py --screen      # dark screen theme           -> charts/
    python figures.py --to-book     # also copy the figures to ../figures/print (screen: ../figures)

CS1  The cycle trap: two cycles on the same bar, one near its trough, one at its peak.
CS2  Two camps, one number: the chapter's example (bearish weight 6, bullish weight 2, needle at -50).
CS3  The four bands on one cycle: topping, falling, bottoming, rising, each a quarter of the cycle.
CS4  The scale of the score: the cycle vote up to +/-80, the momentum layer's 20 points, the quiet zone.
CS5  The 2007 top: the Dow to 19 July 2007, the score of -80 and what came after.
CS6  The 2009 bottom: the Dow to 5 March 2009, the score of +87 and what came after.
CS7  A quiet score in a running trend: the Dow to 12 June 2017, the score of +3 and what came after.
CS8  After the vote: the Dow and the score day by day from June to December 2007 (walk_2007.py).
CS9  Six signals through the same test: the consensus calls against five classic indicators, two edges each
     (the numbers of the analysis of the newsletter's record, 8 November 2026; section 11 of method-and-numbers.md).
CS10 The score as the application shows it: a half dial in a sailor's words, the needle at +87.
CS11 The evening of 19 July 2007 as a newspaper-like page: an illustration with an invented masthead, the headline
     "Dow 14,000" and the Dow's real daily closes below it (5.0 inches high).

The numbers above are the working numbers of the files (CS5 is cs-c5_2007-top.png), and the comments in this
script use them. The book numbers its figures in reading order: Figure CS1 the application's screen
(screenshot_parts.py), CS2 the front page (file 11), CS3 the trap (1), CS4 the two camps (2), CS5 the 2007 top (5),
CS6 after the vote (8), CS7 the 2009 bottom (6), CS8 the quiet 2017 reading (7), CS9 the dial (10). Files 3 and 4
illustrate the companion page (method-and-numbers.md) and are not copied with --to-book. File 9, the six signals
with both edges, is not in this chapter: the chapter "The morning before the move" prints the test as its
Figure CP8. The waves in files 1 and 3 are plain sine waves for illustration. Files 5 to 7 draw the cycles API's
answers saved by fetch_readings.py (run it first). Nothing here computes a consensus score: the score itself
comes from the cycles API.

Every figure is drawn at the size it prints: 5.4 inches wide, the
text width of the page, at 300 dpi, with the fonts at their printed size (8 to 9 pt for labels, ticks
and annotations, 10 pt for titles, nothing below 7.5 pt). The heights: 3.2 inches for a single chart,
5.0 for a chart with a panel below it. The files are saved at exactly that size, so the layout never
scales them.
"""
import datetime as dt, json, os, shutil, sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.ticker as mticker
from matplotlib import font_manager as fm
from matplotlib.patches import Wedge, FancyArrowPatch

if "--screen" in sys.argv:
    os.environ["CHART_THEME"] = "screen"
from theme import (BG, INK, INK2, MUTED, GRID, AXIS, BLUE, AMBER, GRAY, SPAN, OUT_DIR, THEME,
                   BLUE_T1, BLUE_T2, AMBER_T1, AMBER_T2)

# ---------------------------------------------------------------- the book canvas
W = 5.4                 # the text width of the page, in inches
H_SINGLE = 3.2          # a single chart
H_PANEL = 5.0           # a chart with one panel below it
DPI = 300
FS = 8.5                # labels and annotations
FS_TICK = 8.0           # tick labels
FS_TITLE = 10.0         # titles
FS_NOTE = 8.0           # a note under a title, the smallest text in the figures

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, OUT_DIR)
os.makedirs(OUT, exist_ok=True)
for f in ("plex1.ttf", "plex2.ttf"):
    fm.fontManager.addfont(os.path.join(BASE, "fonts", f))
plt.rcParams.update({
    "font.family": "IBM Plex Sans", "font.size": FS, "text.color": INK2,
    "axes.labelsize": FS, "xtick.labelsize": FS_TICK, "ytick.labelsize": FS_TICK,
    "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "axes.facecolor": BG, "figure.facecolor": BG, "savefig.facecolor": BG,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": False,
    "axes.unicode_minus": False,
})


BOOK = {"cs-c1_cycle-trap", "cs-c2_two-camps-one-number", "cs-c5_2007-top",
        "cs-c6_2009-bottom", "cs-c7_quiet-score-2017", "cs-c8_after-the-vote-2007",
        "cs-c9_six-signals", "cs-c10_dial", "cs-c11_front-page"}


def save(fig, name):
    path = os.path.join(OUT, name + ".png")
    fig.savefig(path, dpi=DPI)            # no tight bbox: the file keeps the exact canvas size
    plt.close(fig)
    print("wrote", os.path.relpath(path, BASE))
    if "--to-book" in sys.argv and name in BOOK:
        dest = os.path.join(BASE, "..", "figures", "print" if THEME == "print" else "")
        os.makedirs(dest, exist_ok=True)
        shutil.copy(path, os.path.join(dest, name + ".png"))


def title(fig, x, y, text, note=None):
    """A title at the top left of the figure, with an optional note in the line below it."""
    fig.text(x, y, text, ha="left", va="bottom", fontsize=FS_TITLE, fontweight="bold", color=INK)
    if note:
        fig.text(x, y - 0.03, note, ha="left", va="top", fontsize=FS_NOTE, color=MUTED)


# ---------------------------------------------------------------- CS1 the cycle trap
def fig_trap():
    x = np.linspace(-200, 100, 1201)
    past, future = x <= 0, x >= 0
    # Cycle A: a shorter cycle, five bars before its trough; cycle B: a longer cycle right at its peak.
    a = -np.cos(2 * np.pi * (x - 5) / 80)
    b = np.cos(2 * np.pi * x / 160)

    fig, axes = plt.subplots(2, 1, figsize=(W, H_PANEL), sharex=True)
    fig.subplots_adjust(left=0.03, right=0.97, top=0.84, bottom=0.11, hspace=0.32)
    rows = [
        (axes[0], a, BLUE, "Cycle A: close to its trough. Its next leg points up."),
        (axes[1], b, AMBER, "Cycle B: right at its peak. Its next leg points down."),
    ]
    for ax, y, col, label in rows:
        ax.axvspan(0, 100, color=SPAN, zorder=0)
        ax.axhline(0, color=GRID, lw=0.7, zorder=1)
        ax.plot(x[past], y[past], color=col, lw=1.6, zorder=3)
        ax.plot(x[future], y[future], color=col, lw=1.6, ls=(0, (4, 3)), zorder=3)
        ax.axvline(0, color=INK2, lw=0.8, zorder=2)
        i0 = np.argmin(np.abs(x))
        ax.plot([0], [y[i0]], "o", color=col, ms=5, zorder=4)
        ax.set_ylim(-1.45, 1.95)
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.text(-197, 1.62, label, fontsize=FS, color=col, fontweight="bold", va="center")
    axes[0].text(3, -1.3, "projection", fontsize=FS_NOTE, color=MUTED, va="center")
    axes[0].text(-3, -1.3, "today", fontsize=FS_NOTE, color=MUTED, va="center", ha="right")
    axes[1].set_xlabel("bars before and after today")
    axes[1].set_xlim(-200, 100)
    title(fig, 0.03, 0.935, "Same scan, same bar, two answers",
          note="Both cycles qualify. The analyst has to pick, and the pick decides the projection.")
    save(fig, "cs-c1_cycle-trap")


def gauge(axg, score, small=False):
    """A half-circle gauge from -100 (bearish, left) to +100 (bullish, right) with the needle at score."""
    fs = FS_TICK if small else FS
    axg.set_xlim(-1.25, 1.25)
    axg.set_ylim(-0.42, 1.2)
    axg.set_aspect("equal")
    axg.axis("off")
    ang = lambda v: 90 - 0.9 * v
    axg.add_patch(Wedge((0, 0), 1.0, ang(0), ang(-100), width=0.22, color=AMBER_T1, lw=0))
    axg.add_patch(Wedge((0, 0), 1.0, ang(100), ang(0), width=0.22, color=BLUE_T1, lw=0))
    for v in ((-50, 0, 50) if small else (-100, -50, 0, 50, 100)):
        t = np.radians(ang(v))
        axg.plot([0.76 * np.cos(t), 1.02 * np.cos(t)], [0.76 * np.sin(t), 1.02 * np.sin(t)], color=BG, lw=1.2)
        axg.text(1.15 * np.cos(t), 1.15 * np.sin(t), f"{v:+d}" if v else "0", ha="center", va="center",
                 fontsize=fs, color=INK2)
    t = np.radians(ang(score))
    axg.add_patch(FancyArrowPatch((0, 0), (0.86 * np.cos(t), 0.86 * np.sin(t)), arrowstyle="-|>",
                                  mutation_scale=9 if small else 12, color=INK, lw=1.3 if small else 1.6))
    axg.plot([0], [0], "o", color=INK, ms=4 if small else 6)
    axg.text(-1.0, -0.13, "bearish", ha="center", fontsize=fs, color=AMBER, fontweight="bold")
    axg.text(1.0, -0.13, "bullish", ha="center", fontsize=fs, color=BLUE, fontweight="bold")
    axg.text(0, -0.17, f"{score:+.0f}", ha="center", va="top", fontsize=11 if small else 13,
             fontweight="bold", color=INK)


# ---------------------------------------------------------------- CS2 two camps, one number
def fig_two_camps():
    bear, bull = 6.0, 2.0
    score = (bull - bear) / (bull + bear) * 100      # the chapter's example: T = 8, so no damping

    fig = plt.figure(figsize=(W, H_SINGLE))
    axb = fig.add_axes([0.10, 0.17, 0.32, 0.64])
    axg = fig.add_axes([0.47, 0.12, 0.50, 0.72])

    names = ["Bearish camp", "Bullish camp"]
    axb.bar([0, 1], [bear, bull], width=0.6, color=[AMBER, BLUE], zorder=3)
    for i, v in enumerate([bear, bull]):
        axb.text(i, v + 0.15, f"{v:g}", ha="center", va="bottom", fontsize=FS_TITLE, fontweight="bold",
                 color=[AMBER, BLUE][i])
    axb.set_xticks([0, 1])
    axb.set_xticklabels(names, fontsize=FS)
    axb.set_ylim(0, 7.4)
    axb.set_yticks([0, 2, 4, 6])
    axb.set_ylabel("weight of the votes")
    axb.grid(axis="y", color=GRID, lw=0.5, zorder=0)
    axb.set_xlim(-0.6, 1.6)
    title(fig, 0.10, 0.875, "Two camps")

    gauge(axg, score)
    title(fig, 0.47, 0.875, "One number")
    fig.text(0.72, 0.025, "4 heavier out of a total of 8:\n50 percent of the weight, on the bearish side",
             ha="center", va="bottom", fontsize=FS_NOTE, color=MUTED, linespacing=1.3)
    save(fig, "cs-c2_two-camps-one-number")


# ---------------------------------------------------------------- CS3 the four bands on one cycle
def fig_bands():
    x = np.linspace(-0.125, 0.875, 801)          # one full cycle, in cycle lengths; peak at 0, trough at 1/2
    y = np.cos(2 * np.pi * x)
    bands = [
        (-0.125, 0.125, AMBER_T1, AMBER, "Topping", "+80 and above", "votes bearish", "the turn is now"),
        (0.125, 0.375, AMBER_T2, AMBER, "Falling", "-30 to -60", "votes bearish", "past the peak,\nthe decline under way"),
        (0.375, 0.625, BLUE_T1, BLUE, "Bottoming", "-80 and below", "votes bullish", "the turn is now"),
        (0.625, 0.875, BLUE_T2, BLUE, "Rising", "+30 to +60", "votes bullish", "past the trough,\nthe rise under way"),
    ]
    fig = plt.figure(figsize=(W, H_SINGLE))
    ax = fig.add_axes([0.03, 0.17, 0.94, 0.70])
    for lo, hi, fill, col, name, score, vote, where in bands:
        ax.axvspan(lo, hi, color=fill, lw=0, zorder=0)
        mid = (lo + hi) / 2
        ax.text(mid, 2.08, name, ha="center", va="center", fontsize=FS_TITLE, fontweight="bold", color=col)
        ax.text(mid, 1.74, f"phase score\n{score}", ha="center", va="center", fontsize=FS_NOTE, color=INK2,
                linespacing=1.2)
        ax.text(mid, 1.42, vote, ha="center", va="center", fontsize=FS_NOTE, color=col)
        ax.text(mid, -1.55, where, ha="center", va="center", fontsize=FS_NOTE, color=INK2, linespacing=1.2)
    ax.plot(x, y, color=INK, lw=1.6, zorder=3)
    ax.plot([0], [1], "o", color=AMBER, ms=5, zorder=4)
    ax.plot([0.5], [-1], "o", color=BLUE, ms=5, zorder=4)
    ax.text(0.0, 1.06, "peak", ha="center", va="bottom", fontsize=FS_NOTE, color=INK2)
    ax.text(0.5, -1.1, "trough", ha="center", va="top", fontsize=FS_NOTE, color=INK2)
    ax.axhline(0, color=GRID, lw=0.7, zorder=1)
    ax.set_xlim(-0.125, 0.875)
    ax.set_ylim(-1.95, 2.3)
    ticks = [-0.125, 0, 0.125, 0.25, 0.375, 0.5, 0.625, 0.75, 0.875]
    ax.set_xticks(ticks)
    ax.set_xticklabels(["-1/8", "0", "1/8", "2/8", "3/8", "4/8", "5/8", "6/8", "7/8"])
    ax.set_xlabel("position in the cycle, in eighths of its length (peak at 0, trough at 4/8)")
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    title(fig, 0.03, 0.895, "The four bands of the vote, each a quarter of the cycle")
    save(fig, "cs-c3_four-bands")


# ---------------------------------------------------------------- CS4 the scale of the score
def fig_scale():
    fig = plt.figure(figsize=(W, H_SINGLE))
    ax = fig.add_axes([0.14, 0.14, 0.84, 0.72])
    h = 0.42
    # row 2: the cycle vote, capped at +/-80
    ax.barh(2, 80, left=-80, height=h, color=AMBER_T2, lw=0)
    ax.barh(2, 80, left=0, height=h, color=BLUE_T2, lw=0)
    ax.text(0, 2, "the vote of the cycles", ha="center", va="center", fontsize=FS, color=INK, fontweight="bold")
    for s in (-80, 80):
        ax.plot([s, s], [2 - h / 2, 2 + h / 2], color=INK2, lw=1.2)
        ax.text(s, 2 + h / 2 + 0.06, f"cap {s:+d}", ha="center", va="bottom", fontsize=FS_NOTE, color=INK2)

    # row 1: the momentum layer, up to 20 points, opposite in sign to the cyclic RSI
    for lo, col, tint in ((-100, AMBER, AMBER_T1), (80, BLUE, BLUE_T1)):
        ax.barh(1, 20, left=lo, height=h, color=tint, lw=0)
    ax.text(0, 1, "the momentum layer: up to 20 points more or less from the cyclic RSI\n"
                  "(overbought takes points off, oversold adds them)",
            ha="center", va="center", fontsize=FS_NOTE, color=INK2, linespacing=1.25)
    ax.text(-90, 1, "with\nmomentum", ha="center", va="center", fontsize=7.5, color=AMBER, linespacing=1.1)
    ax.text(90, 1, "with\nmomentum", ha="center", va="center", fontsize=7.5, color=BLUE, linespacing=1.1)

    # row 0: the final score, with the quiet zone
    ax.barh(0, 200, left=-100, height=h, color=SPAN, lw=0)
    ax.barh(0, 40, left=-20, height=h, color=GRAY, lw=0, alpha=0.55)
    ax.text(0, 0, "quiet", ha="center", va="center", fontsize=FS, color=INK, fontweight="bold")
    ax.text(-60, 0, "loud: bearish", ha="center", va="center", fontsize=FS, color=AMBER, fontweight="bold")
    ax.text(60, 0, "loud: bullish", ha="center", va="center", fontsize=FS, color=BLUE, fontweight="bold")
    ax.text(0, -0.37, "quiet: the cycles disagree, the trend tends to continue", ha="center", va="center",
            fontsize=FS_NOTE, color=INK2)

    # the 2009 example: +80 from the cycles, +7 from the cyclic RSI
    ax.plot([87], [0], "o", color=INK, ms=5, zorder=5)
    ax.text(100, 0.36, "+87 on 5 March 2009: 80 from the cycles, 7 from the cyclic RSI",
            ha="right", va="center", fontsize=FS_NOTE, color=INK)

    ax.set_yticks([2, 1, 0])
    ax.set_yticklabels(["cycle vote", "momentum", "final score"], fontsize=FS)
    ax.tick_params(axis="y", length=0)
    ax.set_xticks([-100, -80, -50, -20, 0, 20, 50, 80, 100])
    ax.set_xticklabels(["-100", "-80", "-50", "-20", "0", "+20", "+50", "+80", "+100"])
    ax.set_xlim(-103, 103)
    ax.set_ylim(-0.62, 2.6)
    ax.spines["left"].set_visible(False)
    title(fig, 0.14, 0.895, "The scale of the score")
    save(fig, "cs-c4_scale-of-the-score")


# ---------------------------------------------------------------- CS5 to CS7 the Dow readings
def camp_text(cycles):
    lengths = sorted(c["cycleLength"] for c in cycles)
    if not lengths:
        return "none"
    if len(lengths) == 1:
        return f"{lengths[0]} days"
    return ", ".join(str(n) for n in lengths[:-1]) + f" and {lengths[-1]} days"


def fig_reading(reading, name, title_text, marks, dots=()):
    path = os.path.join(BASE, "data", f"reading_{reading}.json")
    if not os.path.exists(path):
        print("skipped", name, "(run fetch_readings.py first)")
        return
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    a = d["answer"]
    day = dt.date.fromisoformat
    wx = [day(x) for x, _ in d["window"]]
    wy = [y for _, y in d["window"]]
    fx = [day(x) for x, _ in d["after"]]
    fy = [y for _, y in d["after"]]
    cut = day(reading)
    price = dict(zip(wx + fx, wy + fy))

    fig = plt.figure(figsize=(W, H_SINGLE))
    ax = fig.add_axes([0.115, 0.13, 0.865, 0.74])
    ax.axvspan(cut, fx[-1], color=SPAN, lw=0, zorder=0)
    ax.plot(wx, wy, color=BLUE, lw=1.0, zorder=3)
    ax.plot(fx, fy, color=GRAY, lw=1.0, zorder=3)
    ax.axvline(cut, color=INK2, lw=0.8, zorder=2)
    ax.plot([cut], [wy[-1]], "o", color=INK, ms=5, zorder=6)
    for date in dots:                     # a second date marked with an open dot
        ax.plot([day(date)], [price[day(date)]], "o", color=BG, mec=INK, mew=1.0, ms=5, zorder=6)
    ax.grid(axis="y", color=GRID, lw=0.5, zorder=0)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
    ax.set_xlim(wx[0], fx[-1])
    lo, hi = min(wy + fy), max(wy + fy)
    ax.set_ylim(lo - 0.12 * (hi - lo), hi + 0.46 * (hi - lo))
    top = ax.get_ylim()[1]
    ax.text(cut, top, "what the score saw ", ha="right", va="top", fontsize=FS_NOTE, color=BLUE)
    ax.text(cut, top, " after", ha="left", va="top", fontsize=FS_NOTE, color=MUTED)
    for date, label, dx, dy in marks:
        x = day(date)
        ax.annotate(label, xy=(x, price[x]), xytext=(dx, dy), textcoords="offset points", fontsize=FS_NOTE,
                    color=INK, ha="center", va="center", arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.6))
    ax.set_ylabel("Dow Jones Industrial Average")

    # the reading: the gauge and the two camps, in the free space above the price line
    axg = fig.add_axes([0.125, 0.57, 0.23, 0.28])
    gauge(axg, a["combinedScore"], small=True)
    camps = (f"bullish camp: {camp_text(a['bottomingCycles'] + a['risingCycles'])}\n"
             f"bearish camp: {camp_text(a['toppingCycles'] + a['fallingCycles'])}")
    fig.text(0.13, 0.555, camps, ha="left", va="top", fontsize=FS_NOTE, color=INK2, linespacing=1.4)
    title(fig, 0.115, 0.895, title_text)
    print(f"  {reading}: score {a['combinedScore']:+.1f}; " + camps.replace(chr(10), "; "))
    save(fig, name)


# ---------------------------------------------------------------- CS8 after the vote: June to December 2007
def fig_walk_2007():
    """The Dow and the consensus score day by day around the vote of 19 July 2007 (data from walk_2007.py)."""
    wpath = os.path.join(BASE, "data", "walk_2007.json")
    rpath = os.path.join(BASE, "data", "reading_2007-07-19.json")
    if not (os.path.exists(wpath) and os.path.exists(rpath)):
        print("skipped cs-c8_after-the-vote-2007 (run fetch_readings.py and walk_2007.py first)")
        return
    with open(wpath, encoding="utf-8") as f:
        rows = json.load(f)["rows"]
    with open(rpath, encoding="utf-8") as f:
        d = json.load(f)
    day = dt.date.fromisoformat
    closes = {day(x): y for x, y in d["window"] + d["after"]}
    x0, x1 = day("2007-06-01"), day("2007-12-31")
    px = [x for x in sorted(closes) if x0 <= x <= x1]
    py = [closes[x] for x in px]
    sx = [day(r["date"]) for r in rows]
    sy = [r["score"] for r in rows]
    score = dict(zip(sx, sy))
    vote = day("2007-07-19")
    print("  after 26 Nov 2007 the highest close to year end:", max((closes[x], x) for x in px if x > day("2007-11-26")))

    fig = plt.figure(figsize=(W, H_PANEL))
    ax = fig.add_axes([0.115, 0.50, 0.865, 0.40])
    axs = fig.add_axes([0.115, 0.09, 0.865, 0.35], sharex=ax)

    # the price
    ax.axvspan(x0, vote, color=SPAN, lw=0, zorder=0)
    ax.plot(px, py, color=INK2, lw=1.0, zorder=3)
    ax.grid(axis="y", color=GRID, lw=0.5, zorder=0)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
    lo, hi = min(py), max(py)
    ax.set_ylim(lo - 0.12 * (hi - lo), hi + 0.30 * (hi - lo))
    ax.set_ylabel("Dow Jones Industrial Average")
    ax.tick_params(labelbottom=False)
    ax.set_xlim(x0, x1)
    for date, label, dx, dy in [("2007-07-19", "19 Jul: the vote", -40, 22), ("2007-08-16", "16 Aug: 12,846", 0, -16),
                                ("2007-10-09", "9 Oct: all-time high, 14,165", 0, 18), ("2007-11-26", "26 Nov: 12,743", -50, -2)]:
        x = day(date)
        ax.plot([x], [closes[x]], "o", color=INK, ms=4, zorder=5)
        ax.annotate(label, xy=(x, closes[x]), xytext=(dx, dy), textcoords="offset points", fontsize=FS_NOTE,
                    color=INK, ha="center", va="center")

    # the score
    axs.axhspan(-20, 20, color=SPAN, lw=0, zorder=0)
    axs.axhline(0, color=GRID, lw=0.7, zorder=1)
    ys = np.array(sy)
    axs.fill_between(sx, ys, 0, where=ys >= 0, color=BLUE_T1, lw=0, interpolate=True, zorder=2)
    axs.fill_between(sx, ys, 0, where=ys < 0, color=AMBER_T1, lw=0, interpolate=True, zorder=2)
    axs.plot(sx, sy, color=INK, lw=1.0, zorder=3)
    axs.set_ylim(-108, 112)
    axs.set_yticks([-80, -40, 0, 40, 80])
    axs.set_yticklabels(["-80", "-40", "0", "+40", "+80"])
    axs.set_ylabel("consensus score")
    axs.grid(axis="y", color=GRID, lw=0.5, zorder=0)
    axs.text(x0 + dt.timedelta(days=3), 2, "quiet", fontsize=FS_NOTE, color=MUTED, va="center")
    for date, label, dx, dy in [("2007-07-19", "-80", -14, -10), ("2007-08-24", "+86 on 24 Aug", 0, 10),
                                ("2007-10-09", "-43 at the top", -42, -10), ("2007-10-16", "-62", 18, -6),
                                ("2007-11-27", "+100", 0, 9)]:
        x = day(date)
        axs.plot([x], [score[x]], "o", color=INK, ms=4, zorder=5)
        axs.annotate(label, xy=(x, score[x]), xytext=(dx, dy), textcoords="offset points", fontsize=FS_NOTE,
                     color=INK, ha="center", va="center")
    axs.xaxis.set_major_locator(mdates.MonthLocator())
    axs.xaxis.set_major_formatter(mdates.DateFormatter("%b"))
    axs.set_xlabel("2007")
    title(fig, 0.115, 0.925, "After the vote: the Dow and the score, June to December 2007")
    save(fig, "cs-c8_after-the-vote-2007")


# ---------------------------------------------------------------- CS9 six signals through the same test
def fig_six_signals():
    """The edge of six signals over chance, in percentage points: after the signal, and after the swing back is
    taken out (measured against days on which the market had already moved just as far). The numbers come from
    the analysis of the newsletter's record (8 November 2026), decided calls, both sides together. The consensus
    calls' left bar shows the chapter's number, +11 (77 against 66 percent, all decided calls); the matched test's
    table on the companion page gives +12, because it leaves out the bars around each call."""
    rows = [("Consensus calls", 11, 8), ("RSI", 13, 2), ("Stochastic", 8, 1),
            ("MACD", 6, 1), ("Bollinger Bands", 6, -2), ("200-day average", 5, -3)]
    fig = plt.figure(figsize=(W, H_SINGLE))
    axl = fig.add_axes([0.30, 0.16, 0.30, 0.58])
    axr = fig.add_axes([0.67, 0.16, 0.30, 0.58])
    y = np.arange(len(rows))[::-1]
    for ax, k, ttl in ((axl, 1, "Against an ordinary day"), (axr, 2, "Against days that had\nalready moved as far")):
        vals = [r[k] for r in rows]
        ax.axhspan(y[0] - 0.5, y[0] + 0.5, color=SPAN, lw=0, zorder=0)
        ax.barh(y, vals, color=[BLUE if i == 0 else GRAY for i in range(len(rows))], height=0.6, zorder=3)
        ax.axvline(0, color=INK2, lw=0.8, zorder=2)
        for yi, v in zip(y, vals):
            ax.text(v + (0.6 if v >= 0 else -0.6), yi, f"{v:+d}", va="center", ha="left" if v >= 0 else "right",
                    fontsize=FS_TICK, color=INK, zorder=4)
        ax.set_xlim(-7, 19)
        ax.set_ylim(-0.6, len(rows) - 0.4)
        ax.set_xticks([-5, 0, 5, 10, 15])
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.tick_params(axis="y", length=0)
        ax.set_xlabel("percentage points over chance")
        ax.text(0, 1.03, ttl, transform=ax.transAxes, ha="left", va="bottom", fontsize=FS, fontweight="bold", color=INK, linespacing=1.1)
    axl.set_yticks(y)
    axl.set_yticklabels([r[0] for r in rows], fontsize=FS)
    axl.get_yticklabels()[0].set_fontweight("bold")
    axl.get_yticklabels()[0].set_color(BLUE)
    title(fig, 0.03, 0.905, "Six signals through the same test")
    save(fig, "cs-c9_six-signals")


# ---------------------------------------------------------------- CS10 the dial of the application
def fig_dial():
    """The score as the application shows it: a half dial from -100 to +100 in a sailor's words, the needle at
    +87 (the reading of the author's screenshot of 9 November 2026), the two camps above it."""
    score, down, up = 87, 0.0, 6.8
    fig = plt.figure(figsize=(W, H_SINGLE))
    ax = fig.add_axes([0.08, 0.06, 0.84, 0.70])
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-0.42, 1.22)
    ax.set_aspect("equal")
    ax.axis("off")
    ang = lambda v: 90 - 0.9 * v
    zones = [(-100, -60, AMBER, "STRONG\nHEADWIND", BG), (-60, -20, AMBER_T1, "HEADWIND", INK2),
             (-20, 20, GRID, "CROSSWINDS", INK2), (20, 60, BLUE_T1, "TAILWIND", INK2),
             (60, 100, BLUE, "STRONG\nTAILWIND", BG)]
    for lo, hi, col, label, tcol in zones:
        ax.add_patch(Wedge((0, 0), 1.0, ang(hi), ang(lo), width=0.36, facecolor=col, edgecolor=BG, lw=1.5, zorder=2))
        mid = (lo + hi) / 2
        t = np.radians(ang(mid))
        ax.text(0.82 * np.cos(t), 0.82 * np.sin(t), label, ha="center", va="center", rotation=ang(mid) - 90,
                rotation_mode="anchor", fontsize=7.5, fontweight="bold", color=tcol, linespacing=1.05, zorder=4)
    for v in (-100, -50, 0, 50, 100):
        t = np.radians(ang(v))
        ax.plot([1.0 * np.cos(t), 1.05 * np.cos(t)], [1.0 * np.sin(t), 1.05 * np.sin(t)], color=INK2, lw=0.8)
        ax.text(1.14 * np.cos(t), 1.14 * np.sin(t), f"{v:+d}" if v else "0", ha="center", va="center",
                fontsize=FS_TICK, color=INK2)
    t = np.radians(ang(score))
    ax.add_patch(FancyArrowPatch((0, 0), (0.60 * np.cos(t), 0.60 * np.sin(t)), arrowstyle="-|>",
                                 mutation_scale=12, color=INK, lw=1.8, zorder=5))
    ax.plot([0], [0], "o", color=INK, ms=6, zorder=6)
    ax.text(0, -0.10, f"{score:+d}", ha="center", va="top", fontsize=16, fontweight="bold", color=BLUE)
    # the two camps, as the application lists them above the dial
    axb = fig.add_axes([0.20, 0.80, 0.60, 0.13])
    axb.set_xlim(0, 10)
    axb.set_ylim(-0.7, 1.7)
    axb.axis("off")
    for yi, label, val, col, tint in ((1, "Downward", down, AMBER, AMBER_T2), (0, "Upward", up, BLUE, BLUE_T2)):
        axb.barh(yi, 10, height=0.5, color=tint, lw=0, zorder=1)
        axb.barh(yi, val, height=0.5, color=col, lw=0, zorder=2)
        axb.text(-0.3, yi, label, ha="right", va="center", fontsize=FS_TICK, color=col, fontweight="bold")
        axb.text(10.3, yi, f"{val:.1f}", ha="left", va="center", fontsize=FS_TICK, color=INK)
    fig.text(0.5, 0.955, "Cycle Consensus Index", ha="center", va="bottom", fontsize=FS_TITLE, fontweight="bold", color=INK)
    fig.text(0.5, 0.03, "Cycle phase alignment: a market condition, not a price forecast", ha="center", va="bottom",
             fontsize=FS_NOTE, color=MUTED, style="italic")
    save(fig, "cs-c10_dial")


# ---------------------------------------------------------------- CS11 the evening of 19 July 2007, an illustration
def fig_front_page():
    """A newspaper-like page for the evening of 19 July 2007: the headline "Dow 14,000" and the Dow's chart below it.
    An illustration: the masthead is invented and is no real paper's, the body columns
    are gray bars and no text, and the only data on the page are the real daily closes of the Dow."""
    path = os.path.join(BASE, "data", "reading_2007-07-19.json")
    if not os.path.exists(path):
        print("skipped cs-c11_front-page (run fetch_readings.py first)")
        return
    with open(path, encoding="utf-8") as f:
        d = json.load(f)
    wx = [dt.date.fromisoformat(x) for x, _ in d["window"]]
    wy = [y for _, y in d["window"]]
    serif = "DejaVu Serif"
    paper = "#f6f3ea" if THEME == "print" else BG
    fig = plt.figure(figsize=(W, H_PANEL))
    page = fig.add_axes([0.04, 0.03, 0.92, 0.94])
    page.set_xlim(0, 1)
    page.set_ylim(0, 1)
    page.set_facecolor(paper)
    page.set_xticks([])
    page.set_yticks([])
    for sp in page.spines.values():
        sp.set_visible(True)
        sp.set_color(AXIS)
        sp.set_linewidth(0.8)
    page.text(0.5, 0.945, "THE MARKET EVENING", ha="center", va="center", fontfamily=serif, fontsize=17,
              fontweight="bold", color=INK)
    page.plot([0.04, 0.96], [0.905, 0.905], color=INK, lw=1.4)
    page.plot([0.04, 0.96], [0.868, 0.868], color=INK, lw=0.6)
    page.text(0.04, 0.887, "Thursday, July 19, 2007", ha="left", va="center", fontfamily=serif, fontsize=FS_NOTE, color=INK2)
    page.text(0.96, 0.887, "An illustration for this book", ha="right", va="center", fontfamily=serif,
              fontsize=FS_NOTE, style="italic", color=INK2)
    page.text(0.5, 0.775, "DOW 14,000", ha="center", va="center", fontfamily=serif, fontsize=40, fontweight="bold", color=INK)
    page.text(0.5, 0.675, "The Dow Jones Industrial Average closes above 14,000 for the first time",
              ha="center", va="center", fontfamily=serif, fontsize=9, style="italic", color=INK)
    page.plot([0.04, 0.96], [0.64, 0.64], color=INK, lw=0.6)
    # the chart: the real closes, from the low of October 2002 to that Thursday
    ax = fig.add_axes([0.16, 0.27, 0.72, 0.30])
    ax.set_facecolor(paper)
    ax.plot(wx, wy, color=INK, lw=0.9)
    ax.plot([wx[-1]], [wy[-1]], "o", color=INK, ms=4)
    ax.axhline(14000, color=MUTED, lw=0.6, ls=(0, (4, 3)))
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.set_xlim(wx[0], wx[-1] + dt.timedelta(days=45))
    ax.set_ylim(7000, 14800)
    ax.tick_params(labelsize=FS_TICK)
    for lab in ax.get_xticklabels() + ax.get_yticklabels():
        lab.set_fontfamily(serif)
    ax.set_title("Dow Jones Industrial Average, daily closes, October 2002 to July 19, 2007", fontfamily=serif,
                 fontsize=FS_NOTE, color=INK2, loc="left", pad=4)
    # the columns below the chart: gray bars in place of text, nothing to read and nothing invented
    rng = np.random.default_rng(14000)
    for c in range(3):
        x0 = 0.04 + c * 0.315
        for r in range(7):
            y = 0.205 - r * 0.026
            w = 0.29 * (1.0 if r < 6 else rng.uniform(0.35, 0.8))
            page.plot([x0, x0 + w], [y, y], color=GRID, lw=2.6, solid_capstyle="butt")
    print(f"  the last close on the page: {wy[-1]:,.2f} on {wx[-1]}; {len(wy)} closes")
    save(fig, "cs-c11_front-page")


if __name__ == "__main__":
    fig_front_page()
    fig_trap()
    fig_two_camps()
    fig_bands()
    fig_scale()
    fig_reading("2007-07-19", "cs-c5_2007-top", "19 July 2007: the score at -80 while the Dow made new highs",
                [("2007-07-19", "19 Jul 2007: the vote, -80", -100, 30), ("2007-10-09", "peak, 9 Oct 2007", 44, 20),
                 ("2009-03-09", "low, 9 Mar 2009: 6,547", -130, 6)], dots=["2007-10-09"])
    fig_walk_2007()
    fig_reading("2009-03-05", "cs-c6_2009-bottom", "5 March 2009: the score at +87, four days before the low",
                [("2009-03-09", "low, 9 Mar 2009: 6,547", 68, -2), ("2014-07-03", "above 17,000, 3 Jul 2014", -56, 12)])
    fig_reading("2017-06-12", "cs-c7_quiet-score-2017", "12 June 2017: a quiet score, and the trend went on",
                [("2018-01-26", "26,617 on 26 Jan 2018", -110, 0)])
    fig_six_signals()
    fig_dial()
