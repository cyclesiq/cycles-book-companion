"""Figures of the Stability Score chapter built on the two test series (data in data/, fetched by fetch_scanner_data.py).

fig-stab-01_three-cycles-one-spectrum.png   both series and their spectra: the same three peaks
fig-stab-02_bartels-vs-stability.png        Bartels gives all three a perfect mark; the Stability Score sees only one still running
fig-stab-03_cycle-explorer-110-and-30.png   the in-sequence series in the Cycle Explorer, for the 110-bar and the 30-bar cycle,
                                            and the last five repetitions of the 30-bar cycle enlarged

Run: py figures_test_series.py   (writes the print version to ../figures/print/ and the screen version to ../figures/)
"""
import csv
import json
from datetime import date
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
from theme import HERE, K, inches, pt, use, save

DATA = HERE / "data"
SCORES = json.loads((DATA / "scanner_scores.json").read_text())
MIN_LENGTH = SCORES["scanner_parameters"]["minCycleLength"]      # spectrum value i belongs to cycle length i + MIN_LENGTH
NAMES = {"set3_in_sequence": "One after the other", "set2_parallel": "All at the same time"}
BUILT = {30: 30, 50: 50, 111: 110}                                  # detected length: length as built
FILES = {"set3_in_sequence": "set3_three_cycles_in_sequence.csv", "set2_parallel": "set2_three_cycles_parallel.csv"}


def series(name):
    with open(DATA / FILES[name]) as f:
        rows = list(csv.DictReader(f))
    return [date.fromisoformat(r["date"]) for r in rows], np.array([float(r["value"]) for r in rows])


def three_peaks(name):
    peaks = sorted(SCORES["series"][name]["peaks"], key=lambda q: -q["strength"])[:3]
    return sorted(peaks, key=lambda q: q["cycleLength"])


def fig_spectra(p):
    """Both test series and their spectra, stacked: each panel gets the full width of the page."""
    fig, axes = plt.subplots(4, 1, figsize=inches(5.4), gridspec_kw=dict(height_ratios=[1, 0.8, 1, 0.8], hspace=0.55))
    for k, name in enumerate(("set3_in_sequence", "set2_parallel")):
        d, v = series(name)
        ax = axes[2 * k]
        ax.plot(d, v, color=p["BLUE"], lw=0.9 * K)
        ax.set_title(f"{NAMES[name]}: {len(v):,} bars", loc="left", pad=10 * K)
        ax.set_yticks([0]); ax.set_yticklabels([""])
        ax.xaxis.set_major_locator(mdates.YearLocator(1) if k == 0 else mdates.MonthLocator(bymonth=(1, 7)))
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y" if k == 0 else "%b %Y"))
        sp = np.array(SCORES["series"][name]["spectrum"], float)
        lengths = np.arange(len(sp)) + MIN_LENGTH
        keep = lengths <= 200
        ax = axes[2 * k + 1]
        ax.fill_between(lengths[keep], sp[keep], color=p["GRAY"], alpha=0.55, lw=0 * K)
        ax.plot(lengths[keep], sp[keep], color=p["INK2"], lw=1.2 * K)
        for q in three_peaks(name):
            i = int(round(q["cycleLength"])) - MIN_LENGTH
            ax.annotate(f"{q['cycleLength']:.0f}", (lengths[i], sp[i]), xytext=(0 * K, 6 * K), textcoords="offset points",
                        ha="center", va="bottom", color=p["AMBER"], fontweight="semibold")
        ax.set_ylim(0, sp[keep].max() * 1.3); ax.set_yticklabels([])
        ax.set_xlim(5, 200); ax.set_xlabel("cycle length (bars)")
        ax.set_title("its spectrum", loc="left", pad=8 * K, fontsize=pt(18), color=p["INK2"])
    fig.subplots_adjust(left=0.03, right=0.975, top=0.96, bottom=0.075)
    save(fig, p, "fig-stab-01_three-cycles-one-spectrum.png")


