"""The figures of "The morning before the move", drawn at the size they print.

    python figures.py   -> ../figures/print/fig-cip-01_oil-forecast.png   5.4 x 5.0 in (price, the projected wave below)
                           ../figures/print/fig-cip-02_oil-readings.png   5.4 x 5.0 in (price with the readings, the wave with the headlines below)
                           ../figures/print/fig-cip-03_silver.png         5.4 x 3.2 in (the fall, the floor, the rise)
                           ../figures/print/fig-cip-04_financials.png     5.4 x 3.2 in (floor and ceiling)
                           ../figures/print/fig-cip-05_euro.png           5.4 x 3.2 in
                           ../figures/print/fig-cip-07_first-count.png    5.4 x 3.2 in (paired bars; three variants go to ../figures/proposals/)
                           ../figures/print/fig-cip-06_seventy-seven.png  5.4 x 3.2 in
                           ../figures/print/fig-cip-08_six-signals.png    5.4 x 3.2 in

The silver and the Financials figures carry the marks of the author's own two pictures, drawn here by script:
the fall, the floor, the rise, the ceiling.

Nothing is computed here. The readings (issue date, score, cRSI state) are typed in from the published posts of
the newsletter (research.marketzeitgeist.com), the projected turn dates of the oil scan from this chapter's
method page (method-and-numbers.md), and the headlines of the spring of 2026 from the chapter's References. The
projected wave of figures 1 and 2 is a cosine drawn through the three projected dates. Data: WTI crude from
FRED (DCOILWTICO; you save it as data/DCOILWTICO.csv, see the README), the silver futures, the Euro FX futures
and the S&P 500 Financials from the cycles API (fetch_closes.py). Each reading's mark stands on the last close
the reading knew, the close before its issue went out; the dots without a reading are price facts on their own
day.

Book size: the canvas is the text width of the page, 5.4 inches; 300 dpi; the fonts are the printed sizes
(ticks and annotations 8 pt, titles 10 pt, nothing below 7.5 pt). Color on white, checked in grayscale: the
amber of the topping readings and the blue of the floor readings differ in lightness.
"""
import csv
import json
import math
import os
from datetime import date, timedelta

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib import font_manager as fm

from theme import BG, INK, INK2, MUTED, GRID, AXIS, AMBER, BLUE, GRAY, SPAN, OUT_DIR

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
WIDTH, SINGLE, WITH_PANEL = 5.4, 3.2, 5.0
DPI = 300
TOP, FLOOR = AMBER, BLUE          # topping readings in amber, floor readings in blue
WTI = os.path.join(BASE, "data", "DCOILWTICO.csv")      # FRED's public series, saved by you (see the README)
SCAN, PEAK, PERIOD = date(2025, 11, 24), date(2026, 4, 8), 157   # the oil scan, its projected high, the cycle


def load(path):
    """A two-column csv (date, close); FRED's missing values '.' are skipped."""
    out = {}
    with open(path, encoding="utf-8") as f:
        for r in csv.reader(f):
            if r and r[0][:2] == "20" and r[1] not in ("", "."):
                out[date.fromisoformat(r[0])] = float(r[1])
    return out


def series(d, a, b):
    ks = [k for k in sorted(d) if a <= k <= b]
    return ks, [d[k] for k in ks]


def close_on(d, day):
    """The close of the day, or of the last trading day before it (weekend issues)."""
    for back in range(0, 6):
        k = day - timedelta(days=back)
        if k in d:
            return k, d[k]
    raise KeyError(day)


