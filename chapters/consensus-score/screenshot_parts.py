"""Figure CS1: three parts of one screen of the Cycles IQ application, set larger so that they can be read in print.

    python screenshot_parts.py              # -> charts_print/cs-c12_app-screenshot.png
    python screenshot_parts.py --to-book    # also copy it to ../figures/print

The source is the author's own screenshot of the application (source/cs1_app-screenshot_dow_2007-07-19_lars_v3_2x_whole-window.png,
2,578 by 1,784 pixels, a screen of 1,289 by 892 captured at twice the pixels): the Dow Jones Industrial Average
with its last close on 19 July 2007. At the book's text width the whole screen would print its interface text at
about 4 points. So this script cuts three rectangles out
of the screenshot and places them on one canvas: the price chart, the line that names the in-sample window, and
the consensus panel with its dial. Nothing is retouched, painted over or redrawn. The parts are only cut, scaled
and placed.

The screenshot is not part of the companion repository. The script is here to show how Figure CS1 was made; it
runs only with a screenshot of your own of the same size at that path.

The canvas is 5.4 by 5.4 inches at 300 dpi, the book's text width.
"""
import os
import shutil
import sys

from PIL import Image

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "source", "cs1_app-screenshot_dow_2007-07-19_lars_v3_2x_whole-window.png")
NAME = "cs-c12_app-screenshot.png"
DPI = 300
W = H = int(5.4 * DPI)

# (left, top, right, bottom) in the screenshot's pixels, and the width each part gets on the canvas in inches
CHART = ((49, 192, 1692, 1056), 5.4)      # the price chart with its price axis and its time axis (304 dpi)
WINDOW = ((594, 1104, 1288, 1140), 3.3)   # the line "In-Sample: ... (1204/4867 bars)" (210 dpi)
PANEL = ((1704, 1180, 2528, 1736), 3.3)   # the consensus panel: the two camps and the dial (250 dpi)
GAP = int(0.07 * DPI)


def part(img, box, width_in):
    cut = img.crop(box)
    w = int(width_in * DPI)
    h = round(cut.height * w / cut.width)
    return cut.resize((w, h), Image.LANCZOS)


def main():
    img = Image.open(SRC).convert("RGB")
    canvas = Image.new("RGB", (W, H), "white")
    y = 0
    for box, width_in in (CHART, WINDOW, PANEL):
        p = part(img, box, width_in)
        canvas.paste(p, ((W - p.width) // 2, y))
        y += p.height + GAP
    assert y - GAP <= H, f"the parts are {y - GAP} pixels high, the canvas {H}"
    out = os.path.join(BASE, "charts_print")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    canvas.save(path, dpi=(DPI, DPI))
    print("wrote", os.path.relpath(path, BASE), f"({y - GAP} of {H} pixels used)")
    if "--to-book" in sys.argv:
        dest = os.path.join(BASE, "..", "figures", "print")
        os.makedirs(dest, exist_ok=True)
        shutil.copy(path, os.path.join(dest, NAME))


if __name__ == "__main__":
    main()
