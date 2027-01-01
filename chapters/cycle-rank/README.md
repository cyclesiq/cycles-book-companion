# The Cycle Rank: the scan and the scripts around the figures

Scripts for the chapter on the Cycle Rank ("What the eye sees in a spectrum"). The chapter has four figures:
three from one Cycle Scanner answer of the cycles API (the spectrum of the S&P 500 and the ranks of its peaks),
and one from the open relief of Mount Meru and Kilimanjaro. Everything is Python.

## What is here, and what is not

The four figures (R1 to R4) cannot be redrawn from this repository. Their script, `figures.py`, measures the
prominence and the width of the peaks itself. These are the ingredients of the Rank, a measure of the book itself,
and the engine's own code is not here. The method is described in `method-and-numbers.md`, and this page keeps
the numbers the script printed.

What you can do here: download the closes, repeat the scan with your own key, download the relief, and run the
check on the land west of Mount Meru. The `data/` folder is not in this repository; the fetch scripts create it.

## Run it

```
python -m pip install numpy scipy yfinance pillow
python fetch_yahoo.py               # the daily S&P 500 and Dow closes from Yahoo Finance -> data/
python scan_spectrum.py             # repeat the scan with your own key (CYCLESIQ_API_KEY) -> data/spectrum_sp500_2022-11-22_fresh.json
python scan_spectrum.py DJI         # the Dow -> data/spectrum_dow_2022-11-22_fresh.json
python fetch_relief.py              # the reliefs -> data/relief_kilimanjaro.npz (and the two of the figure that was not chosen)
python check_west_of_meru.py        # the check for Figure R2; run fetch_relief.py first
```

All paths are relative to this folder, so it runs from anywhere and from a clean copy.

## Book size

