"""The figures of "What the cycles saw in chips", drawn at the size they print.

    python figures.py   -> ../figures/print/fig-chips-01_year.png          5.4 x 5.4 in (the year, the two windows, the score, the cycles per camp)
                           ../figures/print/fig-chips-02_three-tops.png    5.4 x 5.0 in (three cycles as of 8 June 2026, each to its next low)
                           ../figures/print/fig-chips-03_composite.png     5.4 x 5.0 in (the composite of the five cycles as of 8 June 2026)
                           ../figures/print/fig-chips-04_eighty-days.png   5.4 x 5.0 in (the 80-day cycle, measured again after each turn)

The first figure has a third panel, the number of cycles in the bearish and in the bullish camp of the vote, day
by day. The composite of the five cycles of 8 June 2026 is a figure of its own, drawn as far as the newsletter's
chart of that day drew it. The closes run to 24 December 2026.

Nothing is computed here. The closes come from the data route of the cycles API (fetch_closes.py), the score day
by day from its consensus route on the window that returns the newsletter's published readings
(chips_consensus.py --bars 1150), the single cycles and the cyclic RSI from the Cycle Explorer and the cyclic RSI
route (chips_series.py), the composite from the composite route (chips_composite.py). A cycle is shown at the size of its own swing (divided by its largest value on the stretch drawn),
so that cycles of different amplitude can stand in one panel. The time axis runs in trading days, so a cycle
measured in bars is drawn as the smooth wave it is.

Book size: the canvas is the text width of the page, 5.4 inches; 300 dpi; the fonts are the printed sizes (ticks
and annotations 8 pt, titles 10 pt, nothing below 7.5 pt). Color on white, checked in grayscale: the amber of
the ceiling side and the blue of the floor side differ in lightness.
"""
import json
import os
from datetime import date, timedelta

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker
from matplotlib import font_manager as fm

from cyclesiq import DATA, closes
from theme import AMBER, AXIS, BG, BLUE, GRAY, GRID, INK, INK2, MUTED, OUT_DIR, SPAN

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
    "axes.titlesize": 10, "axes.titlecolor": INK, "axes.labelsize": 8,
})
WIDTH, WITH_PANEL, DPI = 5.4, 5.0, 300
TOP, FLOOR = AMBER, BLUE                      # the ceiling side in amber, the floor side in blue
D = date.fromisoformat

PX = {D(d): c for d, c in closes()}


def calendar():
    """The trading days of the saved closes from 2026 on, carried forward on weekdays into 2027."""
    days = [k for k in sorted(PX) if k >= date(2026, 1, 2)]
    d = days[-1]
    while d < date(2027, 3, 31):
        d += timedelta(days=1)
        if d.weekday() < 5:
            days.append(d)
    return days


CAL = calendar()
POS = {d: i for i, d in enumerate(CAL)}


def P(day):
    """The place of a day on the axis: its number among the trading days (a day without a session counts as
    the next one)."""
    if isinstance(day, str):
        day = D(day)
    while day not in POS:
        day += timedelta(days=1)
    return POS[day]


def series(a, b):
    ks = [k for k in sorted(PX) if D(a) <= k <= D(b)]
    return [P(k) for k in ks], [PX[k] for k in ks]


def months(ax, a, b, year_on_first=False):
    a, b = D(a), D(b)
    firsts = [d for i, d in enumerate(CAL) if a <= d <= b and i > 0 and CAL[i - 1].month != d.month]
    ax.set_xticks([P(d) for d in firsts])
    ax.set_xticklabels([f"{d:%b}" for d in firsts])
    ax.set_xlim(P(a), P(b))


def label(ax, xy, text, color, at, fontsize=8, ha="center"):
    """A label in free space at `at` (day, value), joined to the point xy (day, value) by a thin leader line."""
    ax.annotate(text, (P(xy[0]), xy[1]), xytext=(P(at[0]), at[1]), textcoords="data", ha=ha, va="center",
                fontsize=fontsize, color=color, linespacing=1.15,
                arrowprops=dict(arrowstyle="-", color=AXIS, lw=0.6, shrinkA=0, shrinkB=3),
                bbox=dict(boxstyle="round,pad=0.15", fc=BG, ec="none", alpha=0.9), zorder=6)


