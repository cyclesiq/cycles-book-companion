"""Wavelet figures of the Stability Score chapter.

fig-stab-08_wavelet-map.png    the wavelet map of the in-sequence test series: it shows which cycle ran when,
                               and the edge zones where its readings are unreliable
fig-stab-09_wavelet-edge.png   left: how often the wavelet's timing is off, the closer it reads to the last bar,
                               against the Cycle Scanner at the last bar (100 noisy test cycles);
                               right: one typical test cycle, both projections from the last bar

Reads data/set3_three_cycles_in_sequence.csv and data/wavelet_test_scanner.json (fetch_wavelet_test.py).
Run: py figures_wavelets.py
"""
import csv
import json
import math
from datetime import date
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import colormaps
from theme import HERE, K, inches, pt, use, save
from wavelet import cwt, FOURIER, W0
from fetch_wavelet_test import test_cycles, N

DATA = HERE / "data"
LENGTHS = np.exp(np.linspace(np.log(18), np.log(260), 220))
POSITIONS = [("middle", None), ("2 cycles\nbefore", 2.0), ("1 cycle\nbefore", 1.0), ("half a\ncycle", 0.5),
             ("quarter\ncycle", 0.25), ("last bar", 0.0)]


def phase_error(a, b):
    """Distance between two phases as a share of a cycle (0 to 0.5)."""
    return abs((a - b + math.pi) % (2 * math.pi) - math.pi) / (2 * math.pi)


def wavelet_test():
    """The wavelet's timing error at each position, and the scanner's at the last bar, for the 100 test cycles."""
    scanner = json.loads((DATA / "wavelet_test_scanner.json").read_text())["readings"]
    rows = []
    t = np.arange(N)
    for (x, length, phase), sc in zip(test_cycles(), scanner):
        W = cwt(x - np.polyval(np.polyfit(t, x, 1), t), LENGTHS)
        band = np.where(np.abs(LENGTHS / length - 1) < 0.3)[0]
        row = {"x": x, "length": length, "phase": phase}
        for name, back in POSITIONS:
            j = N // 2 if back is None else int(round(N - 1 - back * length))
            i = band[np.argmax(np.abs(W[band, j]))]
            row[name] = phase_error(np.angle(W[i, j]) + math.pi / 2, 2 * math.pi * j / length + phase)
            if back == 0.0:
                row["w_length"], row["w_arg"] = LENGTHS[i], np.angle(W[i, j]) + math.pi / 2
        row["s_length"] = sc["length"]
        row["s_arg"] = sc["phase"] - 2 * math.pi / sc["length"]          # scanner phase refers to the bar after the last
        row["scanner"] = phase_error(row["s_arg"], 2 * math.pi * (N - 1) / length + phase)
        rows.append(row)
    return rows


def fig_map(p):
    with open(DATA / "set3_three_cycles_in_sequence.csv") as f:
        rows = list(csv.DictReader(f))
    d = [date.fromisoformat(r["date"]) for r in rows]
    x = np.array([float(r["value"]) for r in rows])
    W = np.abs(cwt(x, LENGTHS))
    fig, ax = plt.subplots(figsize=inches(3.2))
    cmap = colormaps["Blues"] if p["BG"] == "#FFFFFF" else colormaps["Blues_r"]
    X = mdates.date2num(d)
    ax.pcolormesh(X, LENGTHS, W, cmap=cmap, shading="auto", rasterized=True)
    ax.set_yscale("log")
    ax.set_yticks([20, 30, 50, 110, 200]); ax.set_yticklabels(["20", "30", "50", "110", "200"])
    ax.set_ylabel("cycle length (bars)", labelpad=2)
    edge = math.sqrt(2) * LENGTHS / FOURIER                           # e-folding reach of the wavelet at each length
    for xs in (X[0] + edge, X[-1] - edge):
        ax.plot(xs, LENGTHS, color=p["INK2"], lw=1.4 * K, ls="--")
    ax.fill_betweenx(LENGTHS, X[-1] - edge, X[-1], color=p["AMBER"], alpha=0.22, lw=0 * K)
    ax.fill_betweenx(LENGTHS, X[0], X[0] + edge, color=p["GRAY"], alpha=0.25, lw=0 * K)
    ax.text(X[-1] - 60, 235, "edge zone", ha="right", va="top", color=p["AMBER"], fontsize=pt(16), fontweight="semibold")
    for start, end, label, y in ((0, 989, "50-bar cycle", 64), (989, 1979, "30-bar cycle", 38), (1979, len(x), "110-bar cycle", 140)):
        ax.text(X[(start + end) // 2], y, label, ha="center", va="bottom", color=p["INK"], fontsize=pt(16))
    ax.set_xlim(X[0], X[-1]); ax.set_ylim(18, 260); ax.grid(False)
    ax.xaxis.set_major_locator(mdates.YearLocator(1)); ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))
    fig.subplots_adjust(left=0.1, right=0.99, top=0.96, bottom=0.1)
    save(fig, p, "fig-stab-08_wavelet-map.png")


