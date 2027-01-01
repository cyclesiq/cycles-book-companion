"""Print figures for the chapter "The Bitcoin dance: five steps up, three steps down".

Data: daily Bitcoin closes, seven bars a week, from a Cycles IQ dataset (default
name BOOK_BTC, set BTC_DATASET to change it) or, with --csv, from data/btc_daily.csv
(date,close) written by fetch_btc.py. The cycle length and phase at each decision
date come from the Cycles IQ Cycle Scanner on the same in-sample windows the talks
used; the answers are cached in data/cache/.

Layout: price on a log scale in the upper pane, the cycle model in a lower pane with
the count written on its tops or troughs, as in the talks' Cycle Model Builder.

Size: every figure is drawn at the size it prints: 5.4 inches wide,
the height per figure as in the README (3.2 single chart, 5.0 with the cycle pane below,
5.4 two by two), 300 dpi, fonts at their printed sizes (ticks and notes 8 pt, labels 9,
titles 10, nothing below 7.5). The canvas is not cropped, so the files print at 1:1.

Output: ../figures/print/fig0X_*.png (white paper theme), or ../figures/ with --screen.
Run from this folder:  python make_figures.py [--screen] [--csv]
"""
import csv
import math
import os
import sys
from datetime import date, timedelta
from pathlib import Path

if "--screen" in sys.argv:
    os.environ["CHART_THEME"] = "screen"
import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates  # noqa: E402
import matplotlib.transforms as mtransforms  # noqa: E402
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.ticker import FuncFormatter, LogLocator, MaxNLocator, NullFormatter  # noqa: E402
import numpy as np  # noqa: E402

import theme as T  # noqa: E402
import cyclesiq as cq  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = (HERE / T.OUT_DIR).resolve()
DATASET = os.environ.get("BTC_DATASET", "BOOK_BTC")
MODEL = "#8A2A7A" if T.THEME == "print" else "#D66BC4"
PRICE, PRICE_OOS, MARK = T.BLUE, T.GRAY, T.AMBER

for f in (HERE / "fonts").glob("*.ttf"):
    font_manager.fontManager.addfont(str(f))
plt.rcParams.update({
    "font.family": "IBM Plex Sans", "font.size": T.FS_TEXT,
    "axes.labelsize": T.FS_LABEL, "xtick.labelsize": T.FS_TICK, "ytick.labelsize": T.FS_TICK,
    "legend.fontsize": T.FS_NOTE, "figure.titlesize": T.FS_TITLE,
    "figure.constrained_layout.use": True, "figure.constrained_layout.h_pad": 0.03,
    "figure.constrained_layout.w_pad": 0.03,
    "figure.facecolor": T.BG, "axes.facecolor": T.BG, "savefig.facecolor": T.BG,
    "axes.edgecolor": T.AXIS, "axes.labelcolor": T.INK2, "xtick.color": T.INK2, "ytick.color": T.INK2,
    "text.color": T.INK, "axes.grid": True, "grid.color": T.GRID, "grid.linewidth": 0.6,
    "axes.spines.top": False, "axes.spines.right": False, "axes.titlesize": T.FS_TITLE, "axes.titleweight": "normal",
})

# Decision dates of the chapter: (label, in-sample start, in-sample end, out-of-sample end)
CUTS = [
    ("20 Jan 2013", "2010-08-05", "2013-01-20", "2014-02-28"),
    ("12 Oct 2013", "2011-05-26", "2013-10-12", "2014-06-30"),
    ("15 Jul 2017", "2015-08-03", "2017-07-15", "2018-12-31"),
    ("14 Oct 2020", "2019-03-21", "2020-10-14", "2021-06-30"),
]
RUNS = [("2015 to 2017", "2015-01-14", "2017-12-17"),
        ("2018 to 2021", "2018-12-15", "2021-11-10"),
        ("2022 to 2025", "2022-11-21", "2025-10-06")]


# ------------------------------------------------------------------ data
def d(s):
    return date.fromisoformat(s)


def load_series():
    if "--csv" not in sys.argv:
        try:
            rows = cq.bars(DATASET)
            print(f"{len(rows)} bars from Cycles IQ dataset {DATASET}")
            return rows
        except Exception as exc:  # noqa: BLE001
            print(f"dataset {DATASET} not reachable ({exc}); trying data/btc_daily.csv")
    p = HERE / "data" / "btc_daily.csv"
    with open(p) as f:
        rows = [(r["date"], float(r["close"])) for r in csv.DictReader(f)]
    print(f"{len(rows)} bars from {p.name}")
    return rows