def mark(ax, day, text, color, at, ha="center"):
    """A dot on the close of a day, with its label."""
    ax.plot([P(day)], [PX[D(day)]], "o", ms=4.5, color=color, mec=BG, mew=0.8, zorder=5)
    label(ax, (day, PX[D(day)]), text, color, at, ha=ha)


def thousands(ax):
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}"))


def two_panels(ratio):
    fig, (ax, bx) = plt.subplots(2, 1, figsize=(WIDTH, WITH_PANEL), sharex=True,
                                 gridspec_kw=dict(height_ratios=ratio))
    return fig, ax, bx


def save(fig, name):
    fig.subplots_adjust(left=0.125, right=0.985, top=0.94, bottom=0.05, hspace=0.07)
    fig.savefig(os.path.join(OUT, name), dpi=DPI)
    plt.close(fig)
    print("saved", name)


def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def cycle_points(rec, first, last):
    """The API's cycle of one scan between two days, as (place on the axis, value at the size of its swing)."""
    pts = [(P(d), c) for d, c in zip(rec["dates"], rec["cycle"]) if c is not None and D(first) <= D(d) <= D(last)]
    size = max(abs(c) for _, c in pts)
    return [(x, c / size) for x, c in pts]


# ---------------------------------------------------------------- SX1: the year, the windows, the score, the camps
def year():
    a, b = "2026-03-02", "2026-12-24"
    x, y = series(a, b)
    recs = {D(r["date"]): r for r in load("chips_consensus_1150.json")}
    days = [k for k in sorted(recs) if D(a) <= k <= D(b)]
    sx, sy = [P(k) for k in days], [recs[k]["score"] for k in days]
    bear = [len(recs[k]["toppingCycles"]) + len(recs[k]["fallingCycles"]) for k in days]
    bull = [len(recs[k]["bottomingCycles"]) + len(recs[k]["risingCycles"]) for k in days]
    fig, (ax, bx, cx) = plt.subplots(3, 1, figsize=(WIDTH, 5.4), sharex=True,
                                     gridspec_kw=dict(height_ratios=(3, 1.45, 1.05)))
    ax.set_title("The chip index (PHLX Semiconductor) in 2026", loc="left", pad=6)
    ax.set_ylabel("Index")
    for s, e in (("2026-05-07", "2026-07-17"), ("2026-11-05", "2026-12-24")):
        for axis in (ax, bx, cx):
            axis.axvspan(P(s), P(e), color=SPAN, zorder=1)
    ax.text(P("2026-06-12"), 15250, "window of the ceiling", color=MUTED, fontsize=7.5, ha="center", va="center")
    ax.text(P("2026-11-23"), 15250, "window of\nthe floor", color=MUTED, fontsize=7.5, ha="center", va="center",
            linespacing=1.15)
    ax.plot(x, y, color=INK2, lw=0.9, zorder=3)
    mark(ax, "2026-03-30", "30 Mar: the low, 7,142", INK, ("2026-04-10", 6450), ha="left")
    mark(ax, "2026-06-22", "22 Jun: the high, 14,635", INK, ("2026-07-22", 14750), ha="left")
    mark(ax, "2026-07-29", "29 Jul", INK, ("2026-07-29", 9400))
    mark(ax, "2026-10-06", "6 Oct: a lower high", INK, ("2026-10-02", 13950))
    mark(ax, "2026-11-20", "20 Nov:\n8,409", INK, ("2026-10-23", 7900))
    ax.set_ylim(6000, 15800)
    thousands(ax)
    bx.plot(sx, sy, color=INK2, lw=0.8, zorder=3)
    bx.fill_between(sx, sy, -60, where=[v <= -60 for v in sy], color=TOP, alpha=0.75, lw=0, zorder=2,
                    interpolate=True)
    bx.fill_between(sx, sy, 60, where=[v >= 60 for v in sy], color=FLOOR, alpha=0.75, lw=0, zorder=2,
                    interpolate=True)
    for level in (-60, 60):
        bx.axhline(level, color=AXIS, lw=0.7, ls=(0, (4, 3)), zorder=1)
    bx.text(P("2026-05-12"), 68, "my bar on the floor side", color=FLOOR, fontsize=7.5, va="bottom")
    bx.text(P("2026-08-06"), -68, "my bar on the ceiling side", color=TOP, fontsize=7.5, va="top")
    bx.set_ylim(-118, 118)
    bx.set_yticks([-100, -60, 0, 60, 100])
    bx.set_ylabel("Consensus score")
    cx.bar(sx, bull, width=1.0, color=FLOOR, alpha=0.85, lw=0, zorder=3)
    cx.bar(sx, [-v for v in bear], width=1.0, color=TOP, alpha=0.85, lw=0, zorder=3)
    cx.axhline(0, color=AXIS, lw=0.7, zorder=4)
    cx.text(P("2026-03-05"), 4.7, "cycles in the bullish camp", color=FLOOR, fontsize=7.5, va="center")
    cx.text(P("2026-08-21"), -4.7, "cycles in the bearish camp", color=TOP, fontsize=7.5, va="center")
    cx.annotate("8 June: five cycles", (P("2026-06-09"), -5.0), xytext=(P("2026-06-18"), -4.7), ha="left",
                va="center", fontsize=7.5, color=INK, zorder=6,
                arrowprops=dict(arrowstyle="-", color=INK2, lw=0.6, shrinkA=1, shrinkB=1),
                bbox=dict(boxstyle="round,pad=0.12", fc=BG, ec="none", alpha=0.9))
    cx.set_ylim(-5.9, 5.9)
    cx.set_yticks([-5, -3, -1, 1, 3, 5])
    cx.set_yticklabels(["5", "3", "1", "1", "3", "5"])
    cx.set_ylabel("Cycles")
    months(cx, a, b)
    fig.align_ylabels((ax, bx, cx))
    save(fig, "fig-chips-01_year.png")