def months(ax):
    ax.xaxis.set_major_locator(mdates.MonthLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b"))


def label(ax, xy, text, color, at, fontsize=8):
    """A label in free space at `at` (date, value), joined to the point xy by a thin leader line."""
    ax.annotate(text, xy, xytext=at, textcoords="data", ha="center", va="center",
                fontsize=fontsize, color=color, linespacing=1.15,
                arrowprops=dict(arrowstyle="-", color=AXIS, lw=0.6, shrinkA=0, shrinkB=3),
                bbox=dict(boxstyle="round,pad=0.15", fc=BG, ec="none", alpha=0.9), zorder=6)


def mark(ax, d, day, text, color, at):
    """A dot on the close of the day the issue went out, with its label."""
    k, c = close_on(d, day)
    ax.plot([k], [c], "o", ms=4.5, color=color, mec=BG, mew=0.8, zorder=5)
    label(ax, (k, c), text, color, at)


def known(d, issue):
    """The last close a reading knew: the last trading day before the day its issue went out."""
    for back in range(1, 7):
        k = issue - timedelta(days=back)
        if k in d:
            return k
    raise KeyError(issue)


def call(ax, d, issue, text, color, at):
    """A reading's mark, on the last close it knew."""
    mark(ax, d, known(d, issue), text, color, at)


def vline(ax, day, text, color, y, ls=":", ha="left"):
    ax.axvline(day, color=color, lw=0.8, ls=ls, zorder=2)
    ax.text(day + timedelta(days=2 if ha == "left" else -2), y, text, color=color, fontsize=7.5, ha=ha,
            va="top", linespacing=1.15)


def save(fig, name):
    fig.tight_layout(pad=0.4)
    fig.savefig(os.path.join(OUT, name), dpi=DPI)
    plt.close(fig)
    print("saved", name)


def wave_panel(ax, d, a, b):
    """The projected 157-day wave in bar time (trading days), high on the bar of 8 April 2026, carried forward
    from the scan; faint over the window before it. Returns a function day -> wave value."""
    days = sorted(d)
    pos = {k: i for i, k in enumerate(days)}
    peak = pos[PEAK]

    def w(day):
        return math.cos(2 * math.pi * (pos[day] - peak) / PERIOD)

    xs = [k for k in days if SCAN <= k <= b]
    ax.plot(xs, [w(k) for k in xs], color=BLUE, lw=1.2, zorder=3)
    xb = [k for k in days if a <= k <= SCAN]
    ax.plot(xb, [w(k) for k in xb], color=BLUE, lw=0.9, alpha=0.35, zorder=3)
    ax.set_yticks([])
    return w


# ---------------------------------------------------------------- CP1: the oil forecast and the three turns
def oil_forecast():
    d = load(WTI)
    a, b = date(2025, 10, 1), date(2026, 8, 31)
    x, y = series(d, a, b)
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(WIDTH, WITH_PANEL), sharex=True,
                                 gridspec_kw=dict(height_ratios=[3, 1.3], hspace=0.08))
    a1.set_title("WTI crude oil: the scan of 24 November 2025 and the three turns", loc="left", pad=6)
    a1.set_ylabel("US dollars per barrel")
    for ax in (a1, a2):
        ax.axvspan(a, SCAN, color=SPAN, zorder=1)
        ax.axvline(SCAN, color=MUTED, lw=0.8, ls="--", zorder=2)
    a1.plot(x, y, color=INK2, lw=1.0, zorder=3)
    a1.text(SCAN - timedelta(days=2), 134, "scan\n24 Nov 2025", color=MUTED, fontsize=7.5, ha="right", va="top",
            linespacing=1.15)
    for day, text in ((date(2025, 12, 12), "projected low\n12 Dec"), (PEAK, "projected high\n8 Apr"),
                      (date(2026, 7, 31), "projected low\n31 Jul")):
        for ax in (a1, a2):
            ax.axvline(day, color=GRAY, lw=0.8, ls=":", zorder=2)
        a1.text(day + timedelta(days=2), 134, text, color=MUTED, fontsize=7.5, ha="left", va="top", linespacing=1.15)
    mark(a1, d, date(2025, 12, 16), "16 Dec: the low, 55.44\ntwo trading days after", INK, (date(2026, 2, 5), 84))
    mark(a1, d, date(2026, 4, 7), "7 Apr: the high, 114.58\none trading day before", INK, (date(2026, 2, 10), 120))
    mark(a1, d, date(2026, 7, 6), "6 Jul: 69.60\nthe lowest close", INK, (date(2026, 6, 1), 60))
    mark(a1, d, date(2026, 8, 5), "5 Aug: 76.78, second low\nthree trading days after", INK, (date(2026, 7, 20), 106))
    a1.set_ylim(45, 136)
    wave_panel(a2, d, a, b)
    a2.set_ylim(-1.5, 1.9)
    a2.set_ylabel("projection")
    a2.text(date(2025, 12, 1), 1.55, "the 157-day cycle, carried forward from the scan", color=BLUE, fontsize=7.5,
            ha="left")
    months(a2)
    a1.set_xlim(a, b)
    save(fig, "fig-cip-01_oil-forecast.png")


