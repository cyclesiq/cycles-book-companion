"""S&P 500 figures of the Stability Score chapter (the window of the talk, 1 Feb 2022 to 6 Jun 2025).

fig-stab-04_sp500-three-steps.png       how the score is built: isolate the cycle, draw the ideal cycle back, compare
fig-stab-05_four-cycles-four-scores.png four cycles of the same window, four Stability Scores
fig-stab-13_sp500-after-the-talk.png    the two steady cycles after the talk: the top projected on 6 Jun 2025 against
                                        the top of the cycle in the later data
(py figures_sp500.py --table prints the next-turn table of method-and-numbers.md)

Reads data/sp500_fred.csv (fetch_sp500.py), data/sp500_explorer.csv and data/sp500_scanner_scores.json
(fetch_sp500_scanner.py), and data/sp500_followup.csv (fetch_sp500_followup.py). Run: py figures_sp500.py
"""
import csv
import json
from datetime import date
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
from theme import HERE, K, inches, pt, use, save

DATA = HERE / "data"
SCORES = json.loads((DATA / "sp500_scanner_scores.json").read_text())
W0, W1 = SCORES["window"]["from"], SCORES["window"]["to"]


def load():
    with open(DATA / "sp500_fred.csv") as f:
        price = [(r["date"], float(r["close"])) for r in csv.DictReader(f) if W0 <= r["date"] <= W1]
    with open(DATA / "sp500_explorer.csv") as f:
        rows = list(csv.DictReader(f))
    n = len(price)
    # dates of the projection: business days after the last bar (exchange holidays ignored, close enough for a chart)
    future = np.busday_offset(np.datetime64(W1), np.arange(1, len(rows) - n + 1), roll="forward")
    dates = [date.fromisoformat(d) for d, _ in price] + [d.astype(object) for d in future]
    cols = {k: np.array([float(r[k]) if r[k] else np.nan for r in rows]) for k in rows[0] if k.startswith(("highlighter", "ideal"))}
    return dates, np.array([v for _, v in price]), n, cols


def stability(length):
    return next(p["stabilityScore"] for p in SCORES["peaks"] if round(p["cycleLength"]) == length)


def scaled(x, n):
    return x / np.nanmax(np.abs(x[:n]))


def next_turn(ideal, n):
    """The bar of the ideal cycle's first turn after the last bar of the window (bar n - 1)."""
    for i in range(n, len(ideal) - 1):
        if (ideal[i] - ideal[i - 1]) * (ideal[i + 1] - ideal[i]) <= 0:
            return i
    return len(ideal) - 1


def projection_end(ideal, n, length):
    """A projection is drawn to the cycle's next turn and an eighth of a cycle beyond it (the distance within which
    a turn counts as a hit in the chapter), never as far as a second turn: a static cycle is not held several turns
    ahead in a figure (the book's rule)."""
    return min(next_turn(ideal, n) + int(round(length / 8)), len(ideal) - 1)


def years(ax):
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))


def step_label(ax, text, p):
    ax.text(0.0, 1.04, text, transform=ax.transAxes, ha="left", va="bottom", color=p["INK"], fontsize=pt(18))


def fig_three_steps(p, length=119):
    dates, price, n, cols = load()
    hl, ideal = scaled(cols[f"highlighter_{length}"], n), scaled(cols[f"ideal_{length}"], n)
    end = projection_end(ideal, n, length)
    fig, axes = plt.subplots(4, 1, figsize=inches(5.4), sharex=True,
                             gridspec_kw=dict(height_ratios=[1.25, 1, 1, 1.15], hspace=0.42))
    ax = axes[0]
    ax.plot(dates[:n], price, color=p["INK2"], lw=1.2 * K)
    step_label(ax, "S&P 500, daily", p)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:,.0f}"))
    ax = axes[1]
    ax.plot(dates[:n], hl[:n], color=p["BLUE"], lw=1.6 * K)
    step_label(ax, f"1   Isolate the {length}-day cycle: what is much longer or much shorter filtered out", p)
    ax = axes[2]
    ax.axvspan(dates[n - 1], dates[end], color=p["SPAN"], lw=0 * K)
    ax.plot(dates[:end + 1], ideal[:end + 1], color=p["AMBER"], lw=1.6 * K, ls=(0, (5, 3)))
    step_label(ax, f"2   Draw the ideal {length}-day cycle back from today (and forward to its next turn)", p)
    ax = axes[3]
    ax.axvspan(dates[n - 1], dates[end], color=p["SPAN"], lw=0 * K)
    ax.plot(dates[:end + 1], ideal[:end + 1], color=p["AMBER"], lw=1.6 * K, ls=(0, (5, 3)))
    ax.plot(dates[:n], hl[:n], color=p["BLUE"], lw=1.8 * K)
    step_label(ax, f"3   Compare, the newest repetitions counting most:  Stability Score {stability(length):.2f}", p)
    for a in axes[1:]:
        a.set_ylim(-1.35, 1.35); a.set_yticks([0]); a.set_yticklabels([""])
    years(axes[-1])
    fig.subplots_adjust(left=0.06, right=0.99, top=0.95, bottom=0.05)
    save(fig, p, "fig-stab-04_sp500-three-steps.png")


