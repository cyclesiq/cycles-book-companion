# The Cycle Scanner in short: method and numbers

The companion page of the chapter "The Cycle Scanner in short". The chapter explains the four steps of a
cycle measurement and why each exists; this page holds the settings and the numbers behind the figures, and
names the published sources of the three algorithms for readers who want to go deeper. The measuring itself is
done by the Cycle Scanner of the cycles API (https://api.cyclesiq.com/apidocs), which the scripts in this folder
call; the companion carries no engine code of its own (the author's decision, 22 Oct 2026: the knowledge is
open, the way to use it is the API).

*The running example is the scan of 22 November 2022 on 1,200 closes. The numbers are from the API's answers of 19 Nov 2026. The `data/` folder is not in this repository; `scan_with_api.py` writes its files again.*

## Step 1: the window

- The scanner sees only the bars inside the window (in-sample). The book's running example: the daily closes
  of the S&P 500 from Yahoo Finance (`^GSPC`, the closes as quoted), 20 Feb 2018 to 22 Nov 2022, 1,200 bars, scanned as if today were 22 November 2022; the Dow (`^DJI`) on the same window. The closes come from Yahoo (`fetch_yahoo.py`).
- A cycle has to repeat inside the window to be measured; the basics of cycle analysis show the scanner
  finding a wave on less than two of its lengths, and recommend one to two years of daily data for a trader's
  chart. The running example scans lengths up to 400 days on 1,200 bars, so the longest length fits three times. The book's rule
  of thumb is about three repetitions of the longest cycle you want to detect reliably: for cycles up to 400
  bars, about 1,200 bars of history to start with, and more only when the spectrum shows no clear peaks, because
  the scanner averages length, phase and amplitude over the whole window. The window ends today, never after it: the walk-forward discipline is told in "Before you trust a peak"
  and lived in the Bitcoin chapter.
- In the API: the closes as a JSON array in the body (oldest first), or a stored dataset with `datasetid`,
  `from` and `to`.

## Step 2: detrending

- The scanner's default (`dtype=0`) is the Hodrick-Prescott filter (Hodrick and Prescott, 1997): the trend t
  of a series y is the smooth line that keeps `sum (y - t)^2 + lambda * sum (second differences of t)^2`
  smallest; the first term holds the line near the data, the second keeps it smooth, and lambda sets the
  balance. The cycle part is y minus t. The API's Detrend route (`POST /api/DSP/Detrend`, `dtype=0`,
  `ret=true` for the trend, `ret=false` for the cycle part, `lbda=0` for the scanner's own setting) returns
  both; figure SF1 draws them from `data/scan_gspc_2022-11-22.json`.
- **Lambda decides what counts as trend.** The business-cycle textbook values (1,600 for quarterly data,
  14,400 for monthly) are far too small for a scanner that looks for cycles up to 400 bars on daily data: with
  them the filter follows the data so closely that everything longer than a few dozen bars leaves with the
  trend, and the spectrum shows only short cycles. The scanner's own setting draws a far straighter line, and
  a standard HP filter needs a lambda in the order of a hundred million on daily data to reproduce its cycle
  part for the running example (checked on the window to 22 November 2022: with lambda 1,600 the swing's amplitude at 80 days is 3.6 index points and its tallest peaks stand at 31 and 49 days; with lambda 100 million it is 66 points at 80 days, against the scanner's 67). The rule for a reader who detrends by hand: the straighter the trend, the
  longer the cycles that survive in the cycle part; check the choice by looking for the cycles you expect.
- Other filters are settings of the same route and of the scanner (`dtype` 1 boosted HP, 2 spline,
  3 polynomial, 4 one-sided HP, 9 none). Known weakness, said in the basics already: a trend filter can
  create wave-like movement where the data has none, which is one reason Step 4 exists.

## Step 3: the spectrum with the Goertzel algorithm

- For one cycle length L (any positive number of bars), Goertzel's recurrence (Goertzel, 1958) runs once
  through the series with two memory cells and returns the amplitude and the phase of the wave of exactly that
  length (the discrete Fourier transform at that one frequency). The scanner asks at every length from the
  shortest to the longest at the chosen resolution (the book: 30 to 400 days, one day apart;
  `cycleResolution` allows 0.1) and returns the amplitude spectrum, one amplitude per length
  (`includeSpectrum=true`; the array starts at `cycleStart`, 5 days).
- **Why not the FFT.** The FFT computes the same transform, but only at the lengths its grid offers: the
  window divided by a whole number of waves. On 1,200 bars the grid near 287 days has bins at 240 and 300
  days (5 and 4 waves in the window), near 80 days at 75.0, 80.0 and 85.7 (16, 15 and 14 waves). Figure SF2 shows
  the consequence on the running example: the 287-day peak (amplitude 100.7 on the API's grid) is read at 300
  days with amplitude 93.8 on the FFT grid, 7 percent lower and 13 days off. On this window the grid happens to
  have a bin on the 80-day peak (15 waves), and the FFT reads it at its full height (66.8); a window of another
  length moves every bin (100 bars more, and the bins near that peak lie at 76.5 and 81.3 days). The 168-day
  peak is broad: the FFT's bin at 171.4 days reads 79.6 against 80.6, so it shows the shift in length and
  hardly any loss of height. The strongest cycle, 49 days (42.4), is read at 50.0 days with 33.9, 20 percent lower. Zero-padding gives the FFT
  a finer grid at the cost of computing every frequency you do not need; the Goertzel algorithm evaluates
  exactly the lengths asked for, integer or not, one pass each. The further benefit the basics name, after
  Meyers (2003): in short, noisy records the per-frequency evaluation still identifies the frequencies
  present. The FFT values in SF2 are `numpy.fft.rfft` on the API's cycle part, amplitudes `2 |X_k| / N`,
  lengths `N / k`.
- **Phase.** The scanner returns the phase at the bar after the last (`phase`, radians: -1.57 at a low, 0 on
  the rising midpoint, 1.57 at a crest) and the average phase over the window (`avgPhase`); the basics add a
  second pass on a recent subset to read the current phase. Bars to the next low:
  `((4.71 - phase) mod 6.28) / 6.28 * cycleLength`.

## Step 4: test and rank

- **Candidates.** Every local maximum of the amplitude spectrum is a candidate cycle, with its length,
  amplitude, phase and strength (amplitude divided by length, the basics' measure; the API reports strength on
  its own scale, and scales it within the list it returns: for the 80-day cycle the plain division gives 0.84, the default list (gate 49) shows 2.38, the list with `bartelsLimit=0` shows 14.93; the order of the cycles is
  the same in both. Figure SF1's table prints the default list's numbers. For the Dow on the same window the
  API's strength equals the plain division).
- **The Bartels test** per candidate (Bartels, 1935; Armstrong, 1973): cut the series into consecutive
  segments of one cycle length; fit the wave of that length in each segment and draw it as an arrow (its
  length the amplitude in that segment, its direction the phase on one clock for the whole series); compare
  the mean arrow with the mean arrow chance alone would give (the quadratic mean of the arrows divided by the
  square root of their number); the chance that chance produces a mean arrow at least this long is the raw
  test value, and the scanner reports `100 (1 - chance)` (`bartelsValue`): the higher the score, the less likely
  that chance alone made the peak. The default gate is 49 (`bartelsLimit`). Read it as a filter up front: below
  the gate a cycle is sorted out, above 70 the score is strong statistical backing, and no score says that the
  cycle was still there at the end of the data, which is the Stability Score's question.
  "Before you trust a peak" tells what the number means. Figure SF1 was drawn with `bartelsLimit=0`,
  so that the peaks below the gate appear as open dots: 20 peaks listed, 13 at or above 49 (31 to 287 days).
- **Rank.** The basics rank by strength. Today's scanner adds the Rank (`dominantPeakFinder=true`, PRO level):
  the peak finder's judgement of the shape of a peak (prominence, sharpness for its length, height) with a
  Bartels gate; the Rank chapter and its companion page describe it. The Stability Score
  (`useStability=true`) has its own chapter.

## The numbers behind the figures

S&P 500, 1,200 bars to 22 November 2022, the API's Cycle Scanner with `dtype=0`, lengths 30 to 400 days,
`bartelsLimit=0`, sorted by strength (`data/scan_gspc_2022-11-22.json`, 19 Nov 2026). Strength as the default
list shows it. All 13 listed cycles, as in Figure SF1:

| Length | Amplitude | Strength | Bartels | Stability | Rank |
|---|---|---|---|---|---|
| 49 | 42.4 | 2.47 | 91.4 | 0.53 | none |
| 80 | 66.8 | 2.38 | 91.9 | 0.79 | 1 |
| 71 | 42.6 | 1.71 | 75.4 | 0.33 | none |
| 39 | 23.3 | 1.70 | 79.4 | 0.15 | none |
| 31 | 18.5 | 1.70 | 71.0 | 0.18 | none |
| 36 | 20.8 | 1.65 | 76.1 | 0.28 | none |
| 53 | 29.1 | 1.56 | 62.3 | 0.34 | none |
| 63 | 31.3 | 1.42 | 72.4 | 0.27 | none |
| 94 | 46.3 | 1.40 | 49.4 | 0.49 | none |
| 109 | 52.7 | 1.38 | 70.9 | 0.33 | none |
| 168 | 80.6 | 1.37 | 96.6 | 0.48 | 3 |
| 34 | 14.5 | 1.21 | 63.4 | 0.03 | none |
| 287 | 100.7 | 1.00 | 74.8 | 0.66 | 2 |

The Dow, same window (`data/scan_dji_2022-11-22.json`): 18 peaks, 12 listed. Rank 1 is 49 days (Bartels 88.8,
Stability Score 0.51), which is also its strongest cycle; rank 2 is 79 days (83.2, 0.69), rank 3 is 70 days.

## In the API

- `POST /api/cycles/CycleScanner`, header `X-API-Key`, body the closes. The book's settings: `dType=0`,
  `minCycleLength=30`, `maxCycleLength=400`, `cycleResolution=1.0`, `bartelsLimit=49` (0 for the figure),
  `sortByStrength=true`, `dominantPeakFinder=true`, `useStability=true`, `includeSpectrum=true`.
- Per peak: `cycleLength`, `amplitude`, `phase`, `avgPhase`, `strength`, `bartelsValue`, `stabilityScore`,
  `dominantRank` (1, 2, 3, ... or 0 for no rank); plus the `spectrum` array. `POST /api/DSP/Detrend` for
  the trend and the cycle part. `scan_with_api.py` is a working call of both; the reference of the API in
  this repository (`api-reference/`) documents the fields.

## Sources

The published sources of the method, for readers who want to go deeper (checked 23 Oct 2026).

- Armstrong, C. E. (1973). Applying the Bartels test of significance to a time series cycle analysis.
  *Cycles*, October 1973, 231 to 235.
- Bartels, J. (1935). Random fluctuations, persistence, and quasi-persistence in geophysical and cosmical
  periodicities. *Terrestrial Magnetism and Atmospheric Electricity*, 40(1), 1 to 60.
- Goertzel, G. (1958). An algorithm for the evaluation of finite trigonometric series. *The American
  Mathematical Monthly*, 65(1), 34 to 35. https://doi.org/10.2307/2310304
- Hodrick, R. J., and Prescott, E. C. (1997). Postwar U.S. business cycles: an empirical investigation.
  *Journal of Money, Credit and Banking*, 29(1), 1 to 16. https://doi.org/10.2307/2953682
- Meyers, D. (2003). MESA vs Goertzel-DFT. Working paper, Meyers Analytics.
  https://meyersanalytics.com/publications2/MesaVsGDFT.pdf (two synthetic cycles in growing noise: where
  the noise is twice the signal, maximum entropy spectral analysis loses both cycles and the Goertzel
  algorithm still finds them).