# ---------------------------------------------------------------- CP2: the readings, and the news on the cycle
def oil_readings():
    d = load(WTI)
    a, b = date(2025, 10, 1), date(2026, 8, 31)
    x, y = series(d, a, b)
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(WIDTH, WITH_PANEL), sharex=True,
                                 gridspec_kw=dict(height_ratios=[2.3, 1.9], hspace=0.08))
    a1.set_title("WTI crude oil: the newsletter's readings, and the news on the cycle", loc="left", pad=6)
    a1.set_ylabel("US dollars per barrel")
    for ax in (a1, a2):
        ax.axvspan(a, SCAN, color=SPAN, zorder=1)
        ax.axvline(SCAN, color=MUTED, lw=0.8, ls="--", zorder=2)
        for day in (date(2025, 12, 12), PEAK, date(2026, 7, 31)):
            ax.axvline(day, color=GRAY, lw=0.8, ls=":", zorder=2)
    a1.plot(x, y, color=INK2, lw=1.0, zorder=3)
    a1.text(SCAN - timedelta(days=2), 134, "scan\n24 Nov 2025", color=MUTED, fontsize=7.5, ha="right", va="top",
            linespacing=1.15)
    for day, text in ((date(2025, 12, 12), "projected low"), (PEAK, "projected high"), (date(2026, 7, 31), "projected low")):
        a1.text(day + timedelta(days=2), 134, text, color=MUTED, fontsize=7.5, ha="left", va="top")
    mark(a1, d, date(2026, 3, 26), "26 Mar: on the\ntopping list", TOP, (date(2026, 1, 25), 101))
    # the reading of the 8 April issue knew the close of 7 April, which is the high of the move
    call(a1, d, date(2026, 4, 8), "8 Apr issue:\n-100, Bull Exit\non the high of 7 Apr", TOP, (date(2026, 2, 8), 119))
    mark(a1, d, date(2026, 4, 17), "17 Apr: 85.91", INK, (date(2026, 5, 25), 66))
    call(a1, d, date(2026, 7, 17), "17 Jul issue: +80\non the bottoming list", FLOOR, (date(2026, 7, 18), 58))
    a1.set_ylim(45, 136)
    # the news on the projected cycle
    w = wave_panel(a2, d, a, b)
    a2.set_ylim(-1.9, 3.3)
    a2.set_ylabel("the news on the cycle")
    news = (
        (date(2026, 2, 27), "28 Feb: the war begins", INK2, (date(2026, 1, 5), 2.85)),
        (date(2026, 3, 11), "11 Mar: Iran: expect 200 dollars", INK2, (date(2026, 1, 5), 2.15)),
        (date(2026, 3, 16), "16 Mar: analysts: 200, perhaps 250", INK2, (date(2026, 1, 5), 1.45)),
        (date(2026, 3, 27), "27 Mar: Macquarie: 40 percent on 200", INK2, (date(2026, 6, 20), 2.85)),
        (date(2026, 4, 7), "7 Apr: the ceasefire, at the top", INK2, (date(2026, 6, 20), 2.15)),
        (known(d, date(2026, 4, 8)), "8 Apr issue: -100, at the ceiling", TOP, (date(2026, 6, 20), 1.45)),
        (known(d, date(2026, 7, 17)), "17 Jul issue: +80, the floor", FLOOR, (date(2026, 5, 20), -1.5)),
    )
    for day, text, color, at in news:
        k, _ = close_on(d, day)
        a2.plot([k], [w(k)], "o", ms=4.5, color=color, mec=BG, mew=0.8, zorder=5)
        label(a2, (k, w(k)), text, color, at, fontsize=7.5)
    months(a2)
    a1.set_xlim(a, b)
    save(fig, "fig-cip-02_oil-readings.png")


# ---------------------------------------------------------------- the marks of the author's own pictures
GREEN, RED = "#1E7A45", "#C4392F"     # his green and red; the arrows also differ by their direction


def arrow(ax, start, end, color):
    """A thick arrow from start to end, both (date, value)."""
    ax.annotate("", xy=end, xytext=start, zorder=6,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=2.2, mutation_scale=13, shrinkA=0, shrinkB=0))


def bowl(ax, x0, x1, bottom, depth, color):
    """A bowl under the price: the floor."""
    n = 40
    span = (x1 - x0).days
    xs = [x0 + timedelta(days=span * i / n) for i in range(n + 1)]
    ys = [bottom + depth * (2 * i / n - 1) ** 2 for i in range(n + 1)]
    ax.plot(xs, ys, color=color, lw=2.2, solid_capstyle="round", zorder=6)


