# Technical analysis with cycles: method, numbers and scripts

The page for the chapter "Better technical analysis with cycles". The book figures are built from
theoretical price series (F1 to F7) and from the S&P 500 and the Dow Jones Industrial Average (F8, F9).
Everything is Python.

## What is in this folder, and what is not

**The figures F1 to F9 cannot be redrawn from this repository.** Their scripts compute the cyclic RSI (cRSI)
in Python, which is a measure of the book itself, and the engine's own code is not here: `indicators.py` (RSI,
MACD and the cRSI) and the three scripts that use it, `figures_theory.py` (F1 to F7), `figures_markets.py`
(F8, F9) and `compare_dominant.py` (the test of four ways to choose the dominant cycle, walk-forward, 2019 to
2026). This page names them
only to say where a number comes from, and it gives every number. The cRSI itself is ready to use on the cycles
API (the `cyclic_rsi` route) and as the Pine Script in the folder of the cyclic RSI chapter.

No data file is in the repository either. `fetch_fred.py` downloads the closes, and the two scan scripts write
their own results into `data/`.

| File | What it does |
|---|---|
| `series.py` | the three theoretical series S1, S2, S3 (lengths, amplitudes, noise, seed) |
| `fetch_fred.py` | downloads the daily S&P 500 (SP500) and Dow Jones Industrial Average (DJIA) closes from FRED |
| `market_data.py` | reads those CSV files (holidays without a value are skipped) |
| `measure_cycles.py` | measures the dominant cycle of both markets with the cycles API (`api.cyclesiq.com`, your own key in `CYCLESIQ_API_KEY`) |
| `scan_two_cycles.py` | asks the cycles API which cycle it ranks first on the two-cycle series S2 (your own key) |
| `theme.py` | print and screen colours (the same palette as the seasonality chapter). Only the figure scripts use it |
| `fonts/` | IBM Plex Sans 400 and 600 (SIL Open Font License) |

## Run it

```
py -m pip install numpy
py fetch_fred.py                    # daily S&P 500 and Dow closes from FRED -> data/
py measure_cycles.py                # re-measure the dominant cycles with your own API key -> data/dominant_cycles_fresh.json
py scan_two_cycles.py               # the scanner's rank on the two-cycle series S2 (your own key) -> data/scan_two_cycles.json
```

All paths are relative to this folder, so it runs from anywhere and from a clean copy. Run `fetch_fred.py` first:
it also makes the folder `data/` that the other two write into. The two scan scripts read your key from the
environment variable `CYCLESIQ_API_KEY`.

The figures were made with Python 3.13.7, numpy 2.4.3, matplotlib 3.10.8 (4 Oct 2026; F1 to F7 drawn at book size on 6 Nov 2026).
A full run of `figures_theory.py` takes about two seconds.

## Which figure shows what

| Figure file | Series | Size (inches) | What |
|---|---|---|---|
| `ta-f1_one-cycle_rsi14` | S1 | 5.4 x 5.0 | RSI(14) on a pure 320-day cycle: it flips between overbought and oversold |
| `ta-f2_one-cycle_macd12-26` | S1 | 5.4 x 5.0 | MACD(12, 26): its turns (dots) come well before the price turns (dotted lines) |
| `ta-f3_one-cycle_rsi160` | S1 | 5.4 x 5.0 | RSI(160), half the cycle: it turns with price |
| `ta-f4_one-cycle_macd80-160` | S1 | 5.4 x 5.0 | MACD(80, 160): half the cycle, half again; it turns with price |
| `ta-f5_two-cycles_rsi14-rsi60-macd30-60` | S2 | 5.4 x 5.4 | two cycles: RSI(14) against RSI(60) and MACD(30, 60), half the dominant 120-day cycle |
| `ta-f6_noise_static-vs-cyclic-bands` | S3 | 5.4 x 5.4 | with noise: RSI(160) never reaches its static 70/30 bands; the cRSI's bands adapt to the cycle |
| `ta-f7_noise_trigger-count` | S3 | 5.4 x 5.4 | one top, three indicators two by two, the signals at the top as red arrows and counted; the fourth cell: the key |
| `ta-f8_sp500_standard-vs-tuned` | S&P 500 | 10 x 9.4, old size | 1 Oct 2025 to 30 Sep 2026: RSI(14), RSI(half the cycle), cRSI set to the cycle; not in the printed chapter |
| `ta-f9_dow_standard-vs-tuned` | Dow | 10 x 9.4, old size | the same for the Dow Jones Industrial Average; not in the printed chapter |

**Book size.** F1 to F7 are drawn at the size they print: 5.4 inches wide (the text
width of the book page), 300 dpi, in color, with the printed font sizes (panel titles 10 pt, notes and labels
8 to 8.5 pt, nothing below 8 pt), so the layout does not scale them. Heights: 5.0 inches for a price chart
with one panel below it (F1 to F4); 5.4 for a price chart with two or three panels below it (F5, F6) and for
two by two (F7). No figure has more than two panels side by side. The zones "overbought" and "oversold" are
named where the indicator line keeps clear of the label; the fast RSI(14) of F5 leaves no such spot, so that
panel goes without the names and the RSI(60) panel below it carries them. Checked once in grayscale: the
colors differ in lightness, and the red arrows read by their shape.