# ---------------------------------------------------------------- SX2: three cycles at their tops on 8 June
def three_tops():
    scan = "2026-06-08"
    a, b = "2026-03-02", "2026-11-13"
    x, y = series(a, "2026-10-30")
    recs = [r for r in load("chips_series.json")["explorer"] if r["day"] == scan]
    fig, ax, bx = two_panels((2.3, 2.2))
    ax.set_title("Three cycles behind the reading of 8 June 2026", loc="left", pad=6)
    ax.set_ylabel("Index")
    ax.plot(*zip(*[(k, v) for k, v in zip(x, y) if k <= P(scan)]), color=INK2, lw=0.9, zorder=3)
    ax.plot(*zip(*[(k, v) for k, v in zip(x, y) if k >= P(scan)]), color=GRAY, lw=0.9, zorder=2)
    ax.text(P("2026-08-24"), 14300, "what came after", color=MUTED, fontsize=7.5, ha="center")
    mark(ax, "2026-07-29", "29 Jul", INK, ("2026-07-29", 9300))
    mark(ax, "2026-09-14", "14 Sep", INK, ("2026-09-14", 10000))
    ax.set_ylim(6000, 15800)
    thousands(ax)
    for axis in (ax, bx):
        axis.axvline(P(scan), color=INK, lw=0.8, ls=":", zorder=2)
    ax.text(P(scan) - 3, 6500, "8 June 2026:\nthe scan", color=INK, fontsize=7.5, ha="right", va="bottom",
            linespacing=1.15)
    rows = {"80": 2.6, "120": 0.0, "185": -2.6}
    for r in recs:
        base, low = rows[r["band"]], D(r["turns"]["nextlow"])
        pts = [(k, base + v) for k, v in cycle_points(r, a, r["turns"]["nextlow"])]
        solid = [p for p in pts if p[0] <= P(scan)]
        dashed = [p for p in pts if p[0] >= P(scan)]
        bx.plot(*zip(*solid), color=TOP, lw=1.3, zorder=3)
        bx.plot(*zip(*dashed), color=TOP, lw=1.1, ls=(0, (3, 2)), zorder=3)
        bx.plot([dashed[-1][0]], [dashed[-1][1]], "o", ms=4.5, color=FLOOR, mec=BG, mew=0.8, zorder=5)
        bx.text(dashed[-1][0] + 4, dashed[-1][1] + 0.15, f"next low:\n{low.day} {low:%b}", color=FLOOR,
                fontsize=7.5, va="center", linespacing=1.15)
        bx.text(P("2026-03-05"), base + 1.05, f"{r['length']:.0f} days", color=INK2, fontsize=8, va="center")
    bx.axvspan(P("2026-05-26"), P("2026-06-10"), color=SPAN, zorder=1)
    bx.text(P("2026-05-22"), 4.3, "the three tops", color=MUTED, fontsize=7.5, ha="right", va="center")
    bx.set_ylim(-4.2, 4.9)
    bx.set_yticks([])
    bx.set_ylabel("The cycles")
    months(bx, a, b)
    save(fig, "fig-chips-02_three-tops.png")


