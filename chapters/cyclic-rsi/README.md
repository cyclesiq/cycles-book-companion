# The cyclic RSI: method, numbers and checks

The page for the chapter "When the RSI learned to keep the beat" (the cyclic RSI). The chapter takes apart the cyclic smoothed RSI (cRSI)
that the technical analysis chapter introduces, on the same simple cycle series. This page says how the chapter's figures
and counts were made and gives every number behind them.

## What is in this folder, and what is not

The cRSI is in this folder once: as the author's Pine Script for TradingView, `RSI_cyclic_smoothed_Pro.pine` (CC BY 4.0).
There is no cRSI in Python here. The engine's own code is not in this repository, and the cRSI is ready to use on the
cycles API (the `cyclic_rsi` route). The Python scripts in this folder fetch prices and call the cycles API.

**No figure of the chapter can be redrawn from this repository** (CR1 to CR7 and the former figures named below), and
the counts cannot be run again with a command from here. Their scripts compute the cRSI themselves, which is a measure of
the book itself: `crsi.py` (the cRSI in Python) and every script that uses it (`figures.py`, `figures_markets.py`,
`range_analysis.py`, `compare_rsi.py`, `market_test.py`, `divergence_clarity.py`, `chart_reader_test.py`, `refresh_test.py`,
`engine_test.py`, `check_api.py`, and the searches for the examples). This page names them only to say where a number
comes from. To draw a figure yourself, take the line and the bands from the API's `cyclic_rsi` route.

No data file is in the repository either. The fetch scripts make the price files, and the two scan scripts write their
own results into `data/`.

