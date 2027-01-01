# The Cycle Scanner in short: the figure scripts

Scripts for the chapter "The Cycle Scanner in short: how a cycle is measured". They draw the chapter's two
figures from the answers of the cycles API (https://api.cyclesiq.com/apidocs) on the book's running example,
the S&P 500 scanned as if today were 22 November 2022, on 1,200 daily closes. The measuring is the API's; the companion carries no engine code of its own (the author's
decision: the knowledge is open in the book and on the companion page, the way to use it is the API). The
`data/` folder is not in this repository. `fetch_yahoo.py` downloads the closes, and `scan_with_api.py` asks
the API with your own key and writes the file that `figures.py` reads. So the figures need a key once.

## Run it

```
python -m pip install numpy matplotlib yfinance
python fetch_yahoo.py                # the daily S&P 500 and Dow closes from Yahoo Finance -> data/
python scan_with_api.py              # the API calls with your own key (CYCLESIQ_API_KEY) -> data/scan_gspc_2022-11-22.json
python scan_with_api.py DJI          # optional: the Dow on the same window
python figures.py                    # SF1 and SF2, print theme (white paper) -> charts_print/
python figures.py --screen           # dark screen theme -> charts/
```

All paths are relative to this folder, so it runs from anywhere and from a clean copy. `figures.py` takes
about five seconds. With `--to-book` it also copies the figures to `../figures/print`, the layout of the
book's own folders; you do not need it.

Tested with Python 3.13, numpy 2.5, matplotlib 3.11 (22 Oct 2026) and Python 3.13.7, numpy
2.4.3, matplotlib 3.10.8 (6 Nov 2026, the redraw at book size). `scan_with_api.py` was run on 19 Nov 2026 with a key against the live API and wrote the book's two files (the scan of 22 November 2022).

## Book size

The figures are drawn at the size they print, so nothing is scaled at layout (`theme.py`): 5.4 inches wide
(the text width of the page), 300 dpi, font sizes in printed points (titles 10, axis labels, ticks and
annotations 8 to 8.5, notes and the table 7.5 to 8, nothing below 7.5). Colors differ in lightness; in
grayscale the lines and markers also differ in weight and shape.

| Figure file | Height | Why this height |
|---|---|---|
| `sf1_four-steps` | 5.4 in (1,620 x 1,620 px) | two by two |
| `sf2_why-goertzel` | 3.2 in (1,620 x 960 px) | a single chart |

## Files

| File | What it does |
|---|---|
| `figures.py` | draws SF1 and SF2 from `data/scan_gspc_2022-11-22.json`; the one computation of its own is numpy's FFT of the swing, for the grid picture in SF2 |
| `scan_with_api.py` | calls the API's Detrend route (the trend and the swing around it) and Cycle Scanner route (spectrum and every peak, `bartelsLimit 0`; a second call with the default gate for the strength as the default list shows it) on the 1,200 closes that end on the scan day, with your own key, and saves the answers |
| `fetch_yahoo.py` | downloads the daily S&P 500 (`^GSPC`) and Dow (`^DJI`) closes from Yahoo Finance (the closes as quoted) |
| `data/scan_gspc_2022-11-22.json` | written by `scan_with_api.py`, not in this repository: the API's answers the book uses for the S&P 500: the dates, the trend, the swing, the spectrum (one amplitude per cycle length from 5 to 400 days) and the 20 peaks with phase, strength, Bartels score, Stability Score and Rank |
| `data/scan_dji_2022-11-22.json` | written by `scan_with_api.py DJI`, not in this repository: the same for the Dow (18 peaks); the chapter quotes its rank 1 and rank 2 |
| `method-and-numbers.md` | the settings, the published sources of the three algorithms and the numbers behind the figures (the companion page) |
| `theme.py` | print and screen colors (the same palette as the other chapters) and the book size: canvas width, heights, dpi, printed font sizes |
| `fonts/` | IBM Plex Sans 400 and 600 with its SIL Open Font License (`OFL.txt`) |

The closes are not in this folder (they belong to the index providers and Yahoo); each reader downloads
them with `fetch_yahoo.py`. The API's answers are not here either: they hold the trend and the swing, whose
sum is the close. `scan_with_api.py` writes them again.

## Which figure shows what

| Figure file | What |
|---|---|
| `sf1_four-steps` | four panels, two by two: the window with the trend the API's filter draws; the swing around the trend; the spectrum from 30 to 400 days with every peak (filled: Bartels at least 49, open: below) and the three ranked lengths labeled; the whole list of the peaks that pass the gate (13), sorted by strength, with the Rank |
| `sf2_why-goertzel` | the same swing read on the FFT's grid (stems at 1,200 bars divided by a whole number of waves) and on the API's grid of every day: the 287-day peak read at 300 by the FFT and 7 percent lower, with grid points at 240 and 300 days and none at 287 |

## Licence

Code: MIT. Figures, text and the author's own data files: CC BY 4.0. Fonts: SIL Open Font License.
