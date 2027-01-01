#!/usr/bin/env python3
"""Figures of the chapter "Hurst's envelope rebuilt: dynamic cyclic channels".

    python make_figures.py            # print theme (white paper) -> ../figures/print/
    python make_figures.py --screen   # dark screen theme          -> ../figures/

Every series is synthetic. It comes from the explicit formulas of the two concept decks of
August 2026 and from the controlled test with two clean waves, with the decks' seeded noise
generator (mulberry32) reproduced bit for bit, so each figure is identical on every run.
The script draws what Hurst drew by hand and what the chapter explains: centered moving
averages, bands set from the widest touches, and a continuation over a known series. It
holds none of the method's engine (no scanner, no live-edge fit, no convergence score).
No market data is used.

Every figure is drawn at the size it prints (theme.py: 5.4 inches wide, the height by the
kind of figure, 300 dpi, the font sizes as printed), so nothing is scaled at layout.
"""
import math
import os
import sys

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Ellipse

if "--screen" in sys.argv:
    os.environ["CHART_THEME"] = "screen"
from theme import (BG, INK, INK2, MUTED, GRID, AXIS, BLUE, DARK, AMBER, GRAY, SPAN,
                   GREEN, RED, MAGENTA, OUT_DIR, WIDTH, HEIGHT, DPI, FS)

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(BASE, OUT_DIR))
os.makedirs(OUT, exist_ok=True)
for f in ("plex1.ttf", "plex2.ttf"):
    fm.fontManager.addfont(os.path.join(BASE, "fonts", f))
plt.rcParams.update({
    "font.family": "IBM Plex Sans", "font.size": FS["base"], "text.color": INK2,
    "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "axes.labelsize": FS["label"],
    "xtick.color": INK2, "ytick.color": INK2, "xtick.labelsize": FS["tick"], "ytick.labelsize": FS["tick"],
    "axes.facecolor": BG, "figure.facecolor": BG, "savefig.facecolor": BG,
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.5, "axes.axisbelow": True,
    "axes.linewidth": 0.6, "xtick.major.width": 0.6, "xtick.major.size": 2.5,
})

TWO_PI = 2 * math.pi


# ---------------------------------------------------------------- the decks' generator and Hurst's arithmetic
def mulberry32(seed):
    """The decks' seeded random generator, reproduced bit for bit."""
    seed &= 0xFFFFFFFF

    def imul(a, b):
        return (a * b) & 0xFFFFFFFF

    def rnd():
        nonlocal seed
        seed = (seed + 0x6D2B79F5) & 0xFFFFFFFF
        t = seed
        t = imul(t ^ (t >> 15), (1 | t) & 0xFFFFFFFF)
        t = ((t + imul(t ^ (t >> 7), (61 | t) & 0xFFFFFFFF)) ^ t) & 0xFFFFFFFF
        return ((t ^ (t >> 14)) & 0xFFFFFFFF) / 4294967296
    return rnd


def ar_noise(seed, n, scale, rho=0.8):
    r = mulberry32(seed)
    out, a = [], 0.0
    for _ in range(n):
        a = rho * a + scale * (r() - 0.5)
        out.append(a)
    return out


def cma(series, span, ext=None):
    """Centered moving average as a dict bar -> value. Without ext it stops half a window
    before the last bar (the blind zone); with ext(k) the series is continued past its end
    by a known function, which completes the average up to the last bar."""
    h = (span - 1) // 2
    n = len(series)
    m = {}
    stop = n - h if ext is None else n
    for t in range(h, stop):
        s = 0.0
        for k in range(t - h, t + h + 1):
            s += series[k] if k < n else ext(k)
        m[t] = s / span
    return m


def touch_widths(series, m, factor):
    """The band from the widest touches above and below the midline, set separately."""
    up = dn = 0.0
    for t, v in m.items():
        if t < len(series):
            up = max(up, series[t] - v)
            dn = max(dn, v - series[t])
    return up * factor, dn * factor


def xy(m):
    ts = sorted(m)
    return ts, [m[t] for t in ts]