def extended(S):
    """The series with the closes after its last day appended from data/btc_daily.csv (python fetch_btc.py), if that file is there.

    Only the two figures of the road down after October 2025 use it; every other figure stays on the stored series.
    """
    p = HERE / "data" / "btc_daily.csv"
    if not p.exists():
        return S
    last = S.dates[-1].isoformat()
    with open(p) as f:
        extra = [(r["date"], float(r["close"])) for r in csv.DictReader(f) if r["date"] > last]
    return Series([(x.isoformat(), float(c)) for x, c in zip(S.dates, S.close)] + extra)


class Series:
    def __init__(self, rows):
        self.dates = [d(r[0]) for r in rows]
        self.close = np.array([r[1] for r in rows])
        self.index = {x: i for i, x in enumerate(self.dates)}

    def i(self, s):
        x = d(s)
        if x >= self.dates[-1]:
            return len(self.dates) - 1
        while x not in self.index:
            x += timedelta(days=1)
        return self.index[x]

    def last(self, s):
        return min(s, self.dates[-1].isoformat())

    def window(self, a, b):
        ia, ib = self.i(a), self.i(b)
        return self.dates[ia:ib + 1], self.close[ia:ib + 1]

    def at(self, j):
        j = int(round(j))
        return self.dates[j] if j < len(self.dates) else self.dates[-1] + timedelta(days=j - len(self.dates) + 1)


# ------------------------------------------------------------------ cycle model
def model(answer, win_start_idx, band=(150, 260)):
    """The dominant cycle of a scan: (length in days, index of one of its lows)."""
    p = cq.dominant(answer, *band)
    return float(p["cycleLength"]), win_start_idx + int(p["minBarNum"])


def tops(low, L, i0, i1):
    k = math.floor((i0 - low - L / 2) / L)
    out = []
    while low + L / 2 + k * L <= i1:
        t = low + L / 2 + k * L
        if t >= i0:
            out.append(t)
        k += 1
    return out


def troughs(low, L, i0, i1):
    k = math.floor((i0 - low) / L)
    out = []
    while low + k * L <= i1:
        t = low + k * L
        if t >= i0:
            out.append(t)
        k += 1
    return out


# ------------------------------------------------------------------ drawing
def _fmt(v, _):
    return f"{v:,.0f}" if v >= 1 else f"{v:g}"


def panes(fig, spec):
    """A price pane above a cycle pane, sharing the date axis."""
    sub = spec.subgridspec(2, 1, height_ratios=(3.2, 1), hspace=0.06)
    ax = fig.add_subplot(sub[0])
    axm = fig.add_subplot(sub[1], sharex=ax)
    ax.tick_params(labelbottom=False)
    axm.set_yticks([]); axm.grid(False)
    for sp in ("left", "top", "right"):
        axm.spines[sp].set_visible(False)
    axm.set_ylim(-2.9, 2.9)
    return ax, axm


def price(ax, dates, close, color=PRICE, lw=1.0, log=True):
    ax.plot(dates, close, color=color, lw=lw, zorder=3)
    if log:
        ax.set_yscale("log")
        ax.yaxis.set_major_locator(LogLocator(base=10, subs=(1.0, 2.0, 5.0), numticks=12))
        ax.yaxis.set_minor_formatter(NullFormatter())
    else:
        ax.yaxis.set_major_locator(MaxNLocator(6))
    ax.yaxis.set_major_formatter(FuncFormatter(_fmt))
    ax.tick_params(labelsize=T.FS_TICK)


def dates_axis(axm):
    lo, hi = axm.get_xlim()
    span = hi - lo
    if span > 900:
        axm.xaxis.set_major_locator(mdates.YearLocator()); axm.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    else:
        axm.xaxis.set_major_locator(mdates.MonthLocator(bymonth=(1, 7))); axm.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    axm.xaxis.set_minor_locator(mdates.MonthLocator())
    axm.tick_params(axis="x", which="minor", length=2, color=T.AXIS, labelsize=T.FS_TICK)
    axm.tick_params(axis="x", labelsize=T.FS_TICK)


def cycle(axm, S, i0, i1, L, low):
    i = np.arange(i0, i1 + 1)
    axm.plot([S.at(j) for j in i], -np.cos(2 * math.pi * (i - low) / L), color=MODEL, lw=1.0)


def counts(axm, S, idxs, where="top", start=1, color=T.INK, labels=None):
    y = 1.0 if where == "top" else -1.0
    for n, j in enumerate(idxs, start):
        txt = labels[n - start] if labels else str(n)
        col = MARK if txt in ("?",) or (labels and n - start == len(labels) - 1 and labels[-1] == "5") else color
        axm.annotate(txt, (S.at(j), y), xytext=(0, 5 if where == "top" else -5), textcoords="offset points",
                     ha="center", va="bottom" if where == "top" else "top", fontsize=T.FS_NOTE, color=col,
                     bbox=dict(boxstyle="circle,pad=0.2", fc=T.BG, ec=col, lw=0.8), annotation_clip=False)


