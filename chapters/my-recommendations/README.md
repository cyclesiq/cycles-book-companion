# Scripts of "My recommendations"

The chapter has one section with figures, "Three rules on one evening": the gold miners ETF (GDX) on the author's Monday Cycles TV show of 11 March 2024.

The two data files the script reads are not in this repository, so `figures.py` stops with a message until you supply them in a folder `data/` next to it. The section "Data" below says what each file holds.

| Script | What it makes | Size |
|---|---|---|
| `figures.py` | `../figures/print/fig-rec-01_gdx-spectra.png` (Figure RE1): the spectrum on two windows, side by side | 5.4 x 3.2 in |
| | `../figures/print/fig-rec-02_gdx-cycle.png` (Figure RE2): the price, the 341-day cycle below it | 5.4 x 5.0 in |

Run, once the two data files are there: `python figures.py` (tested with Python 3.13 and matplotlib 3.10). 300 dpi, the fonts at their printed sizes, color on white.

## Data

Neither file is stored here, and no script in this folder makes them. You supply both.

- `data/gdx_scan_2024-03-08.json`: the answer of the cycles API's Cycle Scanner route for GDX as of the close of 8 March 2024, on two windows: the last 850 closes (in the file under the name `w850`), and the 1,978 closes from 29 April 2016, the top of spring 2016 (under the name `his`). For each window: the number of closes (`bars`), the spectrum (`spectrum`, with the length of its first value in `cycleStart`), and for every peak (`peaks`) its length, Rank, Stability Score, Bartels score, amplitude, phase (the API's fields `cycleLength`, `dominantRank`, `stabilityScore`, `bartelsValue`, `amplitude`, `phase`) and the turns that follow from the phase, in bars counted from the last close, a past turn with a minus sign (`next_top`, `last_low`). Settings of the call: HP detrending, cycle lengths 30 to 400, resolution 1, Bartels limit 0 so that every peak is listed, the dominant peak finder and the Stability Score on, the spectrum included. The call goes to `api.cyclesiq.com/api/cycles/CycleScanner` with your own closes in the body and the key in the header `X-API-Key`, read from the environment variable `CYCLESIQ_API_KEY`; no key is in any file here.
- `data/gdx_closes_2023-10_2024-10.csv`: the daily closes of GDX as quoted, 25 September 2023 to 5 November 2024, for the price panel, with the columns `date,close`. Prices of third parties are not passed on here, so take the closes from your own data source.

## What is not here

No method of the book is implemented in this folder. The spectrum, the Rank and the cycle's length and phase are the API's answers. The wave in the second figure is a plain sine through that length and phase, drawn only as far as the cycle's next projected top.

`fonts/`: IBM Plex Sans with its license (`OFL.txt`). `theme.py`: the print colors.