def tick_up(ax, day, y0, y1, color):
    ax.annotate("", xy=(day, y1), xytext=(day, y0), zorder=6,
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.4, mutation_scale=9, shrinkA=0, shrinkB=0))


def months_wide(ax):
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=(1, 3, 5, 7, 9, 11)))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))


# ---------------------------------------------------------------- CP3: silver, the fall, the floor, the rise
def silver():
    """Silver from November 2025 to the end of September 2026 with the marks of the author's picture:
    the fall, the bowl of the floor with the three readings of the score under it, the rise. The readings are
    the newsletter's: on the bottoming list from 26 June to 4 July, again on 1 August, +100 on 9 August."""
    d = load(os.path.join(BASE, "data", "SILVER-FUT.csv"))
    a, b = date(2025, 11, 3), date(2026, 9, 30)
    x, y = series(d, a, b)
    x, y = zip(*[(k, v) for k, v in zip(x, y) if k.weekday() < 5])      # no bars of days without a session
    fig, ax = plt.subplots(figsize=(WIDTH, SINGLE))
    ax.set_title("Silver futures, November 2025 to September 2026", loc="left", pad=6)
    ax.set_ylabel("US dollars per ounce")
    ax.plot(x, y, color=INK2, lw=0.9, zorder=3)
    arrow(ax, (date(2026, 5, 18), 91), (date(2026, 7, 14), 61.5), RED)
    ax.text(date(2026, 6, 22), 82, "the fall", color=RED, fontsize=8.5, ha="left", va="center")
    bowl(ax, date(2026, 6, 24), date(2026, 8, 10), 51.5, 4.5, GREEN)
    for day in (date(2026, 6, 30), date(2026, 7, 31), date(2026, 8, 7)):
        tick_up(ax, day, 43.5, 49.5, GREEN)
    ax.text(date(2026, 6, 20), 45.5, "the score at my bar:\nthe floor forms", color=GREEN, fontsize=8, ha="right",
            va="center", linespacing=1.15)
    ax.text(date(2026, 8, 13), 45.5, "+100 in\nearly August", color=GREEN, fontsize=8, ha="left", va="center",
            linespacing=1.15)
    arrow(ax, (date(2026, 8, 3), 64.5), (date(2026, 8, 27), 76), GREEN)
    ax.text(date(2026, 8, 31), 77, "the rise", color=GREEN, fontsize=8.5, ha="left", va="center")
    mark(ax, d, date(2026, 1, 26), "26 Jan 2026: 115", INK, (date(2025, 12, 5), 112))
    mark(ax, d, date(2026, 7, 16), "16 Jul: the low, 56", INK, (date(2026, 4, 28), 56))
    ax.set_ylim(40, 121)
    ax.set_xlim(a, b)
    months_wide(ax)
    save(fig, "fig-cip-03_silver.png")