def cut_line(ax, axm, day, label=None):
    for a in (ax, axm):
        a.axvline(d(day), color=T.MUTED, lw=0.7, ls="--", zorder=2)
    if label:
        ax.text(d(day), ax.get_ylim()[1], " " + label, ha="left", va="top", fontsize=T.FS_NOTE, color=T.MUTED)


def _fit_titles(fig):
    """Break a left title that would run past the canvas at a colon or comma, so no title is cut."""
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    for ax in fig.axes:
        s = ax.get_title(loc="left")
        if not s or "\n" in s:
            continue
        bb = ax._left_title.get_window_extent(r)
        if bb.x1 > fig.bbox.width - 4:
            cuts = [i + 1 for i in range(len(s) - 1) if s[i:i + 2] in (": ", ", ")]
            if cuts:   # the colon or comma that gives the most even two lines
                i = min(cuts, key=lambda c: max(c, len(s) - c - 1))
                ax.set_title(s[:i] + "\n" + s[i + 1:], loc="left")


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    _fit_titles(fig)
    fig.savefig(OUT / name, dpi=T.DPI)
    plt.close(fig)
    print("wrote", OUT / name)


# ------------------------------------------------------------------ figures

RUNS5 = [("2011", "2010-12-01", "2011-06-08", "+10,000%", "-92%"), ("2013", "2011-11-18", "2013-04-10", "+10,000%", "-70%"),
         ("2014", "2013-07-05", "2013-12-04", "+2,000%", "-90%"), ("2017", "2015-01-14", "2017-12-17", "+10,000%", "-83%"),
         ("2021", "2018-12-15", "2021-11-10", "+1,700%", "-77%"), ("2025", "2022-11-21", "2025-10-06", "+640%", "-66%")]


LOSS = "#B23A3A" if T.THEME == "print" else "#E06A6A"   # the fall after a run (losses in red), its label
LOSS_LINE = "#D4635B" if T.THEME == "print" else "#E06A6A"   # the fall itself, lighter than the blue run, so the two part in grayscale
CALLED_UP = "#1E7B45" if T.THEME == "print" else "#4CC27A"   # a run the count called in advance (green, its fall red)


GAIN_SIDE = {"2013": "right"}   # where a label would sit on the next run's line, it moves to one side
LOSS_SIDE = {"2013": "left"}


def _side(side, up):
    """Alignment and offset (points) for a run label: centred above or below, or beside the turn."""
    dy = 9 if up else -11
    if side == "right":
        return "right", (-3, dy)
    if side == "left":
        return "left", (4, dy)
    return "center", (0, dy)


def _runs(ax, S, runs, end, called=(), red_losses=False):
    da, ca = S.window(S.dates[0].isoformat(), end)
    price(ax, da, ca, color=T.GRAY, lw=0.6)
    box = dict(boxstyle="round,pad=0.15", fc=T.BG, ec="none", alpha=0.85)
    for k, (name, lo, hi, gain, loss) in enumerate(runs):
        dd, cc = S.window(lo, hi)
        col = CALLED_UP if name in called else PRICE
        ax.plot(dd, cc, color=col, lw=1.7 if name in called else 1.3, zorder=4)
        # the gain above the top of the run, the loss below the low that followed it
        ha, off = _side(GAIN_SIDE.get(name), True)
        ax.annotate(gain, (dd[-1], cc[-1]), xytext=off, textcoords="offset points", ha=ha, va="bottom",
                    fontsize=T.FS_NOTE, color=T.INK, bbox=box, zorder=6)
        red = red_losses or name in called          # a called run's fall is red too: it was called with the run
        if loss or red:
            nxt = runs[k + 1][1] if k + 1 < len(runs) else (d(hi) + timedelta(days=450)).isoformat()
            dl, cl = S.window(hi, S.last(nxt))
            sm = np.array([np.median(cl[max(0, i - 7):i + 8]) for i in range(len(cl))])   # a 15-day median, so a one-day spike is not "the low"
            j = int(np.argmin(sm))
            if red:
                ax.plot(dl[:j + 1], cl[:j + 1], color=LOSS_LINE, lw=1.7 if name in called else 1.3, zorder=4)
            if loss:
                ha, off = _side(LOSS_SIDE.get(name), False)
                ax.annotate(loss, (dl[j], cl[j]), xytext=off, textcoords="offset points", ha=ha, va="top",
                            fontsize=T.FS_NOTE, color=LOSS if red else T.INK2, bbox=box, zorder=6)
    ax.yaxis.set_major_locator(LogLocator(base=10, subs=(1.0,), numticks=10))
    ax.xaxis.set_major_locator(mdates.YearLocator(2)); ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    ax.xaxis.set_minor_locator(mdates.YearLocator()); ax.tick_params(labelsize=T.FS_TICK)
    ax.set_ylim(ax.get_ylim()[0], ax.get_ylim()[1] * 2.2)