The figures are drawn at the size they print (the book's figure rule): 5.4 inches wide, the
text width of the page, at 300 dpi, in color, with the font sizes as printed (title 10 pt, the line under it,
axis labels, ticks and annotations 8 to 9 pt, nothing below 7.5 pt); no scaling at layout. The canvas and the
sizes live in `theme.py`. R1 and R4 are single charts, 3.2 inches high (1620 x 960 pixels). R2 and R3 have two panels, one below the other,
and are 5.0 inches high (1620 x 1500 pixels). Checked in grayscale: the line, the
marked dots, the water and the prominence arrow differ in lightness.

Tested with Python 3.13.7, numpy 2.4.3, scipy 1.17.1, matplotlib 3.10.8, yfinance 1.8.0 and Pillow on Windows
(19 Nov 2026). `scan_spectrum.py` was run the same day with a key against the live API and wrote
the book's two scan files. A call that names the market by its id in your account's market data, with
`to=2022-11-22` and `maxbars=1200`, returns the same scan. The search route of the API finds the id, and market
data is a feature of its own. From the API release of October 2026 on, `from` and `to` are both included.

## Files

| File | What it does |
|---|---|
| `figures.py` | not in this repository (see above). It draws R1, R3 and R4 from the scanner's answer (it recomputes the peak measures with SciPy for the drawing) and R2 from the relief of Mount Meru and Kilimanjaro |
| `scan_spectrum.py` | runs the Cycle Scanner call through the REST API with your own key, full spectrum included, on the 1,200 closes up to the last day |
| `fetch_yahoo.py` | downloads the daily S&P 500 (`^GSPC`) and Dow Jones Industrial Average (`^DJI`) closes from Yahoo Finance |
| `fetch_fred.py` | the same two indices from FRED (about the last ten years only; kept for readers who prefer FRED for a recent scan) |
| `check_west_of_meru.py` | a check for Figure R2: how the land runs west of the picture (it needs `data/relief_kilimanjaro.npz` from `fetch_relief.py`, downloads `data/relief_west.npz` on its first run and prints how low the land falls on the way west and the highest ground there) |
| `fetch_relief.py` | downloads the relief of Mount Meru and Kilimanjaro, and around Mount Everest and K2 for the figure that was not chosen (open terrain tiles built from NASA's SRTM heights), and saves each as one grid of heights |
| `data/spectrum_sp500_2022-11-22.json` | not in this repository; `scan_spectrum.py` writes it again as `data/spectrum_sp500_2022-11-22_fresh.json`. The scanner's answer the book uses (1,200 bars, 20 Feb 2018 to 22 Nov 2022): settings, window, the 13 listed peaks with amplitude, Bartels value, strength, stability and rank, and the spectrum (one amplitude per cycle length from 5 to 400 days) |
| `data/spectrum_dow_2022-11-22.json` | not in this repository; `scan_spectrum.py DJI` writes it again. The same call for the Dow, behind the chapter's sentences on the Dow |
| `data/relief_kilimanjaro.npz` | made by `fetch_relief.py`: heights in whole meters on a grid of about 76 meters, with the longitude of each column and the latitude of each row (730 x 1,573 points, 36.52 to 37.60 degrees east, 3.42 to 2.92 degrees south; 1.36 MB) |
| `data/relief_everest.npz`, `data/relief_k2.npz` | made by `fetch_relief.py`: heights in whole meters on a grid of about 65 meters, with the longitude of each column and the latitude of each row (86.80 to 87.05 east, 27.88 to 28.08 north; 76.38 to 76.65 east, 35.78 to 35.98 north; about 0.2 MB each; for the figure that was not chosen) |
| `method-and-numbers.md` | the method behind the Rank with its settings, and the numbers behind the figures (the companion page of the chapter) |
| `theme.py` | print and screen colors (the same palette as the other chapters), the book canvas and the printed font sizes |
| `fonts/` | IBM Plex Sans 400 and 600 with its SIL Open Font License (`OFL.txt`) |

The closes are not in this folder: S&P Dow Jones Indices LLC holds the copyright, so each reader downloads
them with `fetch_yahoo.py`. The scanner's answers are the author's own measurement and hold no prices.

The relief comes from the Terrain Tiles of the Registry of Open Data on AWS
(https://registry.opendata.aws/terrain-tiles/, "terrarium" tiles at zoom 11). In these regions the tiles are built
from the heights of NASA's Shuttle Radar Topography Mission (SRTM), which are in the public domain. Please keep
this attribution with the file.

## Which figure shows what

| Figure file | Height | What |
|---|---|---|
| `cr-r1_spectrum_what-the-eye-sees` | 3.2 in | the spectrum of the S&P 500 (daily closes, 20 Feb 2018 to 22 Nov 2022), cycle lengths 30 to 400 days, with the peaks the scanner lists; three shapes marked: the sharp, separated 80-day peak, the broad hump at 287 days (the tallest peak), and the bump at 94 days on the flank of the 80-day peak |
| `cr-r2_meru-kilimanjaro_prominence` | 5.0 in | prominence on real mountains: above, the shaded relief of Mount Meru and Kilimanjaro with the three summits named; below, the outline seen from the south (for every longitude the highest point of the relief) with one arrow per summit, its prominence from the top down to its saddle: Mount Meru (3,170 m), Kibo (5,885 m, down almost to the sea) and Mawenzi (849 m) |
| `cr-r3_prominence_two-peaks` | 5.0 in | two peaks, one below the other, on the same stretch of the spectrum (30 to 140 days): above the 80-day peak, below the bump at 94 days; each with its two low points, its base line (the water line), its prominence and its width at half the prominence |
| `cr-r4_spectrum_ranks-and-cut` | 3.2 in | the same spectrum with the Rank at each ranked peak (1: 80, 2: 287, 3: 168 days), small gray dots for the listed peaks without a rank, and a label at the strongest cycle (49 days, no rank) |


**The numbers in the mountain figure.** The heights and prominences printed are the published ones: Kibo
5,895 m with a prominence of 5,885 m, Mawenzi 5,149 m with 849 m, Mount Meru 4,562 m with 3,170 m (Wikipedia,
"Mount Kilimanjaro", "Mawenzi", "Mount Meru (Tanzania)" and "List of mountain peaks by prominence", read 19 Nov
2026). For Kibo the list prints 5,885 m with the saddle at 10 m, the Kilimanjaro article's infobox 5,895 m; the
figure follows the list and says "nearly all of its height". Each saddle is the summit's height less its
prominence: 4,300 m for Mawenzi, 1,392 m for Mount Meru. The relief is only drawn, not measured for the text. As
a check, the script finds each saddle on the grid as the highest water level at which the summit is still joined
by land to Kibo: 4,298 m for Mawenzi and 1,374 m for Mount Meru. The grid's points are about 76 meters apart and
average a sharp summit down: Kibo stands at 5,883 m, Mawenzi at 5,070 m and Mount Meru at 4,528 m on it. The
arrows start at those grid heights and the labels carry the published ones.

**The edges of the mountain figure.** The picture ends about 25 kilometers west of Mount Meru, where the outline
stands at about 2,000 m, higher than Meru's saddle. The land goes on. `check_west_of_meru.py` measured it on the
open heights (19 Nov 2026): on the way west the land falls to 1,164 m at 36.01 degrees east, about 80 kilometers
west of the summit, and the highest ground on that side, out to 240 kilometers, is 3,648 m. So the saddle toward
Kibo (1,392 m) is the higher of Meru's two low points and its base. The figure says so in three labels: the saddle
is "the lowest point on the way east", west of the picture the land "falls on to about 1,160 m, below the saddle",
and Kibo has "no higher ground on either side".

**The figure that was not chosen.** A second mountain figure was drawn, Lhotse next to Mount
Everest, and K2 (published: Everest 8,849 m, Lhotse 8,516 m with a prominence of 610 m, K2 8,611 m with 4,020 m).
The book shows Mount Meru and Kilimanjaro, where every saddle lies inside the picture. `fetch_relief.py` still
downloads the relief for the other one.

**Why R3 measures the 80-day peak and the bump at 94 days.** The 80-day peak stands on its own: both of its low
points lie almost on the floor (1.5 and 4.0 against a height of 66.8), so the water hardly rises. The bump is
joined to the 80-day peak by a saddle at 29.7, so its water line lies high and only 36 percent of its height is
its own. Together the two panels show the same measure on a summit and on a point on a bigger peak's flank, as
Mount Meru and Mawenzi do in R2.

## The scan behind the figures

One Cycle Scanner call per index on 19 Nov 2026 (`scan_spectrum.py`, REST route) on the closes from Yahoo
Finance, window 20 Feb 2018 to 22 Nov 2022 (1,200 bars): HP-filter detrending (dtype 0), cycles from 30 to 400
days, Bartels limit 49, sorted by strength, dominant-peak finder and stability score on, spectrum included,
resolution 1 day.

S&P 500: 13 listed peaks, from 31 to 287 days. Ranked: 80 days (rank 1, stability 0.79, Bartels 92),
287 days (rank 2, the highest amplitude), 168 days (rank 3). The strongest cycle per bar, 49 days, carries no
rank. Dow: 12 listed peaks, eight of them ranked: 49 days (rank 1, also the strongest), 79 days (rank 2), then
70, 53, 63, 174, 36 and 280 days.

Peak measures recomputed with SciPy on the saved spectrum (window of 150 lengths for the prominence
walk, width at half the prominence), for the drawing of R3 and the companion page:

| Length | Height | Prominence | Share of height | Width at half prominence | Low points (left, right) |
|---|---|---|---|---|---|
| 80 days | 66.8 | 62.8 | 94 % | 7.5 days (9.4 % of the length) | 55 and 101 days |
| 287 days | 100.7 | 94.0 | 93 % | 72.9 days (25.4 %) | 212 and 351 days |
| 168 days | 80.6 | 76.6 | 95 % | 43.0 days (25.6 %) | 101 and 208 days |
| 49 days (the strongest, no rank) | 42.4 | 38.6 | 91 % | 2.3 days (4.7 %) | 32 and 55 days |
| 94 days (the bump on the flank) | 46.3 | 16.6 | 36 % | 7.3 days (7.7 %) | 85 and 101 days |
| 109 days | 52.7 | 20.0 | 38 % | 7.8 days (7.1 %) | 101 and 136 days |

The measures are taken on the scan's own range, 30 to 400 days (the API also returns the spectrum from 5 days on; the figures do not use that part). These measures illustrate the method; the ranks themselves are the API's.

## License

Code: MIT. Figures, text and the author's own data files: CC BY 4.0. Fonts: SIL Open Font License.
