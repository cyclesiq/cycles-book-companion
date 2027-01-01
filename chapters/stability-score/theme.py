"""Colors and chart style for the Stability Score figures (the same palettes as the other chapters).

Book size (the book's rule): every figure is drawn at the size it prints, 5.4 inches wide (the text width of Part 1's
page), at 300 dpi, with the fonts at their printed size (labels and annotations 8 to 9 pt, titles 10 pt, nothing below
7.5 pt). The scripts were written on a 16.64-inch canvas; K maps every size onto the page, so the proportions stay.
The height of each figure is chosen in its script (3.2 in a single chart, 5.0 with a panel below, 5.4 two by two or dials,
7.5 a full page) and listed in README.md.

print:  white paper, dark ink, the book version          -> ../figures/print/
screen: dark background, for videos and slides           -> ../figures/
Only colors and the output folder differ; every figure is drawn the same way.
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

HERE = Path(__file__).resolve().parent
WIDTH = 5.4                                  # the book's text width in inches
K = WIDTH / 16.64                            # the scripts' sizes were set on a 16.64-inch canvas
FLOOR = 7.5                                  # no printed font below 7.5 pt


def pt(size):
    """A font size written for the old canvas, at its printed size (never below the floor)."""
    return max(FLOOR, size * K)


def inches(height):
    """The figure size for the book: 5.4 inches wide and the given printed height."""
    return (WIDTH, height)

PALETTES = {
    "print": dict(BG="#FFFFFF", INK="#1A1D21", INK2="#3A4350", MUTED="#5F6B78", GRID="#E4E7EB", AXIS="#A3ACB6",
                  AMBER="#B06A00", BLUE="#1F5FAD", GRAY="#A9B2BD", SPAN="#EEF1F4", OUT=HERE.parent / "figures" / "print",
                  DIAL_FACE=None, DIAL_ZONE="#EEF1F4", DIAL_RING="#A3ACB6"),
    "screen": dict(BG="#0F1A2B", INK="#F3EFE6", INK2="#B9C3CF", MUTED="#8C97A6", GRID="#22314A", AXIS="#33445F",
                   AMBER="#C98500", BLUE="#3987E5", GRAY="#5A6A80", SPAN="#16243A", OUT=HERE.parent / "figures",
                   DIAL_FACE="#1A2A43", DIAL_ZONE="#29405F", DIAL_RING="#5A7091"),   # on a dark screen the dial needs its own face
}

for f in ("plex1.ttf", "plex2.ttf"):
    font_manager.fontManager.addfont(str(HERE / "fonts" / f))


def use(theme):
    """Set the matplotlib style for one theme and return its palette."""
    p = PALETTES[theme]
    plt.rcParams.update({
        "font.family": "IBM Plex Sans", "font.size": 8.5, "text.color": p["INK2"],
        "lines.linewidth": 1.5 * K, "axes.linewidth": 0.8 * K * 2, "lines.markersize": 6 * K * 2,
        "xtick.labelsize": 8, "ytick.labelsize": 8, "axes.labelsize": 8.5, "legend.fontsize": 8,
        "axes.facecolor": p["BG"], "figure.facecolor": p["BG"], "savefig.facecolor": p["BG"],
        "axes.edgecolor": p["AXIS"], "axes.labelcolor": p["INK2"], "xtick.color": p["MUTED"], "ytick.color": p["MUTED"],
        "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
        "axes.grid": True, "grid.color": p["GRID"], "grid.linewidth": 0.4, "axes.axisbelow": True,
        "xtick.major.size": 0, "ytick.major.size": 0, "axes.titlesize": 10, "axes.titlecolor": p["INK"],
        "xtick.major.pad": 2.5, "ytick.major.pad": 2.5,
    })
    p["OUT"].mkdir(parents=True, exist_ok=True)
    return p


def save(fig, p, name):
    fig.savefig(p["OUT"] / name, dpi=300)
    plt.close(fig)