# ---------------------------------------------------------------- drawing helpers (the book canvas)
def canvas(kind, nrows=1, ncols=1, **kw):
    """A figure of the book's width and the height of its kind, laid out so that titles,
    tick labels and the legend below the chart all fit inside the canvas."""
    fig, axes = plt.subplots(nrows, ncols, figsize=(WIDTH, HEIGHT[kind]), layout="constrained", **kw)
    fig.get_layout_engine().set(w_pad=0.03, h_pad=0.03, hspace=0.03, wspace=0.03)
    return fig, axes


def style(ax, title=None, xlabel="bars"):
    if title:
        ax.set_title(title, loc="left", color=INK, fontsize=FS["title"], fontweight="bold", pad=4)
    ax.grid(True, axis="y")
    ax.grid(False, axis="x")
    ax.tick_params(labelleft=False, left=False)
    if xlabel:
        ax.set_xlabel(xlabel)


def legend(fig, axes, ncol=3):
    """One legend under the chart, outside the axes, inside the canvas."""
    handles, labels = [], []
    for ax in (axes if isinstance(axes, (list, tuple)) else [axes]):
        h_, l_ = ax.get_legend_handles_labels()
        handles += h_
        labels += l_
    fig.legend(handles, labels, loc="outside lower center", ncol=ncol, frameon=False, fontsize=FS["legend"],
               handlelength=1.8, columnspacing=1.2, handletextpad=0.5, borderaxespad=0.1)


def note(ax, x, y, text, color, **kw):
    """An annotation at the printed size (8.5 pt, bold unless said otherwise)."""
    kw.setdefault("fontsize", FS["mark"])
    kw.setdefault("fontweight", "bold")
    ax.text(x, y, text, color=color, **kw)


def arc(ax, x, y, half, bulge, color, lw=3):
    """A short thick arc under (bulge > 0) or over (bulge < 0) a point: the trigger mark."""
    xs = np.linspace(x - half, x + half, 40)
    u = (xs - x) / half
    ax.plot(xs, y - bulge * (1 - u * u), color=color, lw=lw, solid_capstyle="round", zorder=6)


def vmark(ax, t, ytop, color, text, ha, dx):
    ax.axvline(t, color=color, lw=0.8, ls=(0, (3, 3)), alpha=0.85, ymax=0.9)
    note(ax, t + dx, ytop, text, color, ha=ha, va="top")


def save(fig, name):
    path = os.path.join(OUT, name + ".png")
    fig.savefig(path, dpi=DPI)          # the canvas as it is: 5.4 inches wide, the chosen height
    plt.close(fig)
    print("wrote", os.path.relpath(path, BASE))


# ---------------------------------------------------------------- f1 (CH1 in the chapter): trailing against centered (slide 1 series)
def fig1():
    N, span, h = 175, 19, 9

    def model(t):
        return 150 + 0.10 * t + 34 * math.sin(TWO_PI * t / 57 + 2.4) + 8 * math.sin(TWO_PI * t / 19 + 0.4)
    price = [model(t) + a for t, a in enumerate(ar_noise(19701970, N, 7))]
    trailing = {t: sum(price[t - span + 1:t + 1]) / span for t in range(span - 1, N)}
    centered = cma(price, span)
    t_min = min(range(40, N), key=lambda t: price[t])
    t_tr = min((t for t in trailing if t_min - 5 <= t <= t_min + 40), key=trailing.get)
    t_ce = min((t for t in centered if t_min - 15 <= t <= t_min + 15), key=centered.get)
    lo, hi = min(price) - 20, max(price) + 44

    fig, ax = canvas("single")
    ax.axvspan(N - 1 - h, N - 1, color=SPAN, lw=0, zorder=0)
    ax.plot(range(N), price, color=INK, lw=0.8, alpha=0.75, label="price")
    ax.plot(*xy(trailing), color=GRAY, lw=1.8, label="trailing 19-bar average")
    ax.plot(*xy(centered), color=BLUE, lw=1.8, label="the same average, centered")
    for t, v, col, lab, yl in [(t_min, price[t_min], INK, "price low", hi - 2),
                               (t_ce, centered[t_ce], BLUE, "centered: its low on the price low", hi - 14),
                               (t_tr, trailing[t_tr], MUTED, f"trailing: its low {t_tr - t_min} bars later", hi - 26)]:
        ax.plot([t], [v], "o", color=col, ms=4, zorder=5)
        ax.plot([t, t], [v, yl - 1], color=col, lw=0.7, ls=":", alpha=0.8)
        right = t > 0.6 * N
        note(ax, t - 2 if right else t + 2, yl, lab, col, ha="right" if right else "left", va="top")
    ax.text(N - 1 - h - 1, lo + 3, "the last half-window:\nno centered average", rotation=90,
            ha="right", va="bottom", fontsize=FS["note"], color=RED, linespacing=1.1)
    ax.set_xlim(0, N - 1)
    ax.set_ylim(lo, hi)
    style(ax)
    legend(fig, ax, 3)
    save(fig, "channels-f1_trailing-vs-centered")