def fig00_four_runs(S):
    """The history as it stood in October 2020: four parabolic runs."""
    fig, ax = plt.subplots(figsize=(T.WIDTH, T.H_SINGLE))
    _runs(ax, S, RUNS5[:4], "2020-10-14", red_losses=True)
    ax.set_title("Four runs by October 2020, each followed by a loss of 70 to 92 percent", loc="left")
    save(fig, "fig00_four_runs.png")


def fig09_six_runs(S):
    """The same picture at the end of the chapter: six runs, the last two and their falls called by the count."""
    S = extended(S)                      # to the low of December 2026
    fig, ax = plt.subplots(figsize=(T.WIDTH, T.H_SINGLE))
    _runs(ax, S, RUNS5, S.dates[-1].isoformat(), called=("2021", "2025"))
    ax.set_title("Six runs: four in the study, two runs and their falls called in advance", loc="left")
    # what the green and the red stand for
    box = dict(boxstyle="round,pad=0.3", fc=T.BG, ec=T.GRID, lw=0.6)
    x, y = 0.985, 0.30
    ax.text(x, y, "called in public, in advance,\non the cycle pattern published in 2021", transform=ax.transAxes,
            ha="right", va="top", fontsize=T.FS_NOTE, color=T.INK2, bbox=box, zorder=6)
    ax.text(x, y + 0.035, "green and red:", transform=ax.transAxes, ha="right", va="bottom", fontsize=T.FS_NOTE, color=T.INK2, zorder=7)
    for dx, col in ((-0.215, CALLED_UP), (-0.185, LOSS_LINE)):
        ax.plot([x + dx, x + dx + 0.022], [y + 0.055, y + 0.055], transform=ax.transAxes, color=col, lw=2.2, zorder=7, clip_on=False)
    save(fig, "fig09_six_runs.png")


def fig00b_two_views(S):
    """How the 2021 run looked in real time: in January at 30,000 and in May at 60,000, both parabolic."""
    fig = plt.figure(figsize=(T.WIDTH, T.H_SINGLE)); gs = fig.add_gridspec(1, 2)
    for k, (end, title) in enumerate([("2021-01-08", "Seen in January 2021"), ("2021-05-10", "Seen in May 2021")]):
        ax = fig.add_subplot(gs[0, k])
        da, ca = S.window("2020-03-01", end)
        price(ax, da, ca, log=False)
        ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=(4, 7, 10, 1, 4))); ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %y"))
        ax.set_title(title, loc="left")
    save(fig, "fig00b_two_views.png")


def fig00a_cold_open(S):
    """The screen on 24 June 2021: the price to that day, the October 2020 model below, counts one to four, a question mark."""
    b, end = "2021-06-24", "2022-01-31"
    L, low = model(cq.scan(DATASET, "2019-03-21", "2020-10-14"), S.i("2019-03-21"))
    fig = plt.figure(figsize=(T.WIDTH, T.H_PANEL)); ax, axm = panes(fig, fig.add_gridspec(1, 1)[0, 0])
    da, ca = S.window("2019-01-01", b); price(ax, da, ca)
    ax.set_xlim(d("2019-01-01"), d(end))
    cycle(axm, S, S.i("2019-01-01"), S.i(end), L, low)
    tp = tops(low, L, S.i("2019-03-21") + 1, S.i(end))[:5]
    counts(axm, S, tp, labels=["1", "2", "3", "4", "?"])
    cut_line(ax, axm, b, "24 June 2021")
    ax.set_title("The screen on 24 June 2021: four tops of the model, and no five yet", loc="left")
    dates_axis(axm); save(fig, "fig00a_cold_open.png")


