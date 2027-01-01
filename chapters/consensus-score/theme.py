"""Colour themes for the consensus score chapter figures (the same palette as the other chapters).

print:  white paper, dark ink, for the printed book (default, writes to charts_print/).
screen: dark background for slides and videos (writes to charts/).

Select with the environment variable CHART_THEME=print|screen, or use figures.py --screen.
Only colours and the output folder change; every drawing stays the same.
Colors differ in lightness, not only in hue: the bullish side is the
dark blue, the bearish side the medium amber, and each has a light tint for shaded zones.
"""
import os

THEME = os.environ.get("CHART_THEME", "print").strip().lower()

PRINT = dict(
    BG="#FFFFFF", INK="#1A1D21", INK2="#3A4350", MUTED="#5F6B78",
    GRID="#E4E7EB", AXIS="#A3ACB6",
    BLUE="#1F5FAD",       # the bullish camp, a cycle with its upswing ahead (dark)
    AMBER="#B06A00",      # the bearish camp, a cycle with its decline ahead (medium)
    GRAY="#A9B2BD",       # helper lines, the quiet zone's edge (light)
    SPAN="#EEF1F4",       # shaded zones (very light)
    BLUE_T1="#BCD2EE",    # bullish tint, stronger (the turn is now)
    BLUE_T2="#E3EDF9",    # bullish tint, lighter (past the turn)
    AMBER_T1="#EDCF9F",   # bearish tint, stronger (the turn is now)
    AMBER_T2="#F8EBD6",   # bearish tint, lighter (past the turn)
    OUT_DIR="charts_print",
)

SCREEN = dict(
    BG="#0F1A2B", INK="#F3EFE6", INK2="#B9C3CF", MUTED="#8C97A6",
    GRID="#22314A", AXIS="#33445F",
    BLUE="#3987E5", AMBER="#E0A63A", GRAY="#5A6A80", SPAN="#16243A",
    BLUE_T1="#1E4A80", BLUE_T2="#16304F", AMBER_T1="#6B4A12", AMBER_T2="#3A2C14",
    OUT_DIR="charts",
)

if THEME not in ("print", "screen"):
    raise SystemExit(f"CHART_THEME must be 'print' or 'screen', not {THEME!r}")

_T = PRINT if THEME == "print" else SCREEN
BG, INK, INK2, MUTED, GRID, AXIS = _T["BG"], _T["INK"], _T["INK2"], _T["MUTED"], _T["GRID"], _T["AXIS"]
BLUE, AMBER, GRAY, SPAN, OUT_DIR = _T["BLUE"], _T["AMBER"], _T["GRAY"], _T["SPAN"], _T["OUT_DIR"]
BLUE_T1, BLUE_T2, AMBER_T1, AMBER_T2 = _T["BLUE_T1"], _T["BLUE_T2"], _T["AMBER_T1"], _T["AMBER_T2"]