def fig_edge(p, rows):
    fig, (ax, bx) = plt.subplots(1, 2, figsize=inches(3.2), gridspec_kw=dict(width_ratios=[1, 1.25], wspace=0.22))
    share = [np.mean([r[name] > 1 / 8 for r in rows]) for name, _ in POSITIONS]
    xs = np.arange(len(POSITIONS))
    ax.plot(xs, share, color=p["AMBER"], lw=2.4 * K, marker="o", ms=9 * K * 2, label="wavelet")
    ax.plot([xs[-1]], [np.mean([r["scanner"] > 1 / 8 for r in rows])], "o", color=p["BLUE"], ms=13 * K * 2, label="Cycle Scanner (Goertzel)")
    ax.set_xticks(xs); ax.set_xticklabels([name for name, _ in POSITIONS], fontsize=pt(14))
    ax.set_ylim(0, 0.75); ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0%}"))
    ax.set_title("Timing off by more than an eighth of a cycle", loc="left", fontsize=pt(17), pad=12 * K)
    ax.text(0.0, -0.2, "where the reading is taken: from the middle of the data to the last bar", transform=ax.transAxes,
            fontsize=pt(14), color=p["MUTED"])
    ax.legend(loc="upper left", frameon=False, fontsize=7.5, bbox_to_anchor=(0.0, 0.98), handlelength=1.5, borderaxespad=0.2)
    # one typical test cycle: the one closest to the median error of both methods at the last bar
    mw, ms = np.median([r["last bar"] for r in rows]), np.median([r["scanner"] for r in rows])
    r = min(rows, key=lambda q: abs(q["last bar"] - mw) / mw + abs(q["scanner"] - ms) / ms)
    L = r["length"]
    t = np.arange(int(N - 2.5 * L), int(N + 1.5 * L))
    future = t >= N - 1
    bx.axvspan(N - 1, t[-1], color=p["SPAN"], lw=0 * K)
    bx.plot(t, np.sin(2 * math.pi * t / L + r["phase"]), color=p["INK2"], lw=1.3 * K, ls=":", label="the true cycle")
    bx.plot(t[future], np.sin(r["w_arg"] + 2 * math.pi * (t[future] - (N - 1)) / r["w_length"]), color=p["AMBER"], lw=2.2 * K,
            ls=(0, (5, 3)), label="wavelet projection")
    bx.plot(t[future], np.sin(r["s_arg"] + 2 * math.pi * (t[future] - (N - 1)) / r["s_length"]), color=p["BLUE"], lw=2.2 * K,
            label="Cycle Scanner projection")
    bx.axvline(N - 1, color=p["MUTED"], lw=1 * K)
    bx.text(N - 1 - 4, -1.38, "last bar", ha="right", fontsize=pt(14), color=p["MUTED"])
    bx.set_ylim(-1.5, 2.6); bx.set_yticks([0]); bx.set_yticklabels([""]); bx.set_xticks([])
    bx.set_title(f"A typical test cycle ({L:.0f} bars, with trend and noise)", loc="left", fontsize=pt(17), pad=12 * K)
    bx.legend(loc="upper left", frameon=False, fontsize=7.5, ncol=1, bbox_to_anchor=(0.0, 0.98), handlelength=1.8, borderaxespad=0.2)
    fig.subplots_adjust(left=0.07, right=0.99, top=0.9, bottom=0.22)
    save(fig, p, "fig-stab-09_wavelet-edge.png")


def turn_errors(arg_last, length_used, length, phase):
    """Timing error (share of a cycle) of a projection from the last bar at the next four true turns."""
    t_last = N - 1
    k0 = math.ceil((2 * math.pi * t_last / length + phase - math.pi / 2) / math.pi)
    out = []
    for k in range(k0, k0 + 4):
        tau = (k * math.pi + math.pi / 2 - phase) * length / (2 * math.pi)       # the true turn
        projected = arg_last + 2 * math.pi * (tau - t_last) / length_used
        out.append(phase_error(projected, 2 * math.pi * tau / length + phase))
    return out


def fig_stacking(p, rows):
    """The wavelet's two errors at the edge, taken apart: phase alone, length alone, both; and the Cycle Scanner."""
    cases = []
    for r in rows:
        L, ph = r["length"], r["phase"]
        true_arg = 2 * math.pi * (N - 1) / L + ph
        cases.append([turn_errors(r["w_arg"], L, L, ph), turn_errors(true_arg, r["w_length"], L, ph),
                      turn_errors(r["w_arg"], r["w_length"], L, ph), turn_errors(r["s_arg"], r["s_length"], L, ph)])
    share = (np.array(cases) > 1 / 8).mean(axis=0)            # [case, turn]
    fig, ax = plt.subplots(figsize=inches(3.2))
    x = np.arange(1, 5)
    styles = [("the wavelet's phase error alone", p["AMBER"], (0, (2, 2)), 2.0),
              ("the wavelet's length error alone", p["AMBER"], (0, (6, 3)), 2.0),
              ("both together: the wavelet's projection", p["AMBER"], "-", 3.4),
              ("the Cycle Scanner's projection", p["BLUE"], "-", 3.4)]
    for (label, color, ls, lw), y in zip(styles, share):
        ax.plot(x, y, color=color, ls=ls, lw=lw, marker="o", ms=8 * K * 2)
        ax.text(4.08, y[-1], label, va="center", fontsize=pt(15), color=color)
    ax.set_xticks(x); ax.set_xticklabels(["1st turn", "2nd turn", "3rd turn", "4th turn"])
    ax.set_xlim(0.8, 6.2); ax.set_ylim(0, 0.9)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:.0%}"))
    ax.set_title("Projected turns off by more than an eighth of a cycle (100 noisy test cycles, projected from the last bar)",
                 loc="left", fontsize=pt(17), pad=12 * K)
    fig.subplots_adjust(left=0.06, right=0.99, top=0.9, bottom=0.1)
    save(fig, p, "fig-stab-10_stacking-errors.png")


if __name__ == "__main__":
    rows = wavelet_test()
    for theme in ("print", "screen"):
        p = use(theme)
        fig_map(p)
        fig_edge(p, rows)
        fig_stacking(p, rows)
        print(f"{theme}: 3 figures in {p['OUT'].relative_to(HERE.parent)}")
