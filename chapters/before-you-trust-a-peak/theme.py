"""Print theme and book canvas for the figures of "Before you trust a peak" (white paper, dark ink).

The same print colours as in the other chapters; they differ in lightness,
not only in hue, so the figures also read in grayscale. The canvas and the font sizes follow the book's rule:
every figure is drawn at the size it prints, on the 5.4-inch text width of Part 1's page, at
300 dpi, with the fonts at their printed size (labels, ticks and annotations 8 to 9 pt, titles 10 pt, nothing below
7.5 pt), so that nothing is scaled at layout.
"""
import os

BG = "#FFFFFF"; INK = "#1A1D21"; INK2 = "#3A4350"; MUTED = "#5F6B78"
GRID = "#E4E7EB"; AXIS = "#A3ACB6"; AMBER = "#B06A00"; BLUE = "#1F5FAD"; GRAY = "#A9B2BD"
AMBERT = "#9A5A00"; SPAN = "#EEF1F4"
OUT_DIR = "../figures/print"

WIDTH = 5.4                                               # the text width of Part 1's page, inches
H_SINGLE, H_PANEL, H_GRID, H_PAGE = 3.2, 5.0, 5.4, 7.5    # one chart; a chart with a panel below; two by two or dials; a full page
DPI = 300
FS, FS_SMALL, FS_TITLE = 8.5, 7.5, 10                     # labels, ticks and annotations; the smallest allowed; titles
LW = 0.8                                                  # a data line


def setup():
    """Register the chapter's fonts and set matplotlib to the book canvas; returns pyplot."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager as fm
    base = os.path.dirname(os.path.abspath(__file__))
    for f in ("plex1.ttf", "plex2.ttf"):
        fm.fontManager.addfont(os.path.join(base, "fonts", f))
    plt.rcParams.update({
        "font.family": "IBM Plex Sans", "font.size": FS, "text.color": INK2,
        "axes.facecolor": BG, "figure.facecolor": BG, "savefig.facecolor": BG,
        "axes.edgecolor": AXIS, "axes.linewidth": 0.6, "axes.labelcolor": INK2, "axes.labelsize": FS,
        "xtick.color": MUTED, "ytick.color": MUTED, "xtick.labelsize": FS, "ytick.labelsize": FS,
        "xtick.major.pad": 2, "ytick.major.pad": 2, "xtick.major.size": 0, "ytick.major.size": 0,
        "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
        "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.5, "axes.axisbelow": True,
        "axes.titlesize": FS_TITLE, "axes.titlecolor": INK, "lines.linewidth": LW,
        "figure.dpi": DPI, "savefig.dpi": DPI,
    })
    return plt