# ---------------------------------------------------------------- SX3: the composite of the five cycles, 8 June
def composite():
    scan = "2026-06-08"
    a, b = "2026-03-02", "2026-12-24"
    x, y = series(a, b)
    c = load("chips_composite.json")
    last = c["barsAnalysed"] - 1
    pts = [(P(d), v) for d, v in zip(c["dates"], c["composite"]) if D(a) <= D(d) <= D(b)]
    turns = {c["dates"][last + t["barsFromLast"]]: t for t in c["turningPoints"]
             if 0 <= last + t["barsFromLast"] < len(c["dates"])}
    fig, ax, bx = two_panels((2.5, 2.0))
    ax.set_title("The composite of the five cycles, as of 8 June 2026", loc="left", pad=6)
    ax.set_ylabel("Index")
    ax.plot(*zip(*[(k, v) for k, v in zip(x, y) if k <= P(scan)]), color=INK2, lw=0.9, zorder=3)
    ax.plot(*zip(*[(k, v) for k, v in zip(x, y) if k >= P(scan)]), color=GRAY, lw=0.9, zorder=2)
    ax.text(P("2026-09-11"), 14300, "what came after", color=MUTED, fontsize=7.5, ha="center")
    mark(ax, "2026-06-22", "22 Jun:\nthe high", INK, ("2026-07-14", 15000), ha="left")
    mark(ax, "2026-07-29", "29 Jul", INK, ("2026-07-17", 9300))
    mark(ax, "2026-11-20", "20 Nov", INK, ("2026-11-30", 7300))
    ax.set_ylim(6000, 15800)
    thousands(ax)
    for axis in (ax, bx):
        axis.axvline(P(scan), color=INK, lw=0.8, ls=":", zorder=2)
    ax.text(P(scan) - 3, 6500, "8 June 2026:\nthe issue", color=INK, fontsize=7.5, ha="right", va="bottom",
            linespacing=1.15)
    solid = [p for p in pts if p[0] <= P(scan)]
    dashed = [p for p in pts if p[0] >= P(scan)]
    bx.plot(*zip(*solid), color=TOP, lw=1.3, zorder=3)
    bx.plot(*zip(*dashed), color=TOP, lw=1.1, ls=(0, (3, 2)), zorder=3)
    size = max(abs(v) for _, v in pts)
    lows = [d for d in sorted(turns) if turns[d]["kind"] == "bottom" and D(scan) < D(d) <= D("2026-11-15")]
    for d, name in zip(lows, ("first low", "deeper low")):
        day, v = D(d), turns[d]["value"]
        bx.plot([P(d)], [v], "o", ms=4.5, color=FLOOR, mec=BG, mew=0.8, zorder=5)
        bx.text(P(d), v - 0.14 * size, f"{name}:\n{day.day} {day:%b}", color=FLOOR, fontsize=7.5, ha="center",
                va="top", linespacing=1.15, zorder=6,
                bbox=dict(boxstyle="round,pad=0.15", fc=BG, ec="none", alpha=0.9))
        for axis in (ax, bx):
            axis.axvline(P(d), color=FLOOR, lw=0.7, ls=":", zorder=1)
    bx.text(P("2026-03-05"), 1.18 * size, "the five cycles added up", color=INK2, fontsize=8, va="center")
    bx.text(P("2026-08-12"), 1.12 * size, "dashed: the line ahead," + "\n" + "as drawn that day", color=TOP, fontsize=7.5,
            va="center", linespacing=1.15)
    bx.set_ylim(-1.25 * size, 1.4 * size)
    bx.set_yticks([])
    bx.set_ylabel("The composite")
    months(bx, a, b)
    save(fig, "fig-chips-03_composite.png")