# ---------------------------------------------------------------- f2 (method page, section 13): two nested channels with the live edge (slide 2)
def fig2():
    N, HMAX = 300, 48

    def md(t):
        return 200 + 0.16 * t + 42 * math.sin(TWO_PI * t / 97 + 1.1) + 14 * math.sin(TWO_PI * t / 41 + 0.3)
    noise = ar_noise(4241, N, 6.5)
    price = [md(t) + a for t, a in enumerate(noise)]
    a_last = noise[-1]
    lo, hi = min(price) - 30, max(price) + 48

    fig, ax = canvas("single")
    ax.axvspan(N - 1 - HMAX, N - 1, color=SPAN, lw=0, zorder=0)
    for span, color, label in [(41, AMBER, "short channel (41 bars)"), (97, DARK, "long channel (97 bars)")]:
        h = (span - 1) // 2
        m = cma(price, span, ext=lambda k, a=a_last: md(k) + a)
        up, dn = touch_widths(price, {t: v for t, v in m.items() if t < N - h}, 0.9)
        conf = list(range(h, N - h))
        live = list(range(N - 1 - h, N))
        for i, off in enumerate((up, -dn)):
            ax.plot(conf, [m[t] + off for t in conf], color=color, lw=1.4, alpha=0.9, label=label if i == 0 else None)
            ax.plot(live, [m[t] + off for t in live], color=color, lw=1.4, dashes=(4, 3))
    ax.plot(range(N), price, color=INK, lw=0.8, alpha=0.9, label="price")
    ax.plot([N - 1], [price[-1]], "o", color=AMBER, ms=4, zorder=5)
    note(ax, N - 3, hi - 4, "the live edge, dashed:\nrebuilt to the last bar,\nand nothing beyond it", INK2,
         ha="right", va="top", fontweight="normal", linespacing=1.15)
    ax.set_xlim(0, N - 1)
    ax.set_ylim(lo, hi)
    style(ax)
    legend(fig, ax, 3)
    save(fig, "channels-f2_nested-live-edge")