# ---------------------------------------------------------------- CP4: the Financials, floor and ceiling
def financials():
    """The S&P 500 Financials from September 2025 to early November 2026 with the marks of the author's
    picture: the bowl of the floor, the rise, the line of the ceiling, the fall. The two shaded windows are
    the weeks in which the newsletter had the sector on its bottoming list (29 March to 20 May 2026) and on its
    topping list (23 July to 9 September 2026)."""
    d = load(os.path.join(BASE, "data", "SP500-40.csv"))
    a, b = date(2025, 9, 2), date(2026, 11, 5)
    x, y = series(d, a, b)
    fig, ax = plt.subplots(figsize=(WIDTH, SINGLE))
    ax.set_title("S&P 500 Financials, September 2025 to November 2026", loc="left", pad=6)
    ax.set_ylabel("Index")
    ax.axvspan(date(2026, 3, 27), date(2026, 5, 20), color=SPAN, zorder=1)
    ax.axvspan(date(2026, 7, 22), date(2026, 9, 9), color=SPAN, zorder=1)
    ax.text(date(2026, 5, 9), 757, "window of\nthe floor", color=MUTED, fontsize=7.5, ha="center", va="bottom",
            linespacing=1.15)
    ax.text(date(2026, 8, 15), 772, "window of\nthe ceiling", color=MUTED, fontsize=7.5, ha="center", va="bottom",
            linespacing=1.15)
    ax.plot(x, y, color=INK2, lw=0.9, zorder=3)
    bowl(ax, date(2026, 3, 9), date(2026, 4, 22), 778, 22, GREEN)
    ax.text(date(2026, 3, 30), 764, "Floor", color=GREEN, fontsize=9, ha="center", va="center", fontweight="bold")
    arrow(ax, (date(2026, 5, 4), 838), (date(2026, 7, 30), 942), GREEN)
    ax.plot([date(2026, 7, 27), date(2026, 9, 14)], [986, 986], color=RED, lw=2.2, solid_capstyle="round", zorder=6)
    ax.text(date(2026, 8, 20), 1000, "Ceiling", color=RED, fontsize=9, ha="center", va="center", fontweight="bold")
    arrow(ax, (date(2026, 9, 12), 968), (date(2026, 10, 5), 893), RED)
    mark(ax, d, date(2026, 3, 27), "27 Mar 2026:\nthe low, 796", INK, (date(2026, 1, 22), 800))
    mark(ax, d, date(2026, 9, 3), "3 Sep: the high, 972", INK, (date(2026, 6, 3), 1003))
    ax.set_ylim(752, 1020)
    ax.set_xlim(a, b)
    months_wide(ax)
    save(fig, "fig-cip-04_financials.png")


# ---------------------------------------------------------------- CP5: the euro, a window that passed
def euro():
    d = load(os.path.join(BASE, "data", "EURO-FUT.csv"))
    a, b = date(2026, 8, 1), date(2026, 10, 31)
    x, y = series(d, a, b)
    fig, ax = plt.subplots(figsize=(WIDTH, SINGLE))
    ax.set_title("Euro FX futures, August to October 2026", loc="left", pad=6)
    ax.set_ylabel("US dollars per euro")
    ax.plot(x, y, color=INK2, lw=1.0, zorder=3)
    call(ax, d, date(2026, 9, 9), "9 Sep issue: +80, neutral\nfirst on the bottoming list", FLOOR, (date(2026, 8, 22), 1.126))
    call(ax, d, date(2026, 9, 26), "26 Sep issue: +87, Bear Exhaustion\nstill no trigger", FLOOR, (date(2026, 9, 12), 1.112))
    call(ax, d, date(2026, 10, 7), "7 Oct issue: +77\nthe last time on the list", FLOOR, (date(2026, 10, 14), 1.146))
    mark(ax, d, date(2026, 10, 27), "27 Oct: 1.1143\n4.2 percent below", INK, (date(2026, 10, 10), 1.104))
    ax.set_ylim(1.098, 1.182)
    ax.set_xlim(a, b)
    months(ax)
    save(fig, "fig-cip-05_euro.png")


# ---------------------------------------------------------------- CP7: the first count (the bars), and the three variants
FIRST = [("All readings, after 30 days", 56, 41), ("All readings, after 60 days", 55, 41),
         ("Bottoming list, after 30 days", 64, 45), ("Topping list, after 30 days", 46, 37)]
PROP = os.path.normpath(os.path.join(BASE, "..", "figures", "proposals"))


def first_count_bars(path):
    """Proposal A: paired bars. How often price stood on the side of the reading, against any day."""
    fig = plt.figure(figsize=(WIDTH, SINGLE))
    ax = fig.add_axes([0.36, 0.17, 0.60, 0.62])
    ax.grid(False)
    ys = list(range(len(FIRST)))[::-1]
    for yi, (name, after, anyday) in zip(ys, FIRST):
        ax.barh(yi + 0.19, after, height=0.34, color=BLUE, zorder=3)
        ax.barh(yi - 0.19, anyday, height=0.34, color=GRAY, zorder=3)
        ax.text(after + 1.2, yi + 0.19, f"{after}", va="center", ha="left", fontsize=8.5, color=BLUE, fontweight="bold")
        ax.text(anyday + 1.2, yi - 0.19, f"{anyday}", va="center", ha="left", fontsize=8, color=MUTED)
    ax.set_yticks(ys)
    ax.set_yticklabels([r[0] for r in FIRST], fontsize=8.5)
    ax.set_xlim(0, 78)
    ax.set_xticks([0, 25, 50, 75])
    ax.set_xlabel("percent of cases in which price stood on that side")
    ax.set_ylim(-0.6, len(FIRST) - 0.4)
    fig.text(0.03, 0.905, "After a reading at my bar, and on any day", ha="left", va="bottom", fontsize=10,
             fontweight="bold", color=INK)
    fig.text(0.36, 0.83, "after a reading", color=BLUE, fontsize=8.5, fontweight="bold", ha="left", va="center")
    fig.text(0.56, 0.83, "on any day of those months", color=MUTED, fontsize=8.5, ha="left", va="center")
    fig.savefig(path, dpi=DPI)
    plt.close(fig)
    print("saved", os.path.basename(path))