def fig_four_cycles(p, lengths=(173, 119, 52, 140)):
    dates, price, n, cols = load()
    order = sorted(lengths, key=lambda L: -stability(L))
    fig, axes = plt.subplots(len(order), 1, figsize=inches(5.0), sharex=True, gridspec_kw=dict(hspace=0.38))
    for ax, L in zip(axes, order):
        hl, ideal = scaled(cols[f"highlighter_{L}"], n), scaled(cols[f"ideal_{L}"], n)
        end = projection_end(ideal, n, L)
        ax.axvspan(dates[n - 1], dates[end], color=p["SPAN"], lw=0 * K)
        ax.plot(dates[:end + 1], ideal[:end + 1], color=p["AMBER"], lw=1.5 * K, ls=(0, (5, 3)))
        ax.plot(dates[:n], hl[:n], color=p["BLUE"], lw=1.7 * K)
        s = stability(L)
        ax.text(0.0, 1.04, f"{L}-day cycle", transform=ax.transAxes, ha="left", va="bottom", color=p["INK"], fontsize=pt(18))
        ax.text(1.0, 1.04, f"Stability Score {s:.2f}", transform=ax.transAxes, ha="right", va="bottom",
                color=p["BLUE"] if s >= 0.5 else p["INK2"], fontsize=pt(18), fontweight="semibold")
        ax.set_ylim(-1.35, 1.35); ax.set_yticks([0]); ax.set_yticklabels([""])
    years(axes[-1])
    fig.text(0.02, 0.012, "blue: the S&P 500 cycle, isolated     dashed: the ideal cycle     shaded: the same wave, on to its next turn",
             color=p["MUTED"], fontsize=7.5)
    fig.subplots_adjust(left=0.02, right=0.99, top=0.95, bottom=0.08)
    save(fig, p, "fig-stab-05_four-cycles-four-scores.png")


def followup():
    """The projection of 6 Jun 2025 and the later band-passed cycle, per cycle of the talk (data/sp500_followup.csv)."""
    with open(DATA / "sp500_followup.csv") as f:
        rows = list(csv.DictReader(f))
    dates = [r["date"] for r in rows]
    cols = {k: np.array([float(r[k]) if r[k] else np.nan for r in rows]) for k in rows[0] if k != "date"}
    return dates, cols


def first_top(x, start, half):
    """The first bar after start that is the highest point within half bars on both sides."""
    return next(i for i in range(start, len(x) - half) if x[i] == np.nanmax(x[max(0, i - half):i + half + 1]))


def next_turns():
    """The table of the companion page: each cycle's next projected turn after 6 Jun 2025 against the turn that came."""
    dates, cols = followup()
    cut = dates.index(W1)
    print("cycle      Stability   next projected turn   the turn that came   off by (trading days)")
    for L in (173, 119, 52, 140):
        proj, later = cols[f"projection_{L}"], cols[f"later_{L}"]
        q = int(round(L / 4))
        i, kind = min((first_top(proj, cut + 1, q), "top"), (first_top(-proj, cut + 1, q), "low"))
        sign = 1 if kind == "top" else -1
        same = [t for t in range(cut + 1 - q, len(later) - q) if sign * later[t] == np.nanmax(sign * later[t - q:t + q + 1])]
        j = min(same, key=lambda t: abs(t - i))
        print(f"{L:>4} days   {stability(L):.2f}        {kind} {dates[i]}        {dates[j]}           {j - i:+d} "
              f"({'hit' if abs(j - i) <= L / 8 else 'miss'})")