# ---------------------------------------------------------------- SX4: the 80-day cycle, measured after each turn
def eighty_days():
    a, b = "2026-03-02", "2026-12-24"
    x, y = series(a, b)
    ex = {r["day"]: r for r in load("chips_series.json")["explorer"] if r["band"] == "80"}
    fig, ax, bx = two_panels((2.6, 1.9))
    ax.set_title("The 80-day cycle of the chip index in 2026", loc="left", pad=6)
    ax.set_ylabel("Index")
    ax.plot(x, y, color=INK2, lw=0.9, zorder=3)
    mark(ax, "2026-03-30", "30 Mar", INK, ("2026-03-30", 6350))
    mark(ax, "2026-06-22", "22 Jun", INK, ("2026-06-22", 15400))
    mark(ax, "2026-07-29", "29 Jul", INK, ("2026-07-29", 9500))
    mark(ax, "2026-10-06", "6 Oct", INK, ("2026-10-06", 14050))
    mark(ax, "2026-11-20", "20 Nov", INK, ("2026-11-05", 7700))
    ax.set_ylim(5800, 15900)
    thousands(ax)
    # the scan day, the turn the piece starts from, the next turn it names, the kind of that turn
    pieces = [("2026-04-07", None, "nexttop", "top"), ("2026-06-26", "lasttop", "nextlow", "low"),
              ("2026-07-31", "lastlow", "nexttop", "top"), ("2026-10-09", "lasttop", "nextlow", "low")]
    for day, start, end, kind in pieces:
        r = ex[day]
        last = D(r["turns"][end])
        pts = cycle_points(r, r["turns"][start] if start else a, r["turns"][end])
        solid = [p for p in pts if p[0] <= P(day)]
        dashed = [p for p in pts if p[0] >= P(day)]
        bx.plot(*zip(*solid), color=INK2, lw=1.3, zorder=3)
        bx.plot(*zip(*dashed), color=INK2, lw=1.1, ls=(0, (3, 2)), zorder=3)
        bx.plot([P(day)], [dashed[0][1]], "v", ms=5, color=INK, mec=BG, mew=0.6, zorder=5)
        color = TOP if kind == "top" else FLOOR
        bx.plot([dashed[-1][0]], [dashed[-1][1]], "o", ms=4.5, color=color, mec=BG, mew=0.8, zorder=5)
        bx.text(dashed[-1][0], dashed[-1][1] + (0.22 if kind == "top" else -0.22), f"{kind}: {last.day} {last:%b}",
                color=color, fontsize=7.5, ha="center", va="bottom" if kind == "top" else "top", zorder=6,
                bbox=dict(boxstyle="round,pad=0.15", fc=BG, ec="none", alpha=0.9))
        for axis in (ax, bx):
            axis.axvline(dashed[-1][0], color=color, lw=0.7, ls=":", zorder=1)
    bx.plot([], [], "v", ms=5, color=INK, mec=BG, mew=0.6, ls="none", label="the day of the scan")
    bx.plot([], [], color=INK2, lw=1.1, ls=(0, (3, 2)), label="carried to the next turn only")
    bx.legend(loc="lower left", fontsize=7.5, frameon=False, ncol=2, handlelength=2.2, borderaxespad=0.2)
    bx.set_ylim(-2.3, 1.8)
    bx.set_yticks([])
    bx.set_ylabel("The 80-day cycle")
    months(bx, a, b)
    save(fig, "fig-chips-04_eighty-days.png")


if __name__ == "__main__":
    year()
    three_tops()
    composite()
    eighty_days()
