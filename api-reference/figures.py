"""Figure to the reference "The cycles API" (README.md): the map of the book's chapters to the routes and fields of
the API. The figure is not in the book.

    python figures.py               # print theme (white paper) -> charts_print/
    python figures.py --screen      # dark screen theme           -> charts/
    python figures.py --to-book     # also copy the figure to ../figures/print (screen: ../figures)

CA1  The book and the cycles API: each chapter (or question) of the book in the order of its sections, the
     route that returns its numbers, and the fields that carry them. Route and field names as the live API
     documentation gives them (https://api.cyclesiq.com/apidocs, read 23 Oct 2026).

Nothing here calls the API or measures anything; the figure is drawn from the table below.

Book size: drawn at the size of a printed page, 5.4 inches wide (the text width of the page),
6.6 inches high (a full page: the figure is the map the whole reference walks through; 6.6 in is the
highest figure the book's layout places without scaling), 300 dpi, the font sizes
as printed (routes and fields 8 pt, chapter names 8.5 pt, section names 9 pt, nothing below 7.5 pt). Each
chapter stands on its own line, its routes and fields in two columns below it. No scaling at layout.
"""
import os, shutil, sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import Rectangle

if "--screen" in sys.argv:
    os.environ["CHART_THEME"] = "screen"
from theme import BG, INK, INK2, MUTED, GRID, BLUE, SPAN, OUT_DIR, THEME

BASE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(BASE, OUT_DIR)
os.makedirs(OUT, exist_ok=True)
for f in ("plex1.ttf", "plex2.ttf"):
    fm.fontManager.addfont(os.path.join(BASE, "fonts", f))
plt.rcParams.update({"font.family": "IBM Plex Sans", "font.size": 9, "text.color": INK2,
                     "figure.facecolor": BG, "savefig.facecolor": BG})
MONO = "DejaVu Sans Mono"   # ships with matplotlib

# (section, [(chapter or question, route lines, field lines), ...]), in the order of the book
MAP = [
    ("Detect", [
        ("The Cycle Scanner in short",
         ["POST /api/cycles/CycleScanner"],
         ["cycleLength · amplitude · strength",
          "phase · phaseStatus (current)",
          "avgPhase · avgPhaseStatus (average)"]),
        ("Better technical analysis with cycles",
         ["the same scan"],
         ["cycleLength of the dominant cycle",
          "(half of it for your indicator)"]),
        ("When the RSI learned to keep the beat",
         ["POST /api/DSP/CRSI"],
         ["crsi · ub · lb"]),
    ]),
    ("Trust", [
        ("Before you trust a peak",
         ["the scan"],
         ["bartelsValue (gate: bartelsLimit)"]),
        ("What the eye sees in a spectrum",
         ["the scan, with dominantPeakFinder", "POST /api/cycles/CycleSpectrumPeakFinder"],
         ["dominantRank", "(gate: dominantPeakFinderBartels)"]),
        ("The Cycle Stability Score",
         ["the scan, with useStability", "POST /api/cycles/CycleDetails"],
         ["stabilityScore", "cycleHighlighter"]),
        ("The Cycle Consensus Score",
         ["POST /api/CycleConsensus/calculate", "(or the scan, with includeConsensus)"],
         ["combinedScore", "bullishConsensus · bearishConsensus",
          "toppingCycles · fallingCycles", "bottomingCycles · risingCycles",
          "crsiScore · crsiSignal"]),
        ("The morning before the move",
         ["the consensus route"],
         ["(last 1,200 closes, defaults)"]),
    ]),
    ("Proof of the pudding", [
        ("The Bitcoin dance: walking forward",
         ["PUT /api/datasets/{name}", "then ?datasetid= with maxbars, from, to"],
         ["analysedWindow"]),
    ]),
    ("Your turn", [
        ("Hurst's envelope rebuilt: dynamic cyclic channels",
         ["(a route is planned)"],
         []),
        ("The next turn",
         ["POST /api/cycles/CycleExplorer"],
         ["nexttop · nextlow (bars ahead)"]),
        ("Your AI",
         ["MCP server api.cyclesiq.com/mcp"],
         ["the same analyses, as tools"]),
    ]),
]