def fig_verdicts(p):
    fig, axes = plt.subplots(1, 2, figsize=inches(3.2), gridspec_kw=dict(wspace=0.08))
    for ax, name in zip(axes, ("set3_in_sequence", "set2_parallel")):
        peaks = three_peaks(name)
        y = np.arange(len(peaks))[::-1] * 1.0
        bart = np.array([q["bartelsValue"] for q in peaks]) / 100
        stab = np.array([q["stabilityScore"] for q in peaks])
        h = 0.34
        ax.barh(y + h / 2 + 0.02, bart, height=h, color=p["GRAY"])
        ax.barh(y - h / 2 - 0.02, stab, height=h, color=p["BLUE"])
        for yi, b, s in zip(y, bart, stab):
            ax.text(min(b, 1) + 0.015, yi + h / 2 + 0.02, f"Bartels {b * 100:.0f}", va="center", color=p["INK2"], fontsize=pt(16))
            ax.text(s + 0.015, yi - h / 2 - 0.02, f"Stability {s:.2f}", va="center", color=p["BLUE"], fontsize=pt(16),
                    fontweight="semibold")
        # the rows carry the lengths the series were built with (30, 50, 110), as the text and the dials name them;
        # the scanner finds the 110-bar cycle at 111 bars
        ax.set_yticks(y); ax.set_yticklabels([f"{BUILT[round(q['cycleLength'])]} bars" for q in peaks], color=p["INK"])
        ax.set_xlim(0, 1.32); ax.set_xticks([]); ax.grid(False)
        ax.set_title(NAMES[name], loc="left", pad=12 * K)
        if name == "set2_parallel":
            ax.set_yticklabels([])
    fig.text(0.1, 0.03, "gray: Bartels score, is the cycle real?        blue: Stability Score, is it still running?",
             color=p["MUTED"], fontsize=pt(16))
    fig.subplots_adjust(left=0.1, right=0.98, top=0.86, bottom=0.14)
    save(fig, p, "fig-stab-02_bartels-vs-stability.png")