def fig01_spectrum_list(S):
    """The full-history spectrum as a curve, with the strongest peaks labelled."""
    ans = cq.scan(DATASET, S.dates[0].isoformat(), S.dates[-1].isoformat(), includeSpectrum="true")
    sp = np.array(ans["spectrum"], dtype=float)
    x = np.arange(len(sp)) + 5                  # the scan starts at 5 days: index 0 is a 5-day cycle
    peaks = sorted(ans["peaks"], key=lambda p: -p["strength"])
    fig, ax = plt.subplots(figsize=(T.WIDTH, T.H_SINGLE))
    ax.fill_between(x, 0, sp, color=T.SPAN, zorder=1)
    ax.plot(x, sp, color=PRICE, lw=1.0, zorder=2)
    ax.axvspan(180, 220, color=MARK, alpha=0.10, lw=0, zorder=0)
    ax.text(178, sp.max() * 0.55, "the nominal\n200-day band", ha="right", va="center", fontsize=T.FS_NOTE, color=MARK)
    marked = []
    for p in peaks:
        L = int(p["cycleLength"])
        if L < 5 or L - 5 >= len(sp):
            continue
        y = sp[L - 5]
        ax.plot([L], [y], "o", ms=3, color=MARK if 180 <= L <= 260 else T.INK2, zorder=3)
        if y >= 0.2 * sp.max():
            marked.append((L, y))
    ax.set_xlim(0, 400); ax.set_ylim(0, None)
    ax.set_xlabel("cycle length (days)"); ax.set_ylabel("amplitude")
    ax.tick_params(labelsize=T.FS_TICK)
    ax.set_title(f"The spectrum of the full Bitcoin history, {S.dates[0]:%b %Y} to {S.dates[-1]:%b %Y}: {len(peaks)} peaks", loc="left")
    fig.canvas.draw()                          # the final layout first, so the label boxes can be measured
    rend, placed = fig.canvas.get_renderer(), []
    spots = (("center", 0, 4), ("left", 3, 2), ("right", -3, 2), ("center", 0, 13))
    for L, y in sorted(marked, key=lambda m: -m[1]):   # the higher peaks first; a label that would touch another moves aside
        for n, (ha, dx, dy) in enumerate(spots):
            a = ax.annotate(f"{L}", (L, y), xytext=(dx, dy), textcoords="offset points", ha=ha,
                            fontsize=T.FS_NOTE, color=T.INK)
            bb = a.get_window_extent(rend).expanded(1.15, 1.1)
            if n == len(spots) - 1 or not any(bb.overlaps(o) for o in placed):
                placed.append(bb)
                break
            a.remove()
    save(fig, "fig01_spectrum_list.png")


def fig02_single(S, n):
    """One snapshot alone: price above, the cycle below, a dot and an arrow at the next top the cycle expected."""
    label, a, b, c = CUTS[n]
    fig = plt.figure(figsize=(T.WIDTH, T.H_PANEL)); ax, axm = panes(fig, fig.add_gridspec(1, 1)[0, 0])
    L, low = model(cq.scan(DATASET, a, b), S.i(a))
    da, ca = S.window(a, b); db, cb = S.window(b, c)
    price(ax, da, ca); price(ax, db, cb, color=PRICE_OOS)
    cycle(axm, S, S.i(a), S.i(c), L, low)
    blend = mtransforms.blended_transform_factory(ax.transData, ax.transAxes)
    # only the next projected top carries a mark: a dot on the cycle, an arrow above the price
    t = next(t for t in tops(low, L, S.i(a), S.i(c)) if t > S.i(b))
    axm.plot([S.at(t)], [1.0], "o", ms=5, color=MARK, zorder=4)
    ax.plot([S.at(t)], [0.95], marker="v", ms=6, color=MARK, transform=blend, clip_on=False, zorder=5)
    cut_line(ax, axm, b, label)
    ax.set_title(f"Snapshot {n + 1}, {label}: a spectrum peak at a cycle length of {L:.0f} days", loc="left")
    dates_axis(axm); save(fig, f"fig02{'abcd'[n]}_snapshot_{n + 1}.png")


