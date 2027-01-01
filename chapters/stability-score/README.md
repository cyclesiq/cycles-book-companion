# The Stability Score: test series and scripts

Material for the chapter "The Cycle Stability Score" of *Decoding the Hidden Market Rhythm, Part 3: From Detecting Cycles to Trusting Them*, by Lars von Thienen. The test series can be rebuilt and played with, and most of the figures can be redrawn.

## What is here, and what is not

The `data/` folder is not in this repository. `make_test_series.py` creates it and builds the made-up series, and the fetch scripts fill it. So run `make_test_series.py` first.

Two figure scripts are not here, `figures_dials.py` and `figures_nov2022.py`. The first computes the points of the Stability Dial itself (the phase of every repetition), a measure of the book itself, and the second builds on it. The engine's own code is not here. So the dial figures (`fig-stab-06`, `fig-stab-07`, `fig-stab-12`) and the four figures on the running example (`fig-stab-15` to `fig-stab-18`, the chapter's Figures stab-4 to stab-7) cannot be redrawn from this repository. Their numbers are on the method page.

The method in words and every number behind the chapter's claims (scores, tests, wavelet comparison) are in [`method-and-numbers.md`](method-and-numbers.md).

## The two test series

Three pure cycles of 30, 50 and 110 bars, put together in two ways. They are the opening example of the chapter and of the talk "Stability Score: A New Case for Cycles" (Foundation for the Study of Cycles, New York, June 2025). `make_test_series.py` builds the files.

| File | What it is | Bars |
|---|---|---|
| `data/set2_three_cycles_parallel.csv` | all three cycles at the same time | 989 daily bars, 2000-01-01 to 2002-09-15 |
| `data/set3_three_cycles_in_sequence.csv` | the same three cycles one after the other | 2,969 daily bars, 2000-01-01 to 2008-02-16 |

Columns: `date`, `value`. The dates only give the bars a time axis; the series are made up.

How they are built (t counts the bars from 1):

- **In parallel:** `160 sin(2πt/30) + 200 sin(2πt/50) + 300 sin(2πt/110)`.
- **In sequence:** bars 1 to 989 `200 sin(2πt/50)`; bars 990 to 1,979 `160 sin(2πt/30)`; bars 1,980 to 2,969 `300 sin(2πt/110)`. Each segment counts its own bars from 1, so every segment starts at the zero line.

Both series give the same three peaks in a spectrum, and the Bartels test calls all three cycles significant in both. Only in the parallel series are all three still running at the end. Load them into any cycle tool and see what it tells you.

One more made-up series, for the dial figure of the phase section (2,000 daily bars from 2000-01-01):

| File | What it is |
|---|---|
| `data/flipped_cycle_110.csv` | a steady 110-bar cycle, `100 sin(2πt/110)`, whose turns flip by half a cycle over its last three repetitions (bars 1,671 to 2,000; the flip builds up over 55 bars) |

## Scripts

