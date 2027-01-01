"""Color themes for the figures of the chapter "The Bitcoin dance" (the palette of the book's other figures).

print:  white paper, dark ink, for the printed book (default, writes to ../figures/print/).
screen: dark background for slides and videos (writes to ../figures/).

Select with the environment variable CHART_THEME=print|screen, or use make_figures.py --screen.
Only colors and the output folder change; every calculation stays the same.
Colors differ in lightness, not only in hue, so the figures also read in black and white.
"""
import os

THEME = os.environ.get("CHART_THEME", "print").strip().lower()

PRINT = dict(
    BG="#FFFFFF", INK="#1A1D21", INK2="#3A4350", MUTED="#5F6B78",
    GRID="#E4E7EB", AXIS="#A3ACB6",
    BLUE="#1F5FAD",    # the indicator line (dark)
    AMBER="#B06A00",   # signals and triggers (medium)
    GRAY="#A9B2BD",    # second line, e.g. the MACD signal line (light)
    SPAN="#EEF1F4",    # shaded zones (very light)
    OUT_DIR="../figures/print",
)

SCREEN = dict(
    BG="#0F1A2B", INK="#F3EFE6", INK2="#B9C3CF", MUTED="#8C97A6",
    GRID="#22314A", AXIS="#33445F",
    BLUE="#3987E5", AMBER="#E0A63A", GRAY="#5A6A80", SPAN="#16243A",
    OUT_DIR="../figures",
)

# Book size: every figure is drawn at the size it prints,
# 300 dpi, no scaling at layout. Font sizes are the printed sizes in points; nothing below 7.5.
WIDTH = 5.4       # inches, the text width of Part 1's page
H_SINGLE = 3.2    # a single chart
H_PANEL = 5.0     # a chart with one panel below it (price and cycle)
H_GRID = 5.4      # two by two
H_PAGE = 6.6      # a full page, only where the figure is the argument
DPI = 300
FS_TEXT, FS_LABEL, FS_TICK, FS_NOTE, FS_TITLE = 9, 9, 8, 8, 10

if THEME not in ("print", "screen"):
    raise SystemExit(f"CHART_THEME must be 'print' or 'screen', not {THEME!r}")

_T = PRINT if THEME == "print" else SCREEN
BG, INK, INK2, MUTED, GRID, AXIS = _T["BG"], _T["INK"], _T["INK2"], _T["MUTED"], _T["GRID"], _T["AXIS"]
BLUE, AMBER, GRAY, SPAN, OUT_DIR = _T["BLUE"], _T["AMBER"], _T["GRAY"], _T["SPAN"], _T["OUT_DIR"]