def fig02_four_cuts(S):
    fig = plt.figure(figsize=(T.WIDTH, 5.8))       # slides and companion only, not in the book
    gs = fig.add_gridspec(2, 2)
    for n, (label, a, b, c) in enumerate(CUTS):
        ax, axm = panes(fig, gs[n // 2, n % 2])
        L, low = model(cq.scan(DATASET, a, b), S.i(a))
        da, ca = S.window(a, b); db, cb = S.window(b, c)
        price(ax, da, ca); price(ax, db, cb, color=PRICE_OOS)
        cycle(axm, S, S.i(a), S.i(c), L, low)
        # only the next projected top carries a mark: a dot on the cycle, an arrow above the price
        blend = mtransforms.blended_transform_factory(ax.transData, ax.transAxes)
        t = next(t for t in tops(low, L, S.i(a), S.i(c)) if t > S.i(b))
        axm.plot([S.at(t)], [1.0], "o", ms=4.5, color=MARK, zorder=4)
        ax.plot([S.at(t)], [0.95], marker="v", ms=5, color=MARK, transform=blend, clip_on=False, zorder=5)
        cut_line(ax, axm, b)
        ax.set_title(f"{label}: {L:.0f}-day cycle", loc="left")
        dates_axis(axm)
    fig.get_layout_engine().set(rect=(0, 0, 1, 0.95))
    fig.suptitle("Four snapshots of the past: the cycle seen before each move", x=0.01, y=0.995, ha="left", va="top", fontsize=T.FS_TITLE)
    save(fig, "fig02_four_cuts.png")


def fig03_count_of_five_2017(S):
    a, b, c = "2015-08-03", "2017-07-15", "2018-01-31"
    L, low = model(cq.scan(DATASET, a, b), S.i(a))
    fig = plt.figure(figsize=(T.WIDTH, T.H_PANEL)); ax, axm = panes(fig, fig.add_gridspec(1, 1)[0, 0])
    da, ca = S.window("2015-01-01", c); price(ax, da, ca)
    cycle(axm, S, S.i("2015-01-01"), S.i(c), L, low)
    counts(axm, S, tops(low, L, S.i(a) + 1, S.i(c))[:5])
    ax.set_title(f"2015 to 2017: five tops of the {L:.0f}-day model, the fifth in December 2017", loc="left")
    dates_axis(axm); save(fig, "fig03_count_of_five_2017.png")


def fig03b_count_of_five_2013(S):
    a, b, c = "2011-05-26", "2013-10-12", "2014-01-31"
    L, low = model(cq.scan(DATASET, a, b), S.i(a))
    fig = plt.figure(figsize=(T.WIDTH, T.H_PANEL)); ax, axm = panes(fig, fig.add_gridspec(1, 1)[0, 0])
    da, ca = S.window("2011-05-01", c); price(ax, da, ca)
    cycle(axm, S, S.i("2011-05-01"), S.i(c), L, low)
    counts(axm, S, tops(low, L, S.i(a) + 1, S.i(c))[:5])
    ax.set_title(f"2011 to 2013: five tops of the {L:.0f}-day model, the fifth at the top of December 2013", loc="left")
    dates_axis(axm); save(fig, "fig03b_count_of_five_2013.png")


def fig04_june_2021(S):
    """The outcome: the same model, the fifth top on 10 November 2021."""
    b, end = "2021-06-24", "2022-01-31"
    L, low = model(cq.scan(DATASET, "2019-03-21", "2020-10-14"), S.i("2019-03-21"))   # the October 2020 model
    fig = plt.figure(figsize=(T.WIDTH, T.H_PANEL)); ax, axm = panes(fig, fig.add_gridspec(1, 1)[0, 0])
    da, ca = S.window("2019-01-01", b); price(ax, da, ca)
    db, cb = S.window(b, end); price(ax, db, cb, color=PRICE_OOS)
    cycle(axm, S, S.i("2019-01-01"), S.i(end), L, low)
    tp = tops(low, L, S.i("2019-03-21") + 1, S.i(end))[:5]
    counts(axm, S, tp, labels=["1", "2", "3", "4", "5"])
    cut_line(ax, axm, b, "24 June 2021")
    ax.set_title("The outcome: count five, the top of 10 November 2021", loc="left")
    dates_axis(axm); save(fig, "fig04_june_2021_before_after.png")


def fig05_count_of_three(S):
    fig = plt.figure(figsize=(T.WIDTH, T.H_GRID)); gs = fig.add_gridspec(1, 2)
    for n, (a, b, top, end, title) in enumerate([
            ("2015-08-03", "2017-07-15", "2017-12-17", "2019-06-30", "After the December 2017 top"),
            ("2019-03-21", "2021-06-24", "2021-11-10", "2023-06-30", "After the November 2021 top")]):
        ax, axm = panes(fig, gs[0, n])
        L, low = model(cq.scan(DATASET, a, b), S.i(a))
        da, ca = S.window(top, end); price(ax, da, ca)
        cycle(axm, S, S.i(top), S.i(end), L, low)
        counts(axm, S, troughs(low, L, S.i(top) + 20, S.i(end))[:3], where="trough")
        ax.set_title(title, loc="left"); dates_axis(axm)
    fig.get_layout_engine().set(rect=(0, 0, 1, 0.955))
    fig.suptitle("Three troughs to the end of the winter", x=0.01, y=0.995, ha="left", va="top", fontsize=T.FS_TITLE)
    save(fig, "fig05_count_of_three.png")


def fig06a_january_2023_question(S):
    a, b, end = "2020-09-13", "2023-01-18", "2023-12-31"
    L, low = model(cq.scan(DATASET, a, b), S.i(a))
    fig = plt.figure(figsize=(T.WIDTH, T.H_PANEL)); ax, axm = panes(fig, fig.add_gridspec(1, 1)[0, 0])
    da, ca = S.window("2021-06-01", b); price(ax, da, ca)
    ax.set_xlim(d("2021-06-01"), d(end))
    cycle(axm, S, S.i("2021-06-01"), S.i(end), L, low)
    tr = troughs(low, L, S.i("2021-11-10") + 20, S.i(end))[:3]
    counts(axm, S, tr[:2], where="trough")
    counts(axm, S, tr[2:3], where="trough", labels=["?"])
    cut_line(ax, axm, b, "18 January 2023")
    ax.set_title(f"The screen in January 2023: the {L:.0f}-day cycle, two troughs down, and the question", loc="left")
    dates_axis(axm); save(fig, "fig06a_january_2023_question.png")


def fig06_january_2023(S):
    a, b, end = "2020-09-13", "2023-01-18", "2024-01-31"
    L, low = model(cq.scan(DATASET, a, b), S.i(a))
    fig = plt.figure(figsize=(T.WIDTH, T.H_PANEL)); ax, axm = panes(fig, fig.add_gridspec(1, 1)[0, 0])
    da, ca = S.window("2021-06-01", b); price(ax, da, ca)
    db, cb = S.window(b, end); price(ax, db, cb, color=PRICE_OOS)
    cycle(axm, S, S.i("2021-06-01"), S.i(end), L, low)
    counts(axm, S, troughs(low, L, S.i("2021-11-10") + 20, S.i("2023-07-01"))[:3], where="trough")
    cut_line(ax, axm, b, "January 2023")
    ax.set_title(f"January 2023: the {L:.0f}-day model, three troughs after the top, and what followed", loc="left")
    dates_axis(axm); save(fig, "fig06_january_2023.png")


def fig07_out_of_sample(S):
    a, cut, seen, end = "2019-03-21", "2021-06-24", "2025-01-14", S.last("2025-12-31")
    L, low = model(cq.scan(DATASET, a, cut), S.i(a))
    fig = plt.figure(figsize=(T.WIDTH, T.H_PANEL)); ax, axm = panes(fig, fig.add_gridspec(1, 1)[0, 0])
    da, ca = S.window("2019-01-01", cut); price(ax, da, ca)
    db, cb = S.window(cut, seen); price(ax, db, cb, color=PRICE_OOS)
    ax.set_xlim(d("2019-01-01"), d(end))
    cycle(axm, S, S.i("2019-01-01"), S.i(end), L, low)
    counts(axm, S, tops(low, L, S.i(a) + 1, S.i("2021-12-31"))[:5])
    tr = troughs(low, L, S.i("2021-11-10") + 20, S.i("2023-06-30"))[:3]
    counts(axm, S, tr, where="trough")
    counts(axm, S, tops(low, L, tr[-1] + 1, S.i("2025-12-31"))[:5])
    cut_line(ax, axm, cut, "in-sample | out-of-sample")
    for x_ in (ax, axm):
        x_.axvline(d(seen), color=T.MUTED, lw=0.7, ls=":")
    ax.text(d(seen), ax.get_ylim()[0], " 14 January 2025 ", ha="right", va="bottom", fontsize=T.FS_NOTE, color=T.MUTED)
    ax.set_title(f"The {L:.0f}-day model of June 2021 carried forward, as shown on 14 January 2025", loc="left")
    dates_axis(axm); save(fig, "fig07_out_of_sample_2019_2025.png")


def fig07b_january_2025_zoom(S):
    """The live view of 14 January 2025: the price since the 2022 low, the carried model, count four, the fifth ahead."""
    a, cut, seen, end = "2019-03-21", "2021-06-24", "2025-01-14", S.last("2025-12-31")
    L, low = model(cq.scan(DATASET, a, cut), S.i(a))
    fig = plt.figure(figsize=(T.WIDTH, T.H_PANEL)); ax, axm = panes(fig, fig.add_gridspec(1, 1)[0, 0])
    da, ca = S.window("2022-11-01", seen); price(ax, da, ca)
    ax.set_xlim(d("2022-11-01"), d(end))
    cycle(axm, S, S.i("2022-11-01"), S.i(end), L, low)
    tr = troughs(low, L, S.i("2021-11-10") + 20, S.i("2023-06-30"))[:3]
    tp = tops(low, L, tr[-1] + 1, S.i(end))[:5]
    counts(axm, S, tp, labels=["1", "2", "3", "4", "?"])
    cut_line(ax, axm, seen, "14 January 2025")
    ax.set_title("The screen on 14 January 2025: count four, the fifth top due in 2025", loc="left")
    dates_axis(axm); save(fig, "fig07b_january_2025_zoom.png")


def fig08_three_runs(S):
    fig, ax = plt.subplots(figsize=(T.WIDTH, T.H_SINGLE))
    for (name, lo, hi), col in zip(RUNS, [T.BLUE, "#5B7BB5", T.GRAY]):
        da, ca = S.window(lo, S.last((d(hi) + timedelta(days=45)).isoformat()))
        x = [(t - d(lo)).days for t in da]
        ax.plot(x, ca / ca[0], color=col, lw=1.2, label=f"{name}: {(d(hi) - d(lo)).days} days to the fifth top")
        ax.axvline((d(hi) - d(lo)).days, color=col, lw=0.6, ls=":")
    ax.set_yscale("log"); ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"x{v:g}"))
    ax.set_xlabel("days after the count 3 low"); ax.set_ylabel("price relative to the low")
    ax.legend(frameon=False, fontsize=T.FS_NOTE); ax.tick_params(labelsize=T.FS_TICK)
    ax.set_title("Three runs, one length", loc="left")
    save(fig, "fig08_three_runs.png")