| Script | What it does | Needs |
|---|---|---|
| `make_test_series.py` | rebuilds all made-up series from the formulas above (including `example_price_30.csv`, the price series of the Cycle Explorer example) | Python 3, standard library only |
| `cyclesiq.py` | the small client the fetch scripts share: the route, the parameters, the key from the environment in the header `X-API-Key` | standard library only |
| `fetch_scanner_data.py` | scans both series with the Cycle Scanner API and saves, for every cycle found, its length, amplitude, strength, Bartels score and Stability Score, plus each full spectrum, in `data/scanner_scores.json`; runs the Cycle Explorer on both series for each of the three cycles and saves every bar's value, band-passed cycle and ideal cycle (with the projection) in `data/explorer_set2_<length>.csv` and `data/explorer_set3_<length>.csv`, and on the Cycle Explorer example in `data/explorer_example_30.csv` | your own API key, standard library only |
| `figures_test_series.py` | draws the test-series figures from the files in `data/` (no key needed) | numpy, matplotlib |
| `fetch_sp500.py` | downloads the S&P 500 daily closes from FRED into `data/sp500_fred.csv` (not shipped: the index data belongs to S&P Dow Jones Indices) | standard library only |
| `fetch_sp500_scanner.py` | scans the talk's S&P 500 window (1 Feb 2022 to 6 Jun 2025) and stores the cycles found with their scores (`data/sp500_scanner_scores.json`), and the Cycle Explorer's band-passed and ideal curves for the 173-, 119-, 52- and 140-day cycles (`data/sp500_explorer.csv`); no index values are stored | your own API key, standard library only |
| `fetch_sp500_followup.py` | after the talk: the Cycle Explorer's projection of the 173-day and 119-day cycles as of 6 Jun 2025, and the band-passed cycles in the data up to 2 Oct 2026 (`data/sp500_followup.csv`, `data/sp500_followup.json`); no index values are stored | your own API key, standard library only |
| `figures_sp500.py` | draws the S&P 500 figures from those files and the FRED download | numpy, matplotlib |
| `fetch_sp500_yahoo.py` | downloads the S&P 500 daily closes from Yahoo Finance (`^GSPC`, closes as quoted) into `data/sp500_yahoo.csv` (not shipped), for the book's running example, the scan of 22 November 2022 | yfinance |
| `fetch_sp500_nov2022.py` | scans the S&P 500 as if today were 22 November 2022, the book's running example, on the 1,200 closes from 20 February 2018, with the book's settings (HP filter, lengths of 30 to 400 days, the peak finder and the Stability Score on); stores every cycle found with its scores, its Rank and its two phases in `data/sp500_2022-11-22_scan.json`, and the Cycle Explorer's band-passed and ideal curves for eight cycles of the list in `data/sp500_2022-11-22_explorer.csv`; no index values are stored | your own API key, standard library only |
| `figures_nov2022.py` | not in this repository (see above). It draws the four figures on the running example: the three steps on the 80-day cycle, the closes with the 80-day cycle of the scan carried on to its next turn, four cycles with four scores, and the same four on the Stability Dial (the dial is drawn by the functions of `figures_dials.py`). `--numbers` prints the dates, percentages and dial readings the chapter quotes | numpy, matplotlib |
| `figures_dials.py` | not in this repository (see above). It draws the Stability Dial figures: Bartels' harmonic dial, one dot per repetition, turned so that the scanner's average phase of the cycle points up, the repetitions in time order | numpy, matplotlib |
| `wavelet.py` | the continuous Morlet wavelet transform (Torrence and Compo, 1998), for the comparison with the Goertzel spectrum | numpy |
| `fetch_wavelet_test.py` | builds 100 noisy test cycles from a fixed seed and stores the Cycle Scanner's reading of each (length and current phase) in `data/wavelet_test_scanner.json` | your own API key, numpy |
| `figures_wavelets.py` | draws the wavelet map of the in-sequence series, the edge test (the wavelet read from the middle of the data to the last bar, against the Cycle Scanner at the last bar) and the wavelet's two errors taken apart | numpy, matplotlib |
| `theme.py` | colors and chart style; the print version for the book, a dark screen version for slides | matplotlib |

Run them from any folder; all paths are relative to this folder. Keep this order: each script reads what the ones before it wrote. `py` is the Python launcher on Windows; elsewhere type `python`.

```
py make_test_series.py
py fetch_scanner_data.py
py figures_test_series.py
py fetch_sp500.py
py fetch_sp500_scanner.py
py fetch_sp500_followup.py
py figures_sp500.py
py fetch_sp500_yahoo.py
py fetch_sp500_nov2022.py
py fetch_wavelet_test.py
py figures_wavelets.py
```