# book size, in inches
W, H, DPI = 5.4, 6.6, 300
FS_MONO, FS_CHAPTER, FS_PART, FS_HEAD = 8, 8.5, 9, 8
X_LEFT, X_FIELDS, X_RIGHT = 0.05, 2.92, 5.35
LINE, CH_LINE, PART_H, HEAD_H, PAD = 0.125, 0.150, 0.200, 0.19, 0.020


def save(fig, name):
    path = os.path.join(OUT, name + ".png")
    fig.savefig(path, dpi=DPI)          # no cropping: the file is exactly W by H inches
    plt.close(fig)
    print("wrote", path)
    if "--to-book" in sys.argv:
        dest = os.path.join(BASE, "..", "figures", "print" if THEME == "print" else "")
        os.makedirs(dest, exist_ok=True)
        shutil.copy(path, os.path.join(dest, name + ".png"))
        print("copied to", dest)


def natural_height():
    h = HEAD_H + len(MAP) * PART_H
    for _, entries in MAP:
        for _, routes, fields in entries:
            h += 2 * PAD + CH_LINE + max(len(routes), len(fields)) * LINE
    return h


def fig_ca1():
    need = natural_height()
    if need > H:
        raise SystemExit(f"CA1 needs {need:.2f} in, more than the {H} in of the canvas")
    s = H / need                      # spread the rows evenly over the full page
    fig = plt.figure(figsize=(W, H))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W)
    ax.set_ylim(H, 0)                 # inches, from the top
    ax.axis("off")

    y = 0.0
    for x, label in ((X_LEFT, "Route"), (X_FIELDS, "Fields")):
        ax.text(x, y + HEAD_H * s / 2, label, va="center", ha="left", color=MUTED, fontsize=FS_HEAD, fontweight="bold")
    y += HEAD_H * s
    ax.plot([0, W], [y, y], color=INK2, lw=0.8)

    for part, entries in MAP:
        ax.add_patch(Rectangle((0, y), W, PART_H * s, color=SPAN, lw=0))
        ax.text(X_LEFT, y + PART_H * s / 2, part, va="center", ha="left", color=INK, fontsize=FS_PART, fontweight="bold")
        y += PART_H * s
        for i, (chapter, routes, fields) in enumerate(entries):
            top = y + PAD * s
            ax.text(X_LEFT, top + CH_LINE * s / 2, chapter, va="center", ha="left", color=INK,
                    fontsize=FS_CHAPTER, fontweight="bold")
            top += CH_LINE * s
            for k, r in enumerate(routes):
                plain = not r.startswith(("POST", "PUT", "GET", "MCP"))
                ax.text(X_LEFT, top + LINE * s * (k + 0.5), r, va="center", ha="left",
                        color=INK2 if plain else BLUE, fontsize=FS_MONO, family=MONO,
                        fontstyle="italic" if plain else "normal")
            for k, fd in enumerate(fields):
                plain = fd.startswith("(") or fd.startswith("the ")
                ax.text(X_FIELDS, top + LINE * s * (k + 0.5), fd, va="center", ha="left",
                        color=MUTED if plain else INK2, fontsize=FS_MONO, family=MONO)
            y = top + max(len(routes), len(fields)) * LINE * s + PAD * s
            if i < len(entries) - 1:
                ax.plot([X_LEFT, W], [y, y], color=GRID, lw=0.6)
    ax.plot([0, W], [y, y], color=INK2, lw=0.8)

    # nothing may run past the right edge of the text width
    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    widest = max(tx.get_window_extent(r).x1 for tx in ax.texts) / DPI
    if widest > X_RIGHT + 0.001:
        raise SystemExit(f"CA1: text runs to {widest:.2f} in, past {X_RIGHT} in")
    save(fig, "ca1_book-and-api-map")


if __name__ == "__main__":
    fig_ca1()