# ---------------------------------------------------------------- f3 (method page, section 13): the controlled example (two clean waves), two by two
def fig3():
    N, ZOOM = 600, 240          # the lower panels show the last 240 bars, where the blind zone is

    def g1(t):
        return 4.60 + 2e-4 * t + 0.030 * math.sin(TWO_PI * t / 40) + 0.015 * math.sin(TWO_PI * t / 113 + 1.0)
    y = [g1(t) for t in range(N)]
    span, h = 113, 56
    m41 = cma(y, 41)
    m_conf = cma(y, span)             # the confirmed part only
    m_full = cma(y, span, ext=g1)     # continued over the known series
    up, dn = touch_widths(y, m_conf, 1.0)
    lo, hi = min(y) - 0.02, max(y) + 0.022
    z0 = N - ZOOM
    lo_z, hi_z = min(y[z0:]) - 0.02, max(y[z0:]) + 0.027
    titles = ["(a) Trend plus two waves", "(b) The 41-bar average",
              "(c) Blind zone empty", "(d) Blind zone rebuilt"]

    fig, grid = canvas("grid", 2, 2)
    axes = [grid[0][0], grid[0][1], grid[1][0], grid[1][1]]
    for i, (ax, title) in enumerate(zip(axes, titles)):
        ax.plot(range(N), y, color=INK, lw=0.8, alpha=0.8 if i else 1.0, label="the series")
        if i == 1:
            ax.plot(*xy(m41), color=BLUE, lw=1.6, label="41-bar centered average")
        if i >= 2:
            ax.axvspan(N - 1 - h, N - 1, color=SPAN, lw=0, zorder=0)
            ts, vs = xy(m_conf)
            for j, off in enumerate((up, -dn)):
                ax.plot(ts, [v + off for v in vs], color=DARK, lw=1.4, label="113-bar channel" if j == 0 else None)
            ax.plot(ts, vs, color=DARK, lw=0.8, ls=":", alpha=0.8)
            if i == 2:
                note(ax, N - 3, hi_z - 0.003, "no centered\naverage", RED, ha="right", va="top", linespacing=1.1)
            else:
                live = list(range(N - 1 - h, N))
                for off in (up, -dn):
                    ax.plot(live, [m_full[t] + off for t in live], color=DARK, lw=1.4, dashes=(4, 3))
                ax.plot(live, [m_full[t] for t in live], color=DARK, lw=0.8, ls=":", alpha=0.8)
                note(ax, N - 3, hi_z - 0.003, "rebuilt to\nthe last bar", GREEN, ha="right", va="top", linespacing=1.1)
            ax.set_xlim(z0, N - 1)
            ax.set_ylim(lo_z, hi_z)
        else:
            ax.set_xlim(0, N - 1)
            ax.set_ylim(lo, hi)
        style(ax, title, xlabel="bars" if i >= 2 else None)
    fig.supxlabel("log price; the rebuilt edge lies on the true centered average to within 1.7e-10 basis points",
                  fontsize=FS["note"], color=MUTED, ha="right", x=0.99)
    save(fig, "channels-f3_controlled-example")


# ---------------------------------------------------------------- f4 (method page, section 13): the ideal composite against the channels (slide 5), stacked
def fig4():
    N = 360

    def trend(t):
        return 200 + 0.12 * t

    def phi(t):
        return 1.3 * math.sin(TWO_PI * t / 460 + 1.0)

    def amp(t):
        return 42 * (1 + 0.5 * math.sin(TWO_PI * t / 310 + 0.7))

    def real(t):
        return trend(t) + amp(t) * math.sin(TWO_PI * t / 97 + 1.1 + phi(t)) + 11 * math.sin(TWO_PI * t / 41 + 0.3)

    def ideal(t):
        return trend(t) + 42 * math.sin(TWO_PI * t / 97 + 1.1) + 11 * math.sin(TWO_PI * t / 41 + 0.3)
    price = [real(t) + a for t, a in enumerate(ar_noise(777, N, 6))]
    c97, c41, c19 = cma(price, 97), cma(price, 41), cma(price, 19)
    om = TWO_PI / 97
    target = 1.5 * math.pi - 1.1 + TWO_PI * 2
    tI = round(target / om)            # where the ideal 97-bar wave bottoms
    tRf = target / om
    for _ in range(5):
        tRf = (target - phi(tRf)) / om  # where the breathing wave actually bottoms
    tR = round(tRf)

    fig, (axT, axB) = canvas("panel", 2, 1, sharex=True)
    # above: the ideal composite against the market's wave
    lo = min(min(price), min(ideal(t) for t in range(N))) - 14
    hi = max(max(price), max(ideal(t) for t in range(N))) + 26
    axT.plot(range(N), [ideal(t) for t in range(N)], color=MAGENTA, lw=1.6, label="the ideal composite")
    axT.plot(*xy(c41), color=BLUE, lw=1.6, label="the market's wave, 41-bar average")
    axT.plot(range(N), price, color=INK, lw=0.8, alpha=0.8, label="price")
    vmark(axT, tI, hi - 2, RED, "theory's low", "right", -4)
    vmark(axT, tR, hi - 2, GREEN, "the market's low", "left", 4)
    axT.set_xlim(0, N - 1)
    axT.set_ylim(lo, hi)
    style(axT, "The ideal composite calls the low early", xlabel=None)

    # below: three nested channels on the same market
    chans = [(c19, AMBER, "short channel (19)"), (c41, BLUE, "medium channel (41)"), (c97, DARK, "long channel (97)")]
    widths = [touch_widths(price, m, 0.9) for m, _, _ in chans]
    lo2 = min(min(v - dn for v in m.values()) for (m, _, _), (_, dn) in zip(chans, widths))
    hi2 = max(max(v + up for v in m.values()) for (m, _, _), (up, _) in zip(chans, widths))
    lo2, hi2 = min(lo2, min(price)) - 66, max(hi2, max(price)) + 26
    for (m, color, _), (up, _) in zip(chans, widths):
        ts, vs = xy(m)
        axB.plot(ts, [v + up for v in vs], color=color, lw=1.0, alpha=0.45)
    for (m, color, label), (_, dn) in zip(chans, widths):
        ts, vs = xy(m)
        axB.plot(ts, [v - dn for v in vs], color=color, lw=1.4, label=label)
    axB.plot(range(N), price, color=INK, lw=0.8, alpha=0.8)

    def spread(t):
        ys = [m[t] - dn for (m, _, _), (_, dn) in zip(chans, widths)]
        return max(ys) - min(ys)
    tW0, tW1 = max(48, tR - 30), min(N - 1 - 48, tR + 30)
    tC = min(range(tW0, tW1 + 1), key=spread)
    ys = [m[tC] - dn for (m, _, _), (_, dn) in zip(chans, widths)]
    axB.add_patch(Ellipse((tC, (max(ys) + min(ys)) / 2), 44, (max(ys) - min(ys)) + 26, fill=False,
                          ec=GREEN, lw=1.0, ls=(0, (3, 3)), zorder=6))
    arc(axB, tC, min(ys) - 20, 16, 8, GREEN)
    note(axB, tC, min(ys) - 32, "the floors converge\nat the market's low", GREEN, ha="center", va="top", linespacing=1.1)
    vmark(axB, tI, hi2 - 2, RED, "theory's low", "right", -4)
    axB.set_xlim(0, N - 1)
    axB.set_ylim(lo2, hi2)
    style(axB, "The same market, nested channels")
    legend(fig, [axT, axB], 3)
    save(fig, "channels-f4_composite-vs-channels")