def fig_after_the_talk(p, lengths=(119, 173), span=("2025-05-01", "2025-10-31")):
    """The two steady cycles of the talk after its last bar: the projection of 6 Jun 2025 against the cycle as the data
    later held it, both in index points on one scale (from May, after the April 2025 sell-off, which dwarfs the later swings)."""
    dates, cols = followup()
    cut_all = dates.index(W1)
    with open(DATA / "sp500_fred.csv") as f:
        close = {r["date"]: float(r["close"]) for r in csv.DictReader(f)}
    i0, i1 = dates.index(next(x for x in dates if x >= span[0])), dates.index(max(x for x in dates if x <= span[1])) + 1
    d = [date.fromisoformat(x) for x in dates[i0:i1]]
    cut = cut_all - i0
    price = np.array([close[x] for x in dates[i0:i1]])

    fig, axes = plt.subplots(3, 1, figsize=inches(5.0), sharex=True, gridspec_kw=dict(height_ratios=[1.1, 1, 1], hspace=0.42))
    ax = axes[0]
    ax.axvspan(d[cut], d[-1], color=p["SPAN"], lw=0 * K)
    ax.plot(d, price, color=p["INK2"], lw=1.4 * K)
    ax.text(0.0, 1.05, "S&P 500", transform=ax.transAxes, fontsize=pt(18), color=p["INK"])
    ax.text(d[cut], 1.0, "  after the talk", transform=ax.get_xaxis_transform(), ha="left", va="top", fontsize=pt(15), color=p["MUTED"])
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: f"{v:,.0f}"))
    for k, L in enumerate(lengths, start=1):
        proj, later = cols[f"projection_{L}"][i0:i1], cols[f"later_{L}"][i0:i1]
        q = int(round(L / 4))
        i_proj, i_real = first_top(proj, cut + 1, q), first_top(later, cut + 1, q)
        ax = axes[k]
        ax.axvspan(d[cut], d[-1], color=p["SPAN"], lw=0 * K)
        ax.plot(d, proj, color=p["AMBER"], lw=1.8 * K, ls=(0, (5, 3)))              # both in index points, nothing stretched
        ax.plot(d, later, color=p["BLUE"], lw=2.0 * K)
        ax.plot([d[i_proj]], [proj[i_proj]], marker="v", ms=12 * K * 2, color=p["AMBER"], zorder=4)
        ax.plot([d[i_real]], [later[i_real]], marker="o", ms=10 * K * 2, color=p["BLUE"], zorder=4)
        came = "came on the day" if i_proj == i_real else f"came {d[i_real].day} {d[i_real]:%b}"
        ax.annotate(f"projected top {d[i_proj].day} {d[i_proj]:%b}, {came}", (d[i_proj], max(proj[i_proj], later[i_real])),
                    xytext=(0 * K, 18 * K), textcoords="offset points", fontsize=pt(15), color=p["INK"], ha="center", va="bottom")
        ax.text(0.0, 1.05, f"{L}-day cycle", transform=ax.transAxes, fontsize=pt(18), color=p["INK"])
        ax.text(1.0, 1.05, f"Stability Score {stability(L):.2f} on 6 Jun 2025", transform=ax.transAxes, ha="right", fontsize=pt(17),
                color=p["BLUE"], fontweight="semibold")
        top = 1.15 * max(np.nanmax(np.abs(proj)), np.nanmax(np.abs(later)))
        ax.set_ylim(-top, 1.35 * top); ax.set_yticks([0]); ax.set_yticklabels([""])
        axes[0].plot([d[i_real]], [price[i_real]], marker="o", ms=9 * K * 2, color=p["BLUE"], zorder=4)
        axes[0].annotate(f"top of the {L}-day cycle", (d[i_real], price[i_real]), xytext=(-8 * K, 12 * K), textcoords="offset points",
                         ha="right", fontsize=pt(15), color=p["BLUE"])
    axes[-1].xaxis.set_major_locator(mdates.MonthLocator())
    axes[-1].xaxis.set_major_formatter(mdates.DateFormatter("%b"))
    fig.text(0.02, 0.012, "dashed: the cycle as projected on 6 Jun 2025, the last bar shown on stage      blue: the cycle as the data later held it\n"
             "both in index points, on the same scale      shaded: after the talk", color=p["MUTED"], fontsize=pt(15))
    fig.subplots_adjust(left=0.06, right=0.99, top=0.95, bottom=0.1)
    save(fig, p, "fig-stab-13_sp500-after-the-talk.png")

if __name__ == "__main__":
    import sys
    if "--table" in sys.argv:
        next_turns()
        raise SystemExit
    for theme in ("print", "screen"):
        p = use(theme)
        fig_three_steps(p)
        fig_four_cycles(p)
        fig_after_the_talk(p)
        print(f"{theme}: 3 figures in {p['OUT'].relative_to(HERE.parent)}")