def fig_explorer(p):
    """The in-sequence series in the Cycle Explorer, for the 110-bar and for the 30-bar cycle, with their scores;
    below, the last five repetitions of the 30-bar cycle enlarged, where the score is decided."""
    from matplotlib.patches import Rectangle
    peaks = {round(q["cycleLength"]): q for q in SCORES["series"]["set3_in_sequence"]["peaks"]}
    views = [("explorer_set3_110.csv", 111, "the 110-bar cycle"), ("explorer_set3_30.csv", 30, "the 30-bar cycle")]
    fig = plt.figure(figsize=inches(6.6))
    gs = fig.add_gridspec(4, 1, height_ratios=[0.9, 1.1, 1.1, 1.55], hspace=0.36)
    axes = [fig.add_subplot(gs[0])]
    axes += [fig.add_subplot(gs[k], sharex=axes[0]) for k in (1, 2)]
    for k, (name, length, label) in enumerate(views):
        with open(DATA / name) as f:
            rows = list(csv.DictReader(f))
        d = [date.fromisoformat(r["date"]) for r in rows]
        n = sum(1 for r in rows if r["value"])
        hl = np.array([float(r["cycle_highlighter"]) if r["cycle_highlighter"] else np.nan for r in rows[:n]])
        ideal = np.array([float(r["ideal_cycle"]) for r in rows])
        if k == 0:
            ax = axes[0]
            value = np.array([float(r["value"]) for r in rows[:n]])
            ax.plot(d[:n], value, color=p["INK2"], lw=0.8 * K)
            for start, end, text in ((0, 989, "50-bar cycle"), (989, 1979, "30-bar cycle"), (1979, n, "110-bar cycle")):
                ax.text(d[(start + end) // 2], 410, text, ha="center", va="bottom", color=p["MUTED"], fontsize=pt(16))
            ax.set_ylim(-340, 480); ax.set_yticks([0]); ax.set_yticklabels([""])
            ax.text(0.0, 1.04, "The test series: the three cycles one after the other", transform=ax.transAxes, fontsize=pt(17), color=p["INK"])
            plt.setp(ax.get_xticklabels(), visible=False)
        ax = axes[k + 1]
        scale = np.nanmax(np.abs(hl[989:1979] if length == 30 else hl[-990:]))     # where the cycle really runs
        ax.axvspan(d[n - 1], d[-1], color=p["SPAN"], lw=0 * K)
        if length == 30:                                   # a thin solid line: dashes at this density turn into a hatch
            ax.plot(d, ideal / np.abs(ideal).max(), color=p["AMBER"], lw=0.7 * K)
        else:
            ax.plot(d, ideal / np.abs(ideal).max(), color=p["AMBER"], lw=1.6 * K, ls=(0, (5, 3)))
        ax.plot(d[:n], hl / scale, color=p["BLUE"], lw=(1.3 if length == 30 else 1.7) * K)
        if length == 30:                                   # what comes through the wide filter from the other cycles
            for i, text in ((495, "the 50-bar cycle, leaking through"), (2330, "an echo of the 110-bar cycle")):
                ax.text(d[i], 1.22, text, ha="center", va="bottom", fontsize=pt(14), color=p["INK2"])
        q = peaks[length]
        ax.text(0.0, 1.08, f"Cycle Explorer, {label}", transform=ax.transAxes, fontsize=pt(17), color=p["INK"])
        ax.text(1.0, 1.08, f"Bartels {q['bartelsValue']:.0f}   Stability Score {q['stabilityScore']:.2f}", transform=ax.transAxes,
                ha="right", fontsize=pt(17), color=p["BLUE"], fontweight="semibold")
        ax.set_ylim(-1.45, 1.6); ax.set_yticks([0]); ax.set_yticklabels([""])
        if k == 0:
            plt.setp(ax.get_xticklabels(), visible=False)
    axes[2].xaxis.set_major_locator(mdates.YearLocator(1))
    axes[2].xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

    # the last five repetitions of the 30-bar cycle, enlarged; both lines in the same units as the Cycle Explorer gives them
    back, ahead = 5 * 30, 2 * 30
    box = Rectangle((mdates.date2num(d[n - back]), -1.32), mdates.date2num(d[n - 1 + ahead]) - mdates.date2num(d[n - back]), 2.64,
                    fill=False, ec=p["INK2"], lw=1.4 * K)
    axes[2].add_patch(box)
    zx = fig.add_subplot(gs[3])
    t = np.arange(-back + 1, ahead + 1)
    zx.axvspan(0, ahead, color=p["SPAN"], lw=0 * K)
    for k in range(1, 6):
        zx.axvline(-30 * k, color=p["GRID"], lw=1.2 * K, zorder=0)
    zx.plot(t, ideal[n - back:n + ahead], color=p["AMBER"], lw=2.2 * K, ls=(0, (6, 3)))
    zx.plot(t[:back], hl[n - back:], color=p["BLUE"], lw=2.6 * K)
    top = 1.45 * np.abs(ideal[n - back:n + ahead]).max()
    zx.set_ylim(-top, top); zx.set_xlim(-back - 3, ahead + 3)
    zx.set_yticks([0]); zx.set_yticklabels([""])
    zx.set_xticks(range(-150, ahead + 1, 30))
    zx.set_xticklabels([f"{v}" if v < 0 else ("today" if v == 0 else f"+{v}") for v in range(-150, ahead + 1, 30)])
    zx.text(0.0, 1.04, "Enlarged: the last five repetitions of the 30-bar cycle, and the projection", transform=zx.transAxes,
            fontsize=pt(17), color=p["INK"])
    zx.text(1.0, 1.04, f"Stability Score {peaks[30]['stabilityScore']:.2f}", transform=zx.transAxes, ha="right", fontsize=pt(17),
            color=p["BLUE"], fontweight="semibold")
    i_top = int(np.argmax(hl[n - back:]))
    zx.annotate("what the data holds at 30 bars: a slow echo of the 110-bar cycle", (t[i_top], hl[n - back + i_top]),
                xytext=(t[i_top] - 6, -0.93 * top), ha="center", va="bottom", fontsize=pt(16), color=p["BLUE"])
    zx.text(-back + 4, 0.86 * top, "the ideal 30-bar cycle, drawn back from today", ha="left", va="center", fontsize=pt(16), color=p["AMBER"])
    zx.text(ahead / 2, -0.86 * top, "projection", ha="center", va="center", fontsize=pt(15), color=p["MUTED"])
    zx.text(1.0, -0.17, "bars from the last bar; gray lines one cycle apart", transform=zx.transAxes, ha="right", fontsize=pt(14),
            color=p["MUTED"])
    fig.text(0.02, 0.012, "blue: the cycle in the data, isolated      amber: the ideal cycle, drawn back from today      shaded: projection",
             color=p["MUTED"], fontsize=pt(15))
    fig.subplots_adjust(left=0.025, right=0.975, top=0.96, bottom=0.07)
    save(fig, p, "fig-stab-03_cycle-explorer-110-and-30.png")


def fig_explorer_example(p):
    """The Cycle Explorer explained on a made-up price series with a 30-bar cycle, annotated A to G."""
    with open(DATA / "explorer_example_30.csv") as f:
        rows = list(csv.DictReader(f))
    n = sum(1 for r in rows if r["value"])
    bars = np.arange(len(rows))
    price = np.array([float(r["value"]) for r in rows[:n]])
    hl = np.array([float(r["cycle_highlighter"]) if r["cycle_highlighter"] else np.nan for r in rows[:n]])
    ideal = np.array([float(r["ideal_cycle"]) for r in rows])

    def tops(x):
        return [i for i in range(2, len(x) - 2) if not np.isnan(x[i]) and x[i] == np.nanmax(x[i - 2:i + 3])]

    hl_tops, ideal_tops = tops(hl), tops(ideal[:n])
    hl = hl / np.median([hl[i] for i in hl_tops])          # typical swing of the real cycle = 1
    ideal = ideal / np.abs(ideal).max()                    # the ideal cycle swings between -1 and 1
    pair = {i: min(hl_tops, key=lambda k: abs(k - i)) for i in ideal_tops}
    i_timing = min(ideal_tops, key=lambda i: pair[i] - i)                       # the earliest real top
    i_size = min(ideal_tops, key=lambda i: hl[pair[i]])                         # the weakest real top
    length = ideal_tops[-1] - ideal_tops[-2]

    fig, axes = plt.subplots(2, 1, figsize=inches(5.0), sharex=True, gridspec_kw=dict(height_ratios=[1, 1.5], hspace=0.12))
    ax = axes[0]
    ax.plot(bars[:n], price, color=p["INK2"], lw=1.1 * K)
    ax.set_yticks([]); ax.text(0.0, 1.03, "Price (made-up example with a 30-bar cycle)", transform=ax.transAxes, fontsize=pt(17), color=p["INK"])
    ax = axes[1]
    ax.axvspan(n - 1, bars[-1], color=p["SPAN"], lw=0 * K)
    ax.plot(bars, ideal, color=p["AMBER"], lw=1.7 * K, ls=(0, (5, 3)))
    ax.plot(bars[:n], hl, color=p["BLUE"], lw=2.0 * K)
    ax.set_ylim(-2.2, 2.6); ax.set_yticks([0]); ax.set_yticklabels([""])
    arrow = dict(arrowstyle="-|>", lw=1.2 * K, color=p["INK2"], mutation_scale=16 * K)
    both = dict(arrowstyle="<|-|>", lw=1.3 * K, color=p["INK"], mutation_scale=14 * K)
    label = dict(fontsize=pt(15), color=p["INK"])
    a_bar = ideal_tops[1] + 8
    ax.annotate("A  the cycle in the data, isolated", (a_bar, hl[a_bar]), xytext=(a_bar - 30, -1.95), arrowprops=arrow, **label)
    b_bar = ideal_tops[-4] + 7
    ax.annotate("B  the ideal cycle, drawn back from today", (b_bar, ideal[b_bar]), xytext=(b_bar - 120, -1.95), arrowprops=arrow, **label)
    ax.text(n + (bars[-1] - n) / 2, 2.25, "C  projection", ha="center", **label)
    t0, t1 = ideal_tops[-3], ideal_tops[-2]
    ax.annotate("", (t0, 1.35), xytext=(t1, 1.35), arrowprops=both)
    ax.text((t0 + t1) / 2, 1.5, f"D  length: {length} bars", ha="center", **label)
    j = pair[i_size]
    ax.annotate("", (i_size, ideal[i_size]), xytext=(i_size, hl[j]), arrowprops=both)
    ax.text(i_size + 4, 1.12, "E  size difference", **label)
    j = pair[i_timing]
    ax.annotate("", (j, 1.2), xytext=(i_timing, 1.2), arrowprops=both)
    ax.plot([j, j], [hl[j], 1.2], color=p["INK2"], lw=1.2 * K, ls=":"); ax.plot([i_timing, i_timing], [ideal[i_timing], 1.2], color=p["INK2"], lw=1.2 * K, ls=":")
    ax.text((i_timing + j) / 2, 1.38, "F  timing difference", ha="center", **label)
    g0 = n - 1 - length // 2
    ax.annotate("", (g0, -1.45), xytext=(n - 1, -1.45), arrowprops=both)
    ax.text(n - 1, -1.95, "G  the last half cycle: Millard's filter stops\n     here, mine runs to the last bar", ha="right", fontsize=pt(14), color=p["INK"])
    ax.set_xlabel("bars"); ax.set_xlim(0, bars[-1])
    fig.subplots_adjust(left=0.02, right=0.99, top=0.95, bottom=0.08)
    save(fig, p, "fig-stab-11_cycle-explorer-example.png")


if __name__ == "__main__":
    for theme in ("print", "screen"):
        p = use(theme)
        fig_spectra(p)
        fig_verdicts(p)
        fig_explorer(p)
        fig_explorer_example(p)
        print(f"{theme}: 3 figures in {p['OUT'].relative_to(HERE.parent)}")