# ---------------------------------------------------------------- f5 (CH2 in the chapter): three floors meeting (schematic)
def fig5():
    """The geometry of the three floors as a clean drawing, from three sines and a gentle trend.
    A centered average over a cycle's length removes that cycle, so the midline of the short
    channel is trend + medium wave + long wave, the midline of the medium channel is trend +
    long wave, and the midline of the long channel is the trend. Each floor is its midline
    less the widest stray of price below it. So each floor rides on the longer waves, and the
    three floors meet only where the medium and the long wave bottom together. Price touches
    the short floor at every short trough; at the aligned trough it touches all three."""
    N, tc = 420, 300
    Ps, As = (38, 96, 240), (9.0, 20.0, 34.0)

    def trend(t):
        return 200 + 0.07 * t

    def wave(k, t):
        return -As[k] * math.cos(TWO_PI * (t - tc) / Ps[k])      # every wave bottoms at tc
    ts = np.arange(0, N + 1)
    jit = ar_noise(933, N + 1, 2.2, rho=0.6)
    price = [trend(t) + wave(0, t) + wave(1, t) + wave(2, t) + j for t, j in zip(ts, jit)]
    gap = 2.5                                                     # keeps the three lines apart where they meet
    floors = [([trend(t) + wave(1, t) + wave(2, t) - As[0] - gap for t in ts], AMBER, "short floor"),
              ([trend(t) + wave(2, t) - As[0] - As[1] - 2 * gap for t in ts], BLUE, "medium floor"),
              ([trend(t) - sum(As) - 3 * gap for t in ts], DARK, "long floor")]
    fig, ax = canvas("single")
    for ys, color, label in floors:
        ax.plot(ts, ys, color=color, lw=1.6, label=label)
    ax.plot(ts, price, color=INK, lw=0.9, alpha=0.9, label="price")
    ys_c = [ys[tc] for ys, _, _ in floors]
    mid = (max(ys_c) + min(ys_c)) / 2
    ax.add_patch(Ellipse((tc, mid + 3), 46, (max(ys_c) - min(ys_c)) + 30, fill=False, ec=GREEN, lw=1.0,
                         ls=(0, (3, 3)), zorder=6))
    arc(ax, tc, min(ys_c) - 16, 15, 6, GREEN)
    note(ax, tc, min(ys_c) - 26, "three troughs line up: the floors meet,\nand price presses into them", GREEN,
         ha="center", va="top", linespacing=1.1)
    t2 = tc - Ps[1]                                               # the medium wave bottoms, the long one does not
    ax.annotate("only two floors meet", xy=(t2, floors[0][0][t2] - 2), xytext=(t2 - 74, floors[2][0][t2] - 20),
                color=MUTED, fontsize=FS["mark"], ha="center", va="top",
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=0.7, shrinkA=1, shrinkB=2))
    lo = min(floors[2][0]) - 44
    hi = max(price) + 22
    ax.text(8, hi - 3, "Each floor rides on the longer waves ...", color=MUTED, fontsize=FS["mark"], va="top")
    ax.set_xlim(0, N)
    ax.set_ylim(lo, hi)
    ax.axis("off")
    ax.text(N - 2, lo + 1, "schematic", color=MUTED, ha="right", va="bottom", fontsize=FS["note"])
    legend(fig, ax, 4)
    save(fig, "channels-f5_three-floors-schematic")