## The series (`series.py`)

One bar is one day. All series sit around a level of 1,000.

- **S1**, one cycle: a pure 320-day sine wave, amplitude 300. Half the cycle: 160.
- **S2**, two cycles: 360 days (amplitude 300) plus 120 days (amplitude 150). The dominant cycle is the one the
  Cycle Scanner ranks first, as on a real chart: on the last 1,200 bars, a little more than three repetitions of
  the long cycle, that is the 120-day cycle (`scan_two_cycles.py`, below). Half: 60. The *cycle strength*,
  amplitude divided by length, agrees: 300 / 360 = 0.83 and 150 / 120 = 1.25 per bar.
- **S3**, with noise: the 320-day cycle (amplitude 300), a weaker 120-day cycle (amplitude 60, strength 0.5,
  so 320 stays dominant) and white noise with a standard deviation of 10 (seed 2025). Half the cycle: 160.

The plotted windows start after at least 1,280 bars, so every indicator has settled.

## Which cycle the scanner ranks first on S2 (`scan_two_cycles.py`, 30 Oct 2026)

The chapter takes the cycle the Cycle Scanner ranks first, as a reader would on a real chart. Asked with the
settings of the market scans (below) on the last n bars of S2, through `api.cyclesiq.com` with the key in the
header `X-API-Key`, read from the environment variable `CYCLESIQ_API_KEY`:

| last n bars | ranked first | ranked second |
|---|---|---|
| 1,000 | 121 days | 361 days |
| 1,200 | **120 days** | 360 days |
| 1,500 | 359 days | 120 days |
| 2,000 | 359 days | 120 days |
| 3,000 | 360 days | 120 days |

On a window of about three repetitions of the long cycle the 120-day cycle stands out more; on longer windows the
360-day peak sharpens and takes the first rank. The 120-day cycle has the higher strength on every window. The
chapter uses the 1,200-bar scan. The script writes its answers to `data/scan_two_cycles.json`.

## The indicators (`indicators.py`, not in this repository)

- **RSI**: Wilder's RSI on the bar-to-bar change, smoothed with Wilder's moving average (as TradingView's `rma`,
  seeded with a simple average).
- **MACD**: EMA(fast) minus EMA(slow); signal line EMA(9) of the MACD line.
- **cRSI**: the cyclic smoothed RSI, ported line by line from Lars von Thienen's published Pine Script
  "Cyclic Smoothed RSI" (whentotrade, 2021). **Its input is the full dominant cycle length.** It uses half
  of it as the RSI length, smooths the RSI with a near zero-lag filter (vibration 10), and sets its upper and
  lower bands at the levels the cRSI was above or below 10 % of the time over the last two cycle lengths.
  So "cRSI set to the 320-day cycle" runs an RSI(160) inside.

## How the triggers are counted (F7)

A sell trigger is "a break below the upper line" (Part 1, chapter "Fine-tuning technical indicators"): the
indicator falls from at or above its upper band to below it. The upper band is 70 for RSI(14) and RSI(160),
and the adaptive upper band for the cRSI. Triggers are counted from 160 days before to 80 days after each
top of the noise-free series (half a cycle before, a quarter after). F7 shows the middle top of the
window (a rule fixed before the counts were seen). The counts at all four tops are not drawn; they stand in the
numbers below. The signals are drawn as red arrows on the price and on the indicator.

## Numbers printed by `figures_theory.py` (4 Oct 2026)

- S1: RSI(14) is above 70 for 49 % and below 30 for 46 % of the time. RSI(160) runs from 26.8 to 73.2 and peaks
  on the same day as price. MACD(12, 26) peaks 62 days before each price top; MACD(80, 160) 5 days after it.
- S2: RSI(14) is above 70 or below 30 for 86 % of the time; RSI(60) runs from 11.7 to 88.3.
- S3: RSI(160) runs from 39.9 to 60.8 and never reaches 70 or 30. Sell triggers at the four tops:
  RSI(14) 8, 14, 4, 6; RSI(160) 0, 0, 0, 0; cRSI 1, 1, 2, 1, all within 18 days of the top.

## The real markets (F8, F9)

These two figures are not in the printed chapter. Their method and numbers are kept here.

- **Data:** FRED series SP500 and DJIA, daily closes from 3 Oct 2016 (FRED shows about the last ten years).
  The book uses the snapshot downloaded on 4 Oct 2026 (last day 2 Oct 2026). The data belong to S&P Dow Jones
  Indices LLC, so the CSV files are not in this repository; `fetch_fred.py` downloads them.
