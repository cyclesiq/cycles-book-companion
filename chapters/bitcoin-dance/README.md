# Companion scripts for "The Bitcoin dance"

What is here

- `make_figures.py` draws the chapter figures (fig00 to fig10) into `../figures/print/` in the book's white-paper theme (`--screen` for the dark theme into `../figures/`). It takes the daily Bitcoin closes from a Cycles IQ dataset (default name `BOOK_BTC`; set `BTC_DATASET` for another name) or, with `--csv`, from `data/btc_daily.csv`. The cycle length and phase at each decision date come from the Cycles IQ Cycle Scanner on the same in-sample windows the talks used; the answers are cached in `data/cache/`. The scanner runs on that dataset in both cases, so the dataset must exist in your own account: store your daily Bitcoin closes there once under that name (the function `store` in `cyclesiq.py` does it from rows of date and close). The book's figures were drawn from a stored series of 5,665 daily bars that ends on 18 January 2026.
- `cyclesiq.py` is the small client for the Cycles IQ REST API (https://api.cyclesiq.com/apidocs). The key is read from the environment variable `CYCLESIQ_API_KEY` and sent in the header `X-API-Key`; it is never stored.
- `fetch_btc.py` writes `data/btc_daily.csv` from a public source where network allows (no price data is redistributed here).
- `theme.py` holds the print and screen palettes shared with the other chapters; `fonts/` the IBM Plex Sans files the figures use.
- `method-and-numbers.md` holds the counting rules, the measured cycle lengths, the scorecard, the dates and the public record.

Run from this folder

    export CYCLESIQ_API_KEY=...      # from the app's API page
    python make_figures.py           # from the dataset BOOK_BTC in your account
    python make_figures.py --csv     # from data/btc_daily.csv (after python fetch_btc.py)

Requirements: Python 3.10+, numpy, matplotlib (Pillow comes with it). Tested with Python 3.13.7, numpy 2.4.3, matplotlib 3.10.8 (6 Nov 2026).

Size: every figure is drawn at the size it prints, 5.4 inches wide (the text width of Part 1's page), 300 dpi, so each file is 1,620 pixels wide and goes into the book at 1:1, without scaling. The canvas is not cropped. Fonts are at their printed sizes: tick labels and notes 8 pt, axis labels 9 pt, titles 10 pt, nothing below 7.5 pt. The sizes live in `theme.py` (`WIDTH`, `H_SINGLE`, `H_PANEL`, `H_GRID`, `FS_*`). A title too long for the width breaks at the colon or comma that gives the most even two lines. The figures are in color and were checked once in grayscale: the in-sample price is dark, the out-of-sample price light, the fall after a run a lighter red than the blue run, and the runs the count called a dark green against that red.

Marks: in the snapshot figures only the next top the cycle expected after the snapshot carries a mark, an amber dot on the cycle and an amber arrow above the price; the numbered circles of the count figures are the count itself and stay. In the six-runs figure and the 2025 figure, the runs and moves the count called in advance are green and the falls it called after them red; the four runs of the 2020 study stay blue.

Figures, their height and the slides they replace

| File | Height (in) | Shows | Replaces |
|---|---|---|---|
| fig00a_cold_open.png | 5.0, price and cycle pane | the screen of 24 June 2021: counts 1 to 4 and the question mark | deck slide 23 |
| fig00_four_runs.png | 3.2, single chart | four parabolic runs to October 2020, gain and loss each | deck slides 3, 4 |
| fig00b_two_views.png | 3.2, two charts side by side | the 2021 run as seen in January and in May 2021 | new |
| fig01_spectrum_list.png | 3.2, single chart | one spectrum, two dozen peaks, full history | deck slides 42 to 45 |
| fig02a_snapshot_1.png to fig02d_snapshot_4.png | 5.0 each, price and cycle pane | one snapshot each, the dominant cycle drawn forward, a dot and an arrow at the next expected top | deck slides 9 to 16 |
| fig02_four_cuts.png | 5.8, two by two (slides and companion only, not in the book) | the four snapshots in one figure | deck slides 9 to 16 |
| fig03_count_of_five_2017.png | 5.0, price and cycle pane | five tops of the 179-day model, 2015 to 2017 | deck slide 21 |
| fig03b_count_of_five_2013.png | 5.0, price and cycle pane | five tops of the October 2013 model, 2011 to 2013 | new |
| fig04_june_2021_before_after.png | 5.0, price and cycle pane | the outcome: count 5 on the November 2021 top | deck slide 24 |
| fig05_count_of_three.png | 5.4, two by two (two charts, each with its cycle pane) | three troughs after the 2017 and 2021 tops | deck slides 19 to 22 |
| fig06a_january_2023_question.png | 5.0, price and cycle pane | the screen of January 2023: two troughs down, a question mark | new |
| fig06_january_2023.png | 5.0, price and cycle pane | the January 2023 model, three troughs, the outcome | deck slides 28, 29 |
| fig07_out_of_sample_2019_2025.png | 5.0, price and cycle pane | the June 2021 model carried to 2025, price to 14 Jan 2025 | deck slide 31, screenshot of 14 Jan 2025 |
| fig07b_january_2025_zoom.png | 5.0, price and cycle pane | the live data of 14 Jan 2025 zoomed in, counts 1 to 4 and a question mark | new |
| fig08_three_runs.png | 3.2, single chart | the three runs aligned at their lows | new |
| fig09_six_runs.png | 3.2, single chart | six runs to December 2026: the study's four in blue, the two called runs in green, their falls in red, with a label for green and red | deck slide 40 |
| fig10_2025_warnings.png | 3.2, single chart | the 2025 warning, top and fall: the run in green, the fall in red | deck slide 41 |
| fig11_road_down.png | 5.0, price and cycle pane | the road down as forecast on 27 October 2025: price dark to that day and light after, the carried model with its fifth top and three troughs | new (the show of 27 October 2025) |

No figure uses the full page (6.6 inches): each is a time line, and a taller canvas would only stretch the price, not show more.

The road down: `fig09_six_runs.png` and `fig11_road_down.png` run past the stored series, which ends on 18 January 2026. They append the later closes from `data/btc_daily.csv`, so run `python fetch_btc.py` first; without that file they stop on 18 January 2026. Every other figure stays on the stored series. The fetched file is not part of the repository.