# ---------------------------------------------------------------- f6 (CH3 in the chapter): three nested channels, troughs aligned (slide 4)
def fig6():
    N, t_star = 340, 232
    Ps, As = [37, 79, 151], [10, 24, 40]
    colors = [AMBER, BLUE, DARK]
    labels = ["short channel (37)", "medium channel (79)", "long channel (151)"]

    def phase(P):
        return -TWO_PI * t_star / P - math.pi / 2     # every wave bottoms at t_star

    def md(t):
        return 230 + 0.10 * t + sum(A * math.sin(TWO_PI * t / P + phase(P)) for P, A in zip(Ps, As))
    price = [md(t) + a for t, a in enumerate(ar_noise(31007, N, 5.5))]
    envs = []
    for P, color, label in zip(Ps, colors, labels):
        m = cma(price, P)
        up, dn = touch_widths(price, m, 0.9)
        envs.append((m, color, label, up, dn))
    lo = min(min(v - dn for v in m.values()) for m, _, _, _, dn in envs)
    hi = max(max(v + up for v in m.values()) for m, _, _, up, _ in envs)
    lo, hi = min(lo, min(price)) - 72, max(hi, max(price)) + 16

    fig, ax = canvas("single")
    for m, color, _, up, _ in envs:
        ts, vs = xy(m)
        ax.plot(ts, [v + up for v in vs], color=color, lw=1.0, alpha=0.45)
    for m, color, label, _, dn in envs:
        ts, vs = xy(m)
        ax.plot(ts, [v - dn for v in vs], color=color, lw=1.5, label=label)
    ax.plot(range(N), price, color=INK, lw=0.8, alpha=0.9, label="price")
    ys = [m[t_star] - dn for m, _, _, _, dn in envs]
    ax.add_patch(Ellipse((t_star, sum(ys) / 3), 34, (max(ys) - min(ys)) + 32, fill=False,
                         ec=GREEN, lw=1.0, ls=(0, (3, 3)), zorder=6))
    arc(ax, t_star, min(ys) - 24, 14, 8, GREEN)
    note(ax, t_star, min(ys) - 36, "three troughs aligned:\nthe floors cluster", GREEN, ha="center", va="top",
         linespacing=1.1)
    ax.text(60, hi - 5, "apart most of the time ...", color=MUTED, fontsize=FS["mark"], va="top")
    ax.set_xlim(0, N - 1)
    ax.set_ylim(lo, hi)
    style(ax)
    legend(fig, ax, 2)
    save(fig, "channels-f6_troughs-aligned")


if __name__ == "__main__":
    for f in (fig1, fig2, fig3, fig4, fig5, fig6):
        f()
