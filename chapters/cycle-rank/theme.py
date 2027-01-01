"""Color themes for the Cycle Rank chapter figures (the same palette as the other chapters).

print:  white paper, dark ink, for the printed book (default, writes to charts_print/).
screen: dark background for slides and videos (writes to charts/).

Select with the environment variable CHART_THEME=print|screen.
Only colors and the output folder change; every calculation stays the same.
Colors differ in lightness, not only in hue.

The book canvas (the book's rule): every figure is drawn at the size it prints,
5.4 inches wide (the text width of the page), at 300 dpi, with the font sizes as printed; no scaling at layout.
"""
import os

THEME = os.environ.get("CHART_THEME", "print").strip().lower()

# the book canvas, in inches, and the printed font sizes, in points
WIDTH = 5.4
HEIGHT_SINGLE = 3.2       # a single chart
HEIGHT_WITH_PANEL = 5.0   # a chart with one panel below it
HEIGHT_TWO_BY_TWO = 5.4   # two by two, and the dials
HEIGHT_FULL_PAGE = 7.5    # only where the figure is the argument
DPI = 300
FS_TITLE = 10
FS_NOTE = 8.5             # the line under the title
FS_LABEL = 8.5            # axis labels
FS_TICK = 8
FS_ANNOT = 8              # annotations
FS_SMALL = 7.5            # the floor: nothing smaller

PRINT = dict(
    BG="#FFFFFF", INK="#1A1D21", INK2="#3A4350", MUTED="#5F6B78",
    GRID="#E4E7EB", AXIS="#A3ACB6",
    BLUE="#1F5FAD",    # the spectrum line (dark)
    AMBER="#B06A00",   # the marked peak, the prominence (medium)
    GRAY="#A9B2BD",    # unranked peaks, helper lines (light)
    SPAN="#EEF1F4",    # shaded zones (very light)
    WATER="#D6E4F5",   # the water below the base line (light blue)
    OUT_DIR="charts_print",
)

SCREEN = dict(
    BG="#0F1A2B", INK="#F3EFE6", INK2="#B9C3CF", MUTED="#8C97A6",
    GRID="#22314A", AXIS="#33445F",
    BLUE="#3987E5", AMBER="#E0A63A", GRAY="#5A6A80", SPAN="#16243A", WATER="#1C3A5E",
    OUT_DIR="charts",
)

if THEME not in ("print", "screen"):
    raise SystemExit(f"CHART_THEME must be 'print' or 'screen', not {THEME!r}")

_T = PRINT if THEME == "print" else SCREEN
BG, INK, INK2, MUTED, GRID, AXIS = _T["BG"], _T["INK"], _T["INK2"], _T["MUTED"], _T["GRID"], _T["AXIS"]
BLUE, AMBER, GRAY, SPAN, WATER, OUT_DIR = _T["BLUE"], _T["AMBER"], _T["GRAY"], _T["SPAN"], _T["WATER"], _T["OUT_DIR"]
