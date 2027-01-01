"""Colour themes for the figures of the dynamic cyclic channels chapter (the book's palette).

print:  white paper, dark ink, for the printed book (default, writes to ../figures/print/).
screen: dark background for slides and videos (writes to ../figures/).

Select with the environment variable CHART_THEME=print|screen, or use make_figures.py --screen.
Only colours and the output folder change; every calculation stays the same.

The canvas is the book's: every figure is drawn at the size it prints,
5.4 inches wide (the text width of Part 1's page), 3.2 inches high for a single chart, 5.0 for
a chart with one panel below it, 5.4 for two by two, 7.5 for a full page; 300 dpi; the font
sizes are the printed sizes (labels, ticks and annotations 8 to 9 pt, titles 10 pt, nothing
below 7.5 pt); no scaling at layout.
Colors differ in lightness, not only in hue: the long channel is the
darkest line, the medium channel the book's blue, the short channel amber, price the ink.
"""
import os

WIDTH = 5.4                                            # inches: the text width of the page
HEIGHT = dict(single=3.2, panel=5.0, grid=5.4, page=7.5)   # inches, by the kind of figure
DPI = 300
FS = dict(base=8.5, tick=8, label=8.5, title=10, legend=8, note=8, mark=8.5)   # points, as printed

THEME = os.environ.get("CHART_THEME", "print").strip().lower()

PRINT = dict(
    BG="#FFFFFF", INK="#1A1D21", INK2="#3A4350", MUTED="#5F6B78",
    GRID="#E4E7EB", AXIS="#A3ACB6",
    BLUE="#1F5FAD",     # the medium channel, the centered average, the cycle model (medium)
    DARK="#15386B",     # the long channel (dark)
    AMBER="#BF7A14",    # the short channel (lighter, warm)
    GRAY="#A9B2BD",     # the trailing average and helper lines (light)
    SPAN="#EEF1F4",     # shaded zones: the blind zone, the continuation (very light)
    GREEN="#1E7A4C",    # the trigger, the market's low
    RED="#B3261E",      # the gap, the blind zone's label, theory's low
    MAGENTA="#C06AA8",  # the ideal composite (lighter than the blue it is drawn against)
    OUT_DIR=os.path.join("..", "figures", "print"),
)

SCREEN = dict(
    BG="#0F1A2B", INK="#F3EFE6", INK2="#B9C3CF", MUTED="#8C97A6",
    GRID="#22314A", AXIS="#33445F",
    BLUE="#3987E5", DARK="#A9CBF5", AMBER="#E0A63A", GRAY="#5A6A80", SPAN="#16243A",
    GREEN="#3DBF84", RED="#E36C62", MAGENTA="#D48AC3",
    OUT_DIR=os.path.join("..", "figures"),
)

if THEME not in ("print", "screen"):
    raise SystemExit(f"CHART_THEME must be 'print' or 'screen', not {THEME!r}")

_T = PRINT if THEME == "print" else SCREEN
BG, INK, INK2, MUTED, GRID, AXIS = _T["BG"], _T["INK"], _T["INK2"], _T["MUTED"], _T["GRID"], _T["AXIS"]
BLUE, DARK, AMBER, GRAY, SPAN = _T["BLUE"], _T["DARK"], _T["AMBER"], _T["GRAY"], _T["SPAN"]
GREEN, RED, MAGENTA, OUT_DIR = _T["GREEN"], _T["RED"], _T["MAGENTA"], _T["OUT_DIR"]