def first_count_dots(path):
    """Proposal B: a dot plot. The gap between any day and the day of a reading is the edge."""
    fig = plt.figure(figsize=(WIDTH, SINGLE))
    ax = fig.add_axes([0.36, 0.17, 0.60, 0.62])
    ax.grid(True, axis="x")
    ax.grid(False, axis="y")
    ys = list(range(len(FIRST)))[::-1]
    for yi, (name, after, anyday) in zip(ys, FIRST):
        ax.plot([anyday, after], [yi, yi], color=BLUE, lw=3, alpha=0.35, solid_capstyle="round", zorder=2)
        ax.plot([anyday], [yi], "o", ms=7, color=GRAY, mec=BG, mew=0.8, zorder=3)
        ax.plot([after], [yi], "o", ms=8, color=BLUE, mec=BG, mew=0.8, zorder=4)
        ax.text(anyday - 1.6, yi, f"{anyday}", va="center", ha="right", fontsize=8, color=MUTED)
        ax.text(after + 1.6, yi, f"{after}", va="center", ha="left", fontsize=8.5, color=BLUE, fontweight="bold")
        ax.text((after + anyday) / 2, yi + 0.3, f"+{after - anyday}", va="center", ha="center", fontsize=8, color=INK)
    ax.set_yticks(ys)
    ax.set_yticklabels([r[0] for r in FIRST], fontsize=8.5)
    ax.set_xlim(28, 72)
    ax.set_xticks([30, 40, 50, 60, 70])
    ax.set_xlabel("percent of cases in which price stood on that side")
    ax.set_ylim(-0.6, len(FIRST) - 0.3)
    fig.text(0.03, 0.905, "From any day to the day of a reading: the edge", ha="left", va="bottom", fontsize=10,
             fontweight="bold", color=INK)
    fig.text(0.36, 0.83, "gray: any day of those months", color=MUTED, fontsize=8.5, ha="left", va="center")
    fig.text(0.70, 0.83, "blue: after a reading", color=BLUE, fontsize=8.5, fontweight="bold", ha="left", va="center")
    fig.savefig(path, dpi=DPI)
    plt.close(fig)
    print("saved", os.path.basename(path))


