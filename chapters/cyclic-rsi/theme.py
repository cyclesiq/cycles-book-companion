"""Colour themes for the cyclic RSI chapter figures (the same palette as the technical analysis chapter).

print:  white paper, dark ink, for the printed book (default, writes to charts_print/).
screen: dark background for slides and videos (writes to charts/).

Select with the environment variable CHART_THEME=print|screen.
Only colours and the output folder change; every calculation stays the same.
The palette follows the seasonality chapter, so the book's figures look alike.
Colors differ in lightness, not only in hue (the book's rule for its figures).
"""
import os

THEME = os.environ.get("CHART_THEME", "print").strip().lower()

PRINT = dict(
    BG="#FFFFFF", INK="#1A1D21", INK2="#3A4350", MUTED="#5F6B78",
    GRID="#E4E7EB", AXIS="#A3ACB6",
    BLUE="#1F5FAD",    # the indicator line (dark)
    AMBER="#B06A00",   # signals and triggers (medium)
    RED="#D9402F",     # signal arrows at tops (the technical analysis chapter's red)
    GREEN="#2A7F4F",   # signal arrows at bottoms (the book's rule: red for tops, green for bottoms)
    GRAY="#A9B2BD",    # second line, e.g. the MACD signal line (light)
    SPAN="#EEF1F4",    # shaded zones (very light)
    OUT_DIR="charts_print",
)

SCREEN = dict(
    BG="#0F1A2B", INK="#F3EFE6", INK2="#B9C3CF", MUTED="#8C97A6",
    GRID="#22314A", AXIS="#33445F",
    BLUE="#3987E5", AMBER="#E0A63A", RED="#F0705F", GREEN="#4FB07A", GRAY="#5A6A80", SPAN="#16243A",
    OUT_DIR="charts",
)

if THEME not in ("print", "screen"):
    raise SystemExit(f"CHART_THEME must be 'print' or 'screen', not {THEME!r}")

_T = PRINT if THEME == "print" else SCREEN
BG, INK, INK2, MUTED, GRID, AXIS = _T["BG"], _T["INK"], _T["INK2"], _T["MUTED"], _T["GRID"], _T["AXIS"]
BLUE, AMBER, GRAY, SPAN, OUT_DIR = _T["BLUE"], _T["AMBER"], _T["GRAY"], _T["SPAN"], _T["OUT_DIR"]
RED, GREEN = _T["RED"], _T["GREEN"]