| File | What it does |
|---|---|
| `RSI_cyclic_smoothed_Pro.pine` | the author's Pine Script of the indicator for TradingView (Pine v6, CC BY 4.0, attribution in the header): the original of the cRSI, and the only cRSI code in this repository. Its last lines also give a score with nine codes, named in its comments |
| `series.py` | the technical analysis chapter's theoretical series, unchanged (S1 a pure 320-day cycle, S3 with a weaker 120-day cycle and noise, seed 2025) |
| `fetch_fred.py`, `market_data.py` | download and read the FRED daily closes (`data/SP500.csv`, `data/DJIA.csv`). The book uses the snapshot of 4 Oct 2026. The series belong to S&P Dow Jones Indices, so the files are not in the repository |
| `fetch_yahoo.py` | daily closes from Yahoo (yfinance) in the shape of the FRED files: the S&P 500 (`GSPC`) and the Dow (`DJI`) back to 2014, because FRED's series begin in October 2016 and the scans of 2019 and 2020 need 1,200 closes; the Russell 2000 (`RUT2000`) and the equal-weight S&P 500 ETF (`RSP`). The book uses the snapshots of 9 and 12 Nov 2026. Like the FRED files, the CSV files are not in the repository. Yahoo's and FRED's S&P 500 closes agree on all 2,514 common days to within 5.3 points |
| `scan_markets.py` | walk-forward scans through the cycles API (`POST /api/cycles/CycleScanner`, key in `X-API-Key` from the environment): for each market and each year 2019 to 2025 the last 1,200 closes up to 30 September (the book's in-sample window), settings as for every scan in the book. The cycle ranked first serves the following twelve months. Resumes; stores all peaks. Seven markets: `GSPC`, `DJI`, `NASDAQCOM`, `RUT2000`, `RSP`, and the FRED series `SP500` and `DJIA` (which have only 753 and 1,006 closes for 2019 and 2020). Writes `data/walkforward_cycles_1200.json`, the 49 scans |
| `engine_daily.py` | one call of `POST /api/CycleConsensus/calculate` per trading day (REST, key in `CYCLESIQ_API_KEY`), 1 Oct 2019 to 30 Sep 2026, both markets -> `data/engine_daily.jsonl` (compact rows, no cycle arrays; resumes) |
| `theme.py` | print and screen colours (the palette of the technical analysis and seasonality chapters), with `RED` and `GREEN` for the signal arrows (red for tops, green for bottoms, as in the technical analysis chapter's F7). Only the figure scripts use it |
| `fonts/` | IBM Plex Sans 400 and 600 (SIL Open Font License) |

## Run it

```
py -m pip install numpy yfinance
py fetch_fred.py                 # S&P 500 and Dow from FRED -> data/SP500.csv, data/DJIA.csv
py fetch_yahoo.py                # S&P 500 (GSPC), Dow (DJI), Russell 2000 (RUT2000), equal-weight S&P 500 ETF (RSP), from 2014 -> data/
py scan_markets.py SP500 DJIA RUT2000 RSP GSPC DJI   # needs CYCLESIQ_API_KEY -> data/walkforward_cycles_1200.json
py engine_daily.py --inclusive   # needs CYCLESIQ_API_KEY and network: one engine call per trading day -> data/engine_daily.jsonl
```

All paths are relative to this folder, so it runs from anywhere and from a clean copy. Run the fetch scripts first: the
other two read the closes from `data/`.

- **The key.** Both scan scripts read your key from the environment variable `CYCLESIQ_API_KEY`.
- **The Nasdaq Composite.** `py scan_markets.py` without names scans all seven markets (49 scans). For that it also needs
  `data/NASDAQCOM.csv`, which no script here downloads. It is the FRED series NASDAQCOM (since 1971; the book's file was
  fetched on 9 Nov 2026 with a plain user agent). Save it yourself in the shape of the other FRED files, from the address
  in `fetch_fred.py` with `id=NASDAQCOM`, or name the markets you have, as in the command above.
- **The datasets of `engine_daily.py`.** Each call analyses a series stored in your own account. Store the FRED closes of
  the two markets once under the names the script uses, `BOOK_SP500` and `BOOK_DJIA` (`PUT /api/datasets/{name}`, see
  `api-reference/` in this repository), or change the names in the script.
- **`--inclusive`.** Since the API release of October 2026 the `to` of this route is inclusive, so the script must pass
  the day itself. Without the flag it passes the following calendar day, which was right before that release.

The figures and the counts were made with Python 3.13.16, numpy 2.5.3, matplotlib 3.11.2 (15 Oct 2026). All five figures
of that time (CR1 to CR4 and the former CR5) were drawn at book size on 6 Nov 2026 with Python 3.13, numpy 2.4.3,
matplotlib 3.10.8. The real-market figures were made with Python 3.13, numpy 2.4.3, matplotlib 3.10.8, yfinance (12 Nov 2026).

## Figure sizes (the book canvas)

Every figure is drawn at the size it prints: **5.4 inches wide** (the text width of Part 1's page), 300 dpi, in color, with the fonts at their printed size (titles 10 pt bold, panel notes and annotations 8.5 pt, axis labels 8.5 pt, tick labels and legends 8 pt; nothing below 8 pt). No scaling at layout. Heights:

| Figure | Layout | Height |
|---|---|---|
| CR1 `crsi-f1_three-parts` (not in the printed chapter) | four panels stacked (price, RSI, smoothed, cRSI with bands) | 5.4 in |
| CR2 `crsi-f2_smoothing-without-lag` | three panels stacked | 5.4 in |
| CR3 `crsi-f3_band-window` | three panels stacked (price, two band windows) | 5.4 in |
| CR4 `crsi-f4_seven-states` | two columns (a top, a bottom) by three rows | 5.4 in |
| the former CR5 `crsi-f5_sp500-divergence` (not in the printed chapter) | three panels stacked (price, RSI(14), cRSI) | 5.4 in |

Checked in grayscale (copies made with Pillow): the ink, the blue line, the amber marks, the muted bands and the gray line differ in lightness (luminance about 29, 87, 113, 105 and 177 of 255; the amber marks and the muted dashes are close in lightness but differ in line style, solid against dashed), so every figure reads without color. Two panel notes are short to fit the width (CR1 panel 3: "beyond them 10% of the time"; CR3 middle panel: "40 bars: an eighth of this cycle").

## Which figure shows what

The figures on the simple series. The real-market figures CR5 to CR7 have a section of their own below.

| Figure file | Section of the chapter | What |
|---|---|---|
| `crsi-f1_three-parts` | not in the printed chapter | S3, the window of the technical analysis chapter's F6: the RSI(160) never reaching 70 or 30, the same line smoothed, the cRSI with its own bands |
| `crsi-f2_smoothing-without-lag` | It keeps the beat without dragging | three rows stacked: top, the pure cycle in the 15 days around one top, a plain 10-bar average turns 3 days late, the cRSI on the day, both marked and named; then the RSI(160) and the cRSI on the noisy series as two rows on the same scale, with their day-to-day shake (0.40 against 0.17) |
| `crsi-f3_band-window` | Loud and soft | the bands over a fixed 40 bars (Part 1's Range1) against two cycle lengths, with the band signals |
| `crsi-f5_sp500-divergence` | not in the printed chapter (the former CR5) | the S&P 500 tops of 28 Oct 2025 and 27 Jan 2026: a higher high in price, lower highs in RSI(14) and in the cRSI set to the 177-day cycle (measured up to 30 Sep 2025); the next 5 % ZigZag low came on 30 Mar 2026 |
| `crsi-f4_seven-states` | Hearing the phrase end | the reading at one top and one bottom of S3, with the divergence the simple rule finds |

## The cRSI in four lines

- **Input:** in the book's calculations, as in the original TradingView script, the full dominant cycle length (`cycle`), halved inside. The cycles API's `cyclic_rsi` route does the same: it takes the full length and halves it inside (`check_api.py`; checked again with one live call on 13 Nov 2026). The consensus engine reports the RSI length it uses, `crsiLength`, which is half the cycle. A tool that takes the number as entered needs half. Check what your own tool does. "The cRSI set to the 320-day cycle" runs an RSI(160) inside.
- **RSI:** Wilder's RSI over half the cycle.
- **Smoothing:** `cRSI = w x (2 x RSI - RSI 4 bars ago) + (1 - w) x cRSI yesterday`, with `w = 2 / 11` (vibration 10).
  The first term pushes forward about as much as the average holds back.
- **Bands:** over the last two cycle lengths, the lower band is the level the cRSI was below 10 % of the time, the upper
  band the level it was above 10 % of the time (searched in 100 steps between the window's low and high).

## How the numbers were made

None of these scripts is in this repository (see the top of this page). The list says what each one did.

| Script | What it did |
|---|---|
| `crsi.py` | **the cRSI itself** in Python: `rsi`, `crsi` (line, upper band, lower band), `crsi_states` (the seven states, +3 to -3), `divergences` (a simple rule for the figure). One input: the full dominant cycle. Follows the published Pine Script line by line |
| `figures.py` | draws CR1 to CR4 and the former CR5 and prints their numbers (about ten seconds) |
| `range_analysis.py` | what Part 1's Range1 (40) and Range2 (10) do against today's window of two cycle lengths and leveling of 10 %, and the cRSI against RSI(14) and an RSI at half the cycle with 70/30, for cycles from 11 to 320 bars (about twenty seconds) |
| `compare_rsi.py` | the cRSI against RSI(14), the RSI at half the cycle and the same smoothed with a plain average, on the four things that matter most: lag, sharp turns, divergences, adaptive bands |
| `market_test.py` | the same four criteria on the S&P 500 and the Dow, daily, walk-forward 1 Oct 2019 to 30 Sep 2026 (14 market-years; each year's rank-1 cycle from the yearly scans on all closes since October 2016, listed at the end of this page) |
| `divergence_clarity.py` | how clearly a divergence can be read (the cRSI makes divergences visible where RSI(14) is too wiggly): peaks crowding each ZigZag turn, the step between neighbouring peaks in day-to-day moves, and whether the reading holds over 5, 10 and 15 days; S&P 500 and Dow |
| `chart_reader_test.py` | the cRSI as a chart reader sees it: whipsaw against accuracy (signals, repeats within 10 days, false alarms, turns caught) and divergences at big moves (10 % ZigZag), S&P 500 and Dow |
| `refresh_test.py` | how often to re-measure the cycle: yearly, quarterly, monthly, on the S&P 500 and the Dow, from 168 monthly scans; book rule and rank 1 |
| `engine_test.py` | the engine's divergence flags, Exit states and ReversalConfirmed states against the 5 % ZigZag turns, next to the chapter's band breaks; and the engine's cRSI source cycle against the yearly rank-1 cycle. It reads the rows that `engine_daily.py` writes |
| `check_api.py` | compares `crsi.py` with the cycles API's answer: a synthetic 400-bar test series (40-bar and 15-bar cycles, noise) and the API's `cyclic_rsi` answer for it with length 40 (15 Oct 2026) |

The 168 monthly scans of `refresh_test.py`: one cycle scan per month end, 2019-09-30 to 2026-08-31, both markets (cycles API through the Cycles IQ connector, 16 Oct 2026). The API's `to` was exclusive at the time, so each scan was run with `to` = the first day of the next month. Since the API release of October 2026 `to` is inclusive, and a re-run must pass the month's last trading day itself to get the same 168 scans.

## The numbers behind the chapter (from `figures.py`, `range_analysis.py`, `check_api.py` and the tests above)

- S3, F6 window: RSI(160) from 39.9 to 60.8; cRSI from 40.1 to 60.2; upper band 56.5 to 57.9, lower band 41.7 to 43.9.
- Jitter (standard deviation of the daily change) on S3: RSI(160) 0.40, a plain 10-bar average 0.13, cRSI 0.17.
- Delay at the eight tops and bottoms of the pure cycle S1: RSI(160) 0 days, plain average 3 days late, cRSI 0 days.
- Band window on S3 (cycle 320): fixed 40 bars gives 11.2 band signals per cycle with bands 3 points apart;
  two cycle lengths give 2.4 per cycle with bands 14 points apart.
- Range analysis (signals per cycle, share within an eighth of a cycle of a true turn): at cycle 20 the fixed 40 bars and
  two cycles are identical (2.0, 64 %); at cycle 320 the fixed window gives 10.9 per cycle and 49 % on point, two cycles
  2.7 and 94 %. Leveling 5 % halves the signals, 20 % adds more and lowers the share on point at short cycles.
- The cRSI against a standard RSI (same synthetic series and scoring, `range_analysis.py`): at a 320-day cycle 2.6 signals
  per cycle, 94 % on point, 90 % of the turns caught, against RSI(14) 16.9, 29 % and 72 %; at 160 days 1.8 and 100 % against
  4.5 and 69 %. The RSI at half the cycle with 70/30 gives no signal at 160 and 320 days. On 11- and 20-bar cycles the RSI
  at half the cycle is better (54 % and 78 % on point against 20 % and 64 %). Synthetic series only; real markets: the
  technical analysis chapter's walk-forward test (a modest edge, within noise).
- The four criteria (`compare_rsi.py`, cycles of 160 and 320 bars): **lag**: the cRSI keeps the timing of the RSI at half
  the cycle, a plain 10-bar average loses 3 to 5 bars, RSI(14) runs a fifth of a cycle early on the 320-day cycle;
  **sharp turns**: the cRSI turns 2.0 times per cycle with a swing 61 and 96 times its jitter (half-cycle RSI 37 and 41,
  RSI(14) 22 and 14, with 7.8 and 62 turns per cycle); **divergences**: the cRSI's are all at a true turn (0.10 and 0.25 per
  cycle), RSI(14) gives 5.65 per cycle with 30 % at a turn on the 320-day cycle; **bands**: the cRSI reaches its band at 86 %
  and 89 % of the turns and is beyond a band 3 to 4 % of the time away from turns; the half-cycle RSI never reaches 70 or 30,
  RSI(14) is beyond them 53 to 83 % of that time. On 20- and 45-bar cycles all of them behave about the same.
- The four criteria on real markets (`market_test.py`, S&P 500 and Dow, 14 market-years, 101 turns of a 5 % ZigZag):
  sharp turns: the cRSI turns 19.7 times a year against 64.9 for RSI(14), swing over jitter 21 against 8; bands: reached
  near 47 % of the turns (RSI(14) 37 %, the half-cycle RSI with 70/30 11 %), days beyond a band away from turns 50 %
  (66 %); lag: none for any unsmoothed line at daily resolution (a plain average adds a day); signals 42 % near a turn
  against 38 % (chance about 27 %); divergences: the cRSI's 1.2 a year were near a turn no more often than chance
  (24 % against 24 %), RSI(14)'s 3.1 a year 40 % against 27 % (small samples, a simple rule).
- Reading divergences (`divergence_clarity.py`, 73 pairs of neighbouring ZigZag tops or bottoms, S&P 500 and Dow): the cRSI
  shows one clear peak at 50 % of the turns (RSI(14) 18 %), 1.8 competing peaks per turn (2.5), a step between neighbouring
  peaks of 6.4 day-to-day moves (2.0), readable (2 moves or more) in 81 % of the pairs (49 %). Whether the reading holds over
  5, 10 and 15 days is about equal (78 % against 75 %). A plain average on the half-cycle RSI is as clean but lags.
- The former CR5: S&P 500 peaks: price 6,891 to 6,979; RSI(14) 68.7 to 62.7; cRSI 59.5 to 57.0.
- The chart reader's view (`chart_reader_test.py`, S&P 500 and Dow, 14 market-years, 101 turns): RSI(14) 113 signals, 42 of
  them repeats within 10 days, 70 false alarms, 37 turns caught; cRSI 81 signals, 10 repeats, 47 false alarms, 36 turns caught.
  At the 22 turns of 10 % or more: a visible divergence at 7 (RSI(14)) and 5 (cRSI), a clear one (at most two competing
  peaks) at 0 and 2.
- Re-measuring the cycle more often does not help (`refresh_test.py`, S&P 500 and Dow, 2019 to 2026, 101 turns): yearly 82 signals,
  10 repeats, 38 turns caught, 41 % near a turn; quarterly 75, 13, 33, 40 %; monthly 78, 15, 36, 41 %. The stability rule (rank 1
  unless its stability is below 0.4) changed the choice in 3 of 168 months and nothing in the result. Monthly, the cycle moved in
  92 of 168 months, mostly a drift of a few days around 165 to 177; 23 jumps of more than 20 % (between the 50 to 80 day family and
  the 170 day family), clustered in late 2022 to early 2024.
- The consensus engine, one call per trading day (`engine_test.py`, 3,512 calls, 101 turns): divergence flags 128 runs, 29 % near a
  turn of the right kind (chance 26 %), 28 % of the turns flagged; cRSI Exit states 156 events, 37 % near a turn, 55 % of the turns
  caught; Exit or Fatigue with divergence (ReversalConfirmed) 31 events, 42 % near a turn, 10 % of the turns; the chapter's band
  breaks (yearly cycle) 81, 42 %, 38 %. Median timing of all four: 3 to 4 days after the turn. The engine's cRSI source cycle
  changed 429 times day to day and matched the chapter's yearly cycle on 0 to 41 % of the days of a year.
- The cycles API: identical to `crsi.py` with `length` = the full cycle (largest difference 0.0000003).

## The real-market figures CR5 to CR7

The chapter shows the standard RSI(14) head to head with the cRSI on real markets, at a top and at a bottom, and one
divergence. The searches at the end of this section found the candidates.

| Figure | File | What it shows | Size |
|---|---|---|---|
| CR5 | `crsi-f5_sp500-2020_head-to-head` | S&P 500, 16 Jan to 18 May 2020; RSI(14) left, cRSI on the 92-day cycle right; price above, indicator below; signals as arrows | 5.4 by 5.4 in |
| CR6 | `crsi-f6_russell-2023_head-to-head` | the Russell 2000 (Yahoo, `RUT2000`), 20 Sep 2023 to 26 Jan 2024; the cRSI on the 110-day cycle | 5.4 by 5.4 in |
| CR7 | `crsi-f7_nikkei-2024_divergence` | the Nikkei 225 (Yahoo `^N225`; no script in this folder downloads it) from 7 Feb to 23 Aug 2024, the highs of 22 March and 11 July; price, RSI(14), cRSI on the 145-day cycle, stacked. Chosen because the RSI(14) shows no divergence there and the cRSI a clear one | 5.4 by 5.4 in |

All three at 300 dpi, fonts at printed size (titles 10 pt, notes 8.5 pt, ticks and labels 8 pt). Checked in grayscale: the
red and the green arrows come out as similar grays, so they also differ in shape, red pointing down above the line and
green pointing up below it. The former CR5 (`crsi-f5_sp500-divergence`, October 2025 to January 2026) is not in the
printed chapter.

The numbers the text quotes (checked on 12 Nov 2026; CR6 and CR7 are of 19 Nov 2026):
- **CR5.** Cycle 92 days: rank 1 on the 1,200 closes from 23 Dec 2014 to 30 Sep 2019 (stability 0.46, Bartels 89). RSI(14): sell
  signal 24 Jan 2020; buy signals 2, 10 and 13 March (closes 3,090.2, 2,882.2 and 2,711.0; to the low another 27.6, 22.4 and 17.5 %).
  cRSI: sell signals 27 Jan and 18 Feb; below its lower band from 26 Feb; buy signals 31 March and 6 April (2,584.6 and 2,663.7).
  Top 19 Feb at 3,386.15, low 23 March at 2,237.40: minus 33.9 % in 23 trading days.
- **CR6.** The Russell 2000. Cycle 110 days: rank 1 on the 1,200 closes from 24 Dec 2018 to 29 Sep 2023 (stability 0.64, Bartels 78). Low 27 Oct 2023
  at 1,636.9, top 27 Dec at 2,066.2: plus 26.2 % in 41 trading days. cRSI: below its lower band on every day from 21 Sep to 2 Nov, buy signal
  3 Nov (1,760.7); above its upper band from 13 Dec to 3 Jan, sell signal 4 Jan 2024 (1,957.7); its lowest value on 30 Oct. RSI(14): buy signals
  25 and 27 Sep, 6 Oct (1,784.2, 1,778.9, 1,745.6; to the low another 8.3, 8.0 and 6.2 %) and 30 Oct (1,647.3); sell signals 20 and 29 Dec.
- **CR7.** The Nikkei 225. Cycle 145 days: rank 1 on the 1,200 closes from 26 Oct 2018 to 29 Sep 2023 (stability 0.47, Bartels 87). Highs 22 March 2024 at 40,888.4 and 11 July at 42,224.0 (plus 3.3 %, 76 trading days); 19 April at 37,068.4 (minus 9.3 %). RSI(14) 73.8 and 79.0. cRSI 63.8 (band 61.9) and 59.8 (band 62.1); back inside its band on 1 April. 5 August at 31,458.4: minus 25.5 % in 16 trading days.

### Figures that are not in the printed chapter

These examples were drawn and measured, and are not in the printed chapter. Their numbers are kept here.

- **A former CR6** (S&P 500, summer 2024). Cycle 79 days: rank 1 on the 1,200 closes from 24 Dec 2018 to 29 Sep 2023 (stability 0.42, Bartels 97). RSI(14): sell signals
  24 and 28 June, 11 and 17 July 2024; no buy signal (its low was 30.6 on 5 August). cRSI: sell signal 18 July; buy signals 31 July
  (5,522.3; the index lost another 6.1 % to the low) and 15 August. Top 16 July at 5,667.2, low 5 August at 5,186.33: minus 8.5 % in
  14 trading days.
- **A former CR7** (S&P 500, July 2024 to February 2025). Cycle 80 days: rank 1 on the 1,200 closes from 23 Dec 2019 to 30 Sep 2024 (stability 0.42, Bartels 95). Price 5,667.2 to
  6,144.1 (plus 8.4 %, 149 trading days). cRSI peaks 67.7 (10 July 2024) and 56.6 (19 Feb 2025); its highest swing in between 62.4
  (6 Dec 2024); its upper band on 19 Feb at 62.0. RSI(14) peaks 81.7 and 61.2. Next 5 % low 8 April 2025 at 4,982.8: minus 18.9 % in
  34 trading days.
- **A second former CR7** (the Russell 2000, November 2024; left out because the divergence shows on both lines, the RSI(14) and the cRSI). Cycle 128 days: rank 1 on the 1,200 closes from 23 Dec 2019 to 30 Sep 2024 (stability 0.60, Bartels 90). Highs 11 Nov 2024
  at 2,435.0 and 25 Nov at 2,442.0; between them 2,303.8 on 15 Nov (minus 5.4 %). cRSI peaks 59.5 (11 Nov; upper band 56.8) and 58.5 (29 Nov; upper
  band 57.5), 13 trading days apart; back inside its band on 15 Nov and on 5 Dec (2,396.2). RSI(14) peaks 75.0 (11 Nov) and 68.2 (25 Nov); its one
  fall back below 70 on 12 Nov. 19 Dec at 2,221.5: minus 9.0 % from the high of 25 Nov in 17 trading days; the 5 % low came on 10 Jan 2025 at 2,189.2.
- **Looked at and not taken (19 Nov 2026):** for CR6 the Dow from January to May 2026 (363-day cycle: one sell two days after
  the top of 10 Feb, one buy three days after the low of 27 March; but both signals hang on tenths of a point of a line that moves
  between 50 and 56). For CR7 the Russell 2000 between its tops of 9 Feb and 15 March 2021 (174-day cycle; no clearer than on the RSI(14),
  an Exit in between, a line above its band for three months) and the S&P 500 between 17 Jan and 19 Feb 2020 (92-day cycle; the RSI(14) ragged, but
  the cRSI's first bump is the end of seven weeks above its band, and it is the top of CR5 again).

### How the examples were found

The searches and the drawing compute the cRSI, so their scripts are not in this repository. What they did:

| Step | What it did |
|---|---|
| The yearly scans | `scan_markets.py` (in this folder) makes the 49 scans. From them the book takes the S&P 500 and the Dow from the Yahoo series, every year on a full 1,200 closes, with the book's rule for a low stability applied (it changes one year, the Dow of 2023: 184 days instead of 79) |
| `find_examples.py` | scores every 5 % ZigZag turn from 1 Oct 2019 to 30 Sep 2026 as a chart reader sees it: a clean cRSI band break near the turn against an RSI(14) that never reached 70 or 30 or fired three or more times too early; and every pair of neighboring tops or bottoms for a divergence that reads clearly on the cRSI. It applies the book's rule: rank 1 unless its stability is below 0.4 |
| A search for CR6 and CR7 (19 Nov 2026) | every pair of neighboring 5 % turns with exactly one cRSI sell and one cRSI buy near them, and every turn with two close bumps of the cRSI that diverge from price; five markets, 2019 to 2026. It takes about ten minutes |
| A wider search for the divergence | turns of a 3 % ZigZag, two bumps of the cRSI 8 to 30 bars apart at its band with a visible dip between them, a move of 4 % or more afterwards; the cRSI computed once per market and cycle, so it runs in about two minutes. It found the Russell 2000 of November 2024 |
| The wide search for CR7 | 44 markets from Yahoo; a screen (no divergence on the RSI(14), a clear one on the cRSI, on a grid of cycles; about fifteen minutes); then the scanner's cycle for every market-year kept, key from the environment, and the test again. CR7's Nikkei 225 and its 145-day cycle come from this search |
| `figures_markets.py` | `head_to_head` (two columns, RSI(14) and cRSI, price above and indicator below, signals as red and green arrows, the signal counts above each column, the top and the low marked and dated) and `divergence` (the former CR5's layout for any market) |

**The chapter's seven-year count on full 1,200-close scans** (S&P 500 and Dow from Yahoo; run on 12 Nov 2026 with the yearly cycles on 1,200 closes below): cRSI 78 signals, 47 false alarms, 19 repeats, **29 of 101 turns caught**; RSI(14) unchanged at 113, 70, 42 and 37. The chapter's section "Seven years of signals" quotes the count of 15 Oct 2026, whose yearly cycles come from all closes since October 2016 (81, 47, 10 and 36), and says so.

The yearly cycles (rank 1, book rule), for the record: on all closes since October 2016 the S&P 500 has
54, 168, 170, 174, 53, 174 and 177 days for 2019 to 2025 and the Dow 54, 169, 170, 49, 53, 174 and 176. On 1,200 closes
the S&P 500 has 92, 171, 167, 280, 79, 80 and 347 days and the Dow 140, 172, 168, 172, 184,
127 and 363.