def grid_of(ax, n, filled, cols, color):
    rows = -(-n // cols)
    for i in range(n):
        r, c = divmod(i, cols)
        ax.add_patch(plt.Rectangle((c, rows - 1 - r), 0.82, 0.82, fc=color if i < filled else BG,
                                   ec=color if i < filled else AXIS, lw=0.6, zorder=3))
    ax.set_xlim(-0.2, cols)
    ax.set_ylim(-0.2, rows)
    ax.set_aspect("equal")
    ax.axis("off")


def first_count_squares(path):
    """Proposal C: one hundred readings and one hundred ordinary days, after 30 days."""
    fig = plt.figure(figsize=(WIDTH, SINGLE))
    for left, filled, color, head in ((0.08, 56, BLUE, "Of 100 readings at my bar: 56"), (0.56, 41, GRAY, "Of 100 ordinary days: 41")):
        ax = fig.add_axes([left, 0.08, 0.36, 0.66])
        grid_of(ax, 100, filled, 10, color)
        fig.text(left, 0.78, head, color=INK if color == BLUE else MUTED, fontsize=9,
                 fontweight="bold" if color == BLUE else "normal", ha="left", va="bottom")
    fig.text(0.03, 0.905, "Thirty days later, price stood on the side of the reading", ha="left", va="bottom",
             fontsize=10, fontweight="bold", color=INK)
    fig.savefig(path, dpi=DPI)
    plt.close(fig)
    print("saved", os.path.basename(path))


def first_count():
    os.makedirs(PROP, exist_ok=True)
    first_count_bars(os.path.join(PROP, "first-count_A_paired-bars.png"))
    first_count_dots(os.path.join(PROP, "first-count_B_dot-plot.png"))
    first_count_squares(os.path.join(PROP, "first-count_C_squares.png"))
    first_count_bars(os.path.join(OUT, "fig-cip-07_first-count.png"))     # the book prints A, the bars


# ---------------------------------------------------------------- CP6: the 77 percent
def seventy_seven():
    """164 decided readings, 126 of them with the move of 5 percent within 120 days."""
    fig = plt.figure(figsize=(WIDTH, SINGLE))
    ax = fig.add_axes([0.44, 0.06, 0.54, 0.76])
    grid_of(ax, 164, 126, 14, BLUE)
    fig.text(0.03, 0.905, "The move of 5 percent, within 120 days", ha="left", va="bottom", fontsize=10,
             fontweight="bold", color=INK)
    fig.text(0.05, 0.56, "77%", color=BLUE, fontsize=44, fontweight="bold", ha="left", va="center")
    fig.text(0.05, 0.30, "126 of the 164 readings\ndecided so far saw the move.", color=INK, fontsize=9, ha="left",
             va="center", linespacing=1.25)
    fig.text(0.05, 0.12, "One square is one reading.", color=MUTED, fontsize=8, ha="left", va="center")
    fig.savefig(os.path.join(OUT, "fig-cip-06_seventy-seven.png"), dpi=DPI)
    plt.close(fig)
    print("saved fig-cip-06_seventy-seven.png")


# ---------------------------------------------------------------- CP8: the cycles against the indicators
def six_signals():
    """What is left of each signal's edge once the stretch is taken out: how much more often the move of 5 percent
    followed the signal than it followed days on which the same market had run just as far without a signal, in
    percentage points. The numbers come from the analysis of the newsletter's record (8 November 2026), decided
    readings, both sides together; no data file is needed. The figure shows this measure only; the measure
    against an ordinary day is on the companion page (newsletter-record.md)."""
    rows = [("Consensus score", 8), ("RSI", 2), ("Stochastic", 1), ("MACD", 1), ("Bollinger Bands", -2),
            ("200-day average", -3)]
    fig = plt.figure(figsize=(WIDTH, SINGLE))
    ax = fig.add_axes([0.30, 0.17, 0.66, 0.60])
    y = list(range(len(rows)))[::-1]
    vals = [r[1] for r in rows]
    ax.grid(False)
    ax.axhspan(y[0] - 0.5, y[0] + 0.5, color=SPAN, lw=0, zorder=0)
    ax.barh(y, vals, color=[BLUE if i == 0 else GRAY for i in range(len(rows))], height=0.6, zorder=3)
    ax.axvline(0, color=INK2, lw=0.8, zorder=2)
    for yi, v in zip(y, vals):
        ax.text(v + (0.25 if v >= 0 else -0.25), yi, f"{v:+d}", va="center", ha="left" if v >= 0 else "right",
                fontsize=8.5, color=INK, zorder=4)
    ax.set_xlim(-5, 11)
    ax.set_ylim(-0.6, len(rows) - 0.4)
    ax.set_xticks([-4, -2, 0, 2, 4, 6, 8, 10])
    ax.set_yticks(y)
    ax.set_yticklabels([r[0] for r in rows], fontsize=8.5)
    ax.get_yticklabels()[0].set_fontweight("bold")
    ax.get_yticklabels()[0].set_color(BLUE)
    ax.tick_params(axis="y", length=0)
    ax.set_xlabel("percentage points over days with the same move behind them")
    fig.text(0.03, 0.905, "With the stretch taken out: what each signal still saw", ha="left", va="bottom",
             fontsize=10, fontweight="bold", color=INK)
    fig.text(0.30, 0.81, "blue: the cycles, on the time axis", color=BLUE, fontsize=8.5, fontweight="bold", ha="left", va="center")
    fig.text(0.68, 0.81, "gray: on the price axis", color=MUTED, fontsize=8.5, ha="left", va="center")
    fig.savefig(os.path.join(OUT, "fig-cip-08_six-signals.png"), dpi=DPI)   # no tight layout: the exact canvas
    plt.close(fig)
    print("saved fig-cip-08_six-signals.png")


if __name__ == "__main__":
    oil_forecast()
    oil_readings()
    silver()
    financials()
    euro()
    first_count()
    seventy_seven()
    six_signals()