def fig10_2025(S):
    fig, ax = plt.subplots(figsize=(T.WIDTH, T.H_SINGLE))
    # the run the count called in green, the fall after its top in red, as in the six-runs figure
    da, ca = S.window("2025-01-01", "2025-10-06"); price(ax, da, ca, color=CALLED_UP, log=False)
    db, cb = S.window("2025-10-06", S.last("2025-12-15")); price(ax, db, cb, color=LOSS_LINE, log=False)
    for day, txt, ha in [("2025-09-08", "first warning, 8 Sep ", "right"), ("2025-10-06", " top, 6 Oct", "left")]:
        if d(day) <= S.dates[-1]:
            ax.axvline(d(day), color=MARK, lw=0.8, ls="--")
            ax.text(d(day), ax.get_ylim()[0], txt, ha=ha, va="bottom", fontsize=T.FS_NOTE, color=MARK)
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=(1, 3, 5, 7, 9, 11))); ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    ax.set_title("2025: the warning, the top, the fall", loc="left")
    save(fig, "fig10_2025_warnings.png")


def fig11_road_down(S):
    """The road down as forecast on 27 October 2025: the carried model, its fifth top and the three troughs after it."""
    S = extended(S)
    a, cut, show, start, end = "2019-03-21", "2021-06-24", "2025-10-27", "2024-06-01", "2027-02-15"
    L, low = model(cq.scan(DATASET, a, cut), S.i(a))
    tr21 = troughs(low, L, S.i("2021-11-10") + 20, S.i("2023-06-30"))[:3]
    tp = tops(low, L, tr21[-1] + 1, len(S.dates) + 400)[:5]
    tr = troughs(low, L, tp[4] + 1, len(S.dates) + 400)[:3]
    fig = plt.figure(figsize=(T.WIDTH, T.H_PANEL)); ax, axm = panes(fig, fig.add_gridspec(1, 1)[0, 0])
    da, ca = S.window(start, show); price(ax, da, ca)
    db, cb = S.window(show, S.dates[-1].isoformat()); price(ax, db, cb, color=PRICE_OOS)
    ax.set_xlim(d(start), d(end))
    i0 = S.i(start)
    cycle(axm, S, i0, i0 + (d(end) - d(start)).days, L, low)
    counts(axm, S, [tp[4]], labels=["5"])
    counts(axm, S, tr, where="trough")
    axm.plot([S.at(tr[2])], [-1.0], "o", ms=5, color=MARK, zorder=4)
    ax.plot([S.at(tr[2])], [0.06], marker="^", ms=6, color=MARK, transform=ax.get_xaxis_transform(), clip_on=False, zorder=5)
    cut_line(ax, axm, show, "27 October 2025")
    ax.set_title("The road down as forecast on 27 October 2025: three troughs, the third in late 2026", loc="left")
    dates_axis(axm); save(fig, "fig11_road_down.png")


def main():
    S = Series(load_series())
    for fn in (fig00_four_runs, fig09_six_runs, fig00a_cold_open, fig00b_two_views, fig01_spectrum_list, fig02_four_cuts,
               lambda S: [fig02_single(S, n) for n in range(4)], fig03_count_of_five_2017, fig03b_count_of_five_2013, fig04_june_2021,
               fig05_count_of_three, fig06a_january_2023_question, fig06_january_2023, fig07_out_of_sample, fig07b_january_2025_zoom,
               fig08_three_runs, fig10_2025, fig11_road_down):
        try:
            fn(S)
        except Exception as exc:  # noqa: BLE001
            print(f"{fn.__name__}: {type(exc).__name__}: {exc}")


if __name__ == "__main__":
    main()