The fetch scripts call the cycles API at `api.cyclesiq.com` through `cyclesiq.py` (documentation: https://api.cyclesiq.com/apidocs). Set your key in the environment variable `CYCLESIQ_API_KEY` first (`set CYCLESIQ_API_KEY=...` on Windows, `export` on Linux and macOS); it goes into the header `X-API-Key` and is never printed or saved. The Stability Score is open to every plan. The scan uses the app's default settings: cycles of 5 to 400 bars, HP filter detrending, no minimum Bartels score. In the stored spectrum, value number i belongs to the cycle length i + 5.

After a run the files in `data/` hold the scanner's numbers of that day, with the date written in `scanner_scores.json`. The numbers quoted in the chapter are on the method page. A later version of the scanner may give slightly different numbers.

## Figures

The figure files are not stored in the repository; the scripts draw them. Three scripts are here: `figures_test_series.py` draws `fig-stab-01`, `02`, `03` and `11`, `figures_sp500.py` draws `04`, `05` and `13`, and `figures_wavelets.py` draws `08`, `09` and `10`. The other rows are marked.

| File | Height (in) | What it shows |
|---|---|---|
| `fig-stab-01_three-cycles-one-spectrum.png` | 5.4 | both test series and their spectra: the same three peaks, whether the cycles ran one after the other or all at once |
| `fig-stab-02_bartels-vs-stability.png` | 3.2 | the verdicts: Bartels gives all three cycles a perfect score in both series; the Stability Score sees that in the in-sequence series only the 110-bar cycle is still running (the rows carry the lengths the series were built with, 30, 50 and 110 bars; the scanner finds the last one at 111) |
| `fig-stab-03_cycle-explorer-110-and-30.png` | 6.6 (full page) | (companion only, not in the book) the in-sequence series in the Cycle Explorer, for the 110-bar cycle (flat where it was absent, in step at the end) and for the 30-bar cycle (strong in the middle, gone at the end), each with its Bartels score and Stability Score; below, the last five repetitions of the 30-bar cycle enlarged: what the data holds there is a slow echo of the 110-bar cycle, out of step with the ideal 30-bar wave |
| `fig-stab-04_sp500-three-steps.png` | 5.4 | (companion only, not in the book: the window of the talk of June 2025) how the score is built, on the S&P 500's 119-day cycle: isolate the cycle, draw the ideal cycle back from today, compare; the projection is drawn to the next turn and an eighth of a cycle beyond it, never to a second turn |
| `fig-stab-15_sp500-three-steps.png` | 5.4 | (its script is not in this repository) Figure stab-4 of the chapter: how the score is built, on the 80-day cycle of the S&P 500 in the scan of 22 November 2022 (the last 600 of its 1,200 closes): isolate the cycle, draw the ideal cycle back from today, compare; the ideal cycle is carried on to its next turn and an eighth of a cycle beyond it |
| `fig-stab-16_sp500-after-the-scan.png` | 5.0 | (its script is not in this repository) Figure stab-5: the S&P 500 from February to 30 December 2022 and the 80-day cycle of the scan (Stability Score 0.79), drawn back from the scan day and carried on past its projected top of 2 December 2022 to the end of the year, 19 trading days after that top and well before the cycle's second turn; its falling halves shaded; the high close of 30 November and the low close of 28 December 2022 marked. The axis counts trading days |
| `fig-stab-17_four-cycles-four-scores.png` | 5.4 | (its script is not in this repository) Figure stab-6: four cycles of the same scan and their Stability Scores (80 days 0.79, 287 days 0.66, 71 days 0.33, 39 days 0.15). Three panels show the last 600 closes; the 287-day cycle is drawn over the whole window of 1,200 closes, because it repeats only four times in it. Every panel has its own time axis |
| `fig-stab-18_dials-timing.png` | 5.4 | (its script is not in this repository) Figure stab-7: the same four cycles on the Stability Dial, the newest twelve repetitions at most (the 287-day cycle has four) |
| `fig-stab-05_four-cycles-four-scores.png` | 5.0 | (companion only, not in the book: the window of the talk of June 2025) four cycles of the same S&P 500 window and their Stability Scores (173 days 0.70, 119 days 0.64, 52 days 0.37, 140 days 0.20); each projection ends after its next turn |
| `fig-stab-13_sp500-after-the-talk.png` | 5.0 | (companion only, not in the book) the two steady S&P 500 cycles after the talk: the top projected on 6 Jun 2025 against the top that came (119 days: 3 Jul projected, 24 Jun came; 173 days: 12 Aug, on the day) |
| `fig-stab-06_dials-timing.png` | 5.4 | (its script is not in this repository; not in the book: the window of the talk of June 2025) the four S&P 500 cycles of `fig-stab-05` on the Stability Dial: 173 days (size changes, timing holds), 119 days (steady enough), 52 days (half in step), 140 days (out of step) |
| `fig-stab-12_stability-dials-test-series.png` | 6.6 (full page) | (its script is not in this repository) the three cycles of both test series on the Stability Dial: Bartels gives all six 100; the dial shows that in parallel all three keep time, while in sequence only the 110-bar cycle does (the 30-bar dots huddle at the center, the 50-bar dots scatter); left column one after the other, right column all at the same time, the order of `fig-stab-02` |
| `fig-stab-07_dial-phase-flip.png` | 5.4 | (its script is not in this repository; not in the book) a cycle whose turns flip: Bartels still 100, Stability Score 0.00, and the current phase points away from the average phase; in the top panel the beat before the flip is carried on as a dashed line |
| `fig-stab-08_wavelet-map.png` | 3.2 | (companion only, not in the book) the wavelet map of the in-sequence test series: it shows which cycle ran when, with the edge zones where its readings are unreliable |
| `fig-stab-09_wavelet-edge.png` | 3.2 | (companion only, not in the book) how often the wavelet's timing is off, the closer it reads to the last bar, against the Cycle Scanner at the last bar (100 noisy test cycles), and one typical test cycle with both projections |
| `fig-stab-11_cycle-explorer-example.png` | 5.0 | the Cycle Explorer explained on a made-up price series with a 30-bar cycle, annotated: the isolated cycle, the ideal cycle, the projection, the length, a size difference, a timing difference and the last half cycle at the edge |
| `fig-stab-10_stacking-errors.png` | 3.2 | (companion only, not in the book) the wavelet's two errors at the edge taken apart over the next four projected turns: the phase error alone, the length error alone, both together, and the Cycle Scanner |

Every figure is drawn at the size it prints: 5.4 inches wide (the text width of the book's page), the height in the table, 300 dpi, fonts at their printed size (labels and annotations 8 to 9 pt, titles 10 pt, nothing below 7.5 pt). The print versions (white paper) go to `../figures/print/`, the screen versions to `../figures/`, a folder beside this one that the scripts create. The pictures on the method page show once they are drawn there. The font is IBM Plex Sans (see `fonts/`).

Tested with Python 3.13, numpy 2.4 and matplotlib 3.10 on Windows.

## Licence

Code under the MIT licence, the test series (made by Lars von Thienen), the figures and the text under CC BY 4.0; details at the root of the companion repository. The fonts come with their SIL Open Font License. S&P 500 data is not included; `fetch_sp500.py` downloads it from FRED and `fetch_sp500_yahoo.py` from Yahoo Finance.