- **No hindsight in the settings:** the dominant cycle of each market is measured once, on the data up to
  30 Sep 2025, with the cycles API (CycleScanner, HP-filter detrending as in the WhenToTrade app, cycles 30 to
  400 days, Bartels limit 49, dominant-peak finder and stability score on; the peak ranked 1 is the dominant
  cycle). The figures show the following year, 1 Oct 2025 to 30 Sep 2026, with the lengths kept fixed.
  The measured lengths are given below; `measure_cycles.py` repeats the measurement with your own key and
  writes `data/dominant_cycles_fresh.json`, with the settings and all peaks.
- **Signals:** a sell is a break below the upper line, a buy a break above the lower line (70 and 30 for the
  RSI, the adaptive bands for the cRSI). Dotted lines mark the turns of a 5 % ZigZag on the close, drawn with
  hindsight as a reference only; the script prints how many signals fall within 10 trading days of a ZigZag
  turn of the same kind.

## Numbers printed by `figures_markets.py` (4 Oct 2026)

Measured once with the Cycles IQ connector (cycle_scanner, settings as above) on 2,261 daily closes,
3 Oct 2016 to 30 Sep 2025. Dominant cycle (ranked 1 by the dominant-peak finder): **S&P 500 177 days**
(Bartels 99 %, stability 0.69), **Dow 176 days** (Bartels 99 %, stability 0.64). The strongest cycle per bar
would have been 79 days for the S&P 500 (stability 0.52) and 53 days for the Dow (stability 0.04).

1 Oct 2025 to 30 Sep 2026, signals at the bands, and how many fall within 10 trading days of a 5 % ZigZag turn:

| | S&P 500 | Dow |
|---|---|---|
| RSI(14) | 9 (2 near a turn) | 5 (3 near a turn) |
| RSI(88), static bands | 0 | 0 |
| cRSI, set to the cycle | 3 (2 near a turn) | 3 (2 near a turn) |

## Which dominant cycle? (`compare_dominant.py`, 4 Oct 2026)

A question that came up: which way of choosing the dominant cycle works best for the tuned indicators? Four rules:
**rank** (the peak ranked 1 by the dominant-peak finder), **strength** (the highest cycle strength,
Part 1's definition), **mix 0.5** and **mix 0.4** (among the ranked peaks 1 to 10 with stability of at
least 0.5 or 0.4, the highest strength; rank 1 if none qualifies).

Walk-forward: every year from 2019 to 2025 the scanner ran once on all FRED closes up to 30 September
(14 scans, S&P 500 and Dow, settings as for F8 and F9), and the cRSI set to each
rule's cycle was scored on the following 12 months. A signal is "on point" when it falls within 10
trading days of a 5 % ZigZag turn of the same kind; "chance" is what random signals with the same mix
would score; "recall" is the share of turns with a signal of their kind nearby.

| 14 market-years, +-10 days | signals | on point | chance | turns caught |
|---|---|---|---|---|
| RSI(14), standard | 113 | 37 % | 26 % | 37 % |
| cRSI, rank | **81** | **41 %** | 26 % | 36 % |
| cRSI, strength | 140 | 40 % | 26 % | **54 %** |
| cRSI, mix 0.5 | 99 | 36 % | 24 % | 39 % |
| cRSI, mix 0.4 | 105 | 33 % | 24 % | 38 % |

Robustness: without the choppy year 2021 (where a short, unstable 31-day "strongest" cycle caught many
turns) rank keeps 40 % on point and strength drops to 32 %. With a wider window (+-15 days) rank leads
(54 % against 43 % for RSI(14)); with a tighter one (+-5 days) RSI(14) leads (33 % against 28 %): the
tuned cRSI fires near the turn, not on the day. The two mixed rules did not beat rank or strength on
any measure. In 6 of the 14 scans every rule picks the same cycle.

Reading: **rank** gives the fewest signals and the best hit rate, the closest fit to "fewer signals, on
point"; **strength** catches the most turns but with more signals, and its lead comes from one year.
The sample is small (about 100 turns), so the differences in hit rate are within noise; every rule beats
chance, and so does RSI(14).

## The scanner's rank on the noisy series (12 Nov 2026)

The Cycle Scanner's answers for the noisy series S3 (a 320-day cycle, a weaker 120-day cycle, noise), asked through the cycles API on 12 Nov 2026, settings as in `measure_cycles.py`. On the last 1,200 bars it ranks a 321-day cycle first (stability 0.98) and a 122-day cycle second; on the 1,200 bars up to the end of F6's window a 315-day cycle first. The chapter's section "When the bands are wrong" says so in one sentence ("On this series the Cycle Scanner ranks the 320-day cycle first."). Also checked that day: on the clean cycle S1 the RSI(14) is above 70 from 142 days before each top to 10 days after it, the RSI(160) from 36 days before to 21 days after; on S3, in the window of F6, the cRSI goes beyond its band at all four tops and at three of the four lows.
