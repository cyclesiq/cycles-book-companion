# The Cycle Rank: method and numbers

The companion page of the chapter on the Cycle Rank. The chapter explains the idea; this page holds the
settings and the numbers for readers who want to rebuild the ranking or check the figures. Everything here
can be done with the public cycles API (https://api.cyclesiq.com/apidocs) and the open-source library
SciPy; the scanner's own code is not needed.

## What the scanner does, step by step

1. **The spectrum.** The Cycle Scanner's amplitude spectrum: one amplitude per cycle length, from the shortest
   to the longest length scanned (the book's figures: 30 to 400 trading days, resolution 1 day). The API returns
   it with `includeSpectrum=true`.
2. **Every local maximum is a peak.** For each peak three things are measured, in the sense of SciPy's
   `find_peaks`: its **height** (the amplitude at the peak); its **prominence** (walk left and right from the
   peak until the spectrum rises above the peak's height or the window ends, take the lowest point on each
   side, the higher of those two lows is the base, and the prominence is the height minus that base); its
   **width** at half the prominence, in days of cycle length. The walk is limited to a window of 150 lengths
   in all, about 75 to each side.
3. **Three looks per peak.**
   - *Its own share:* prominence divided by height, 0 to 1.
   - *Sharp for its length:* prominence divided by width, multiplied by length divided by 200. On an axis of
     cycle lengths the peaks of long cycles are naturally broader (the spectrum resolves frequencies evenly,
     and one step in frequency is a large step in length for a long cycle), so the sharpness is scaled by the
     length. A 200-day cycle gets the factor 1, a 50-day cycle 0.25, a 400-day cycle 2.
   - *Tall:* the height itself.
   Cycle strength (height divided by length, the basics' measure) is known but not part of the Rank.
4. **One judgment.** Each of the three is scaled from 0 to 1 across all peaks of this spectrum (lowest = 0,
   highest = 1), and the three are multiplied. A peak that is lowest in any one look gets 0.
5. **Where the list ends.** The ten peaks with the highest judgment are taken. Walking down the list, the
   ratio of each judgment to the one before is computed; the largest drop from the second peak onward marks
   the cut, and that peak and everything below it are removed (at least two peaks survive when there were two
   or more). The survivors are sorted by amplitude and the same cut is applied once more. What is left,
   sorted by the judgment again, carries the Rank: 1, 2, 3, ...
6. **The Bartels gate.** The application gives a Rank only to a cycle whose Bartels value is at least the
   peak-finder threshold (default 10 on the scanner's 0 to 100 scale). A ranked length whose cycle fails it
   keeps rank 0; the others keep their numbers. Rank 0 means "not ranked", also when the peak finder was not
   run (the API says so in `dominantPeakFinder` status text) or the plan has no PRO level.
7. **A count, internal.** The peak finder also returns a word for the count of ranked cycles ("high" for one
   or two, "medium" for three or four, "low" for more). No page, route or connector tool shows it; it is
   mentioned here only for completeness.

## In the API

- Route: `POST /api/cycles/CycleScanner`, body: the closes as a JSON array (oldest first), header
  `X-API-Key`. Parameters used for the book: `dtype=0`, `minCycleLength=30`, `maxCycleLength=400`,
  `bartelsLimit=49`, `sortByStrength=true`, `dominantPeakFinder=true`, `useStability=true`,
  `includeSpectrum=true`, `cycleResolution=1.0`.
- Per peak: `cycleLength`, `amplitude`, `strength`, `bartelsValue`, `stabilityScore`, `dominantRank`
  (1, 2, 3, ... or 0 for no rank). The dominant-peak finder needs the PRO level; without it every
  `dominantRank` is 0 and the license text says "skipped".
- The same call through the Cycles IQ connector: `cycle_scanner` with `dominantPeakFinder: true`,
  `useStability: true`, `includeSpectrum: true`.

## The numbers behind the figures

S&P 500, daily closes from Yahoo Finance, 20 Feb 2018 to 22 Nov 2022 (1,200 bars, "scanned as if today were
22 November 2022"), scanned on 19 Nov 2026 with the settings above (`scan_spectrum.py`; `from` and `to` are both
included since the API release of October 2026). The scanner listed 13 peaks (Bartels at least 49), from 31 to
287 days, and ranked three:

| Rank | Length | Amplitude | Strength | Bartels | Stability |
|---|---|---|---|---|---|
| 1 | 80 days | 66.8 | 2.38 | 92 % | 0.79 |
| 2 | 287 days | 100.7 (the highest) | 1.00 (the weakest of the 13) | 75 % | 0.66 |
| 3 | 168 days | 80.6 | 1.37 | 97 % | 0.48 |
| none | 49 days | 42.4 | 2.47 (the strongest) | 91 % | 0.53 |
| none | 94 days | 46.3 | 1.40 | 49 % | 0.49 |

The strongest cycle's peak is 63 percent as tall as the peak ranked first, and the cycle is 61 percent as long.
By strength the cycle ranked first is number 2 of the 13.

The Dow, same window and settings (`scan_spectrum.py DJI`, `data/spectrum_dow_2022-11-22.json`): 12 listed
peaks, eight of them ranked. Rank 1 = 49 days (amplitude 357.2, strength 7.29, the strongest, Bartels 89,
stability 0.51); rank 2 = 79 days (amplitude 507.3, strength 6.42, Bartels 83, stability 0.69); then 70, 53, 63,
174, 36 and 280 days.

Peak measures recomputed with SciPy (`scipy.signal.find_peaks`, `peak_prominences`, `peak_widths`, window
150, width at half the prominence) on the saved spectrum, as drawn in figure R3 and listed in `README.md`:

- The 80-day peak: height 66.8, prominence 62.8 (94 % of its height; low points at 55 days with 1.5 and at
  101 days with 4.0, so the water line lies at 4.0), width 7.5 days at half the prominence, 9.4 % of its length.
- The hump at 287 days: height 100.7, prominence 94.0 (93 %; low points at 212 and 351 days), width 72.9 days,
  25.4 % of its length. It stays above 60 percent of its height from 256 to 322 days. On 1,200 bars a cycle of
  about 300 days repeats four times; its neighbors on the spectrum's own grid are 240 days (five repetitions)
  and 400 days (three).
- The hump at 168 days: height 80.6, prominence 76.6 (95 %), width 43.0 days, 25.6 % of its length.
- The bump at 94 days on the flank of the 80-day peak: height 46.3, prominence 16.6 (36 %; low points at
  85 days with 29.7 and at 101 days with 4.0, so the water line lies at 29.7). Listed by the scanner (its
  Bartels value, 49.4, just passes the gate), no rank.

The author read this market live on his Monday Cycles TV show of 21 November 2022
(https://www.youtube.com/watch?v=qZZx19opbWU), on a window of about 850 to 900 bars. On his screen the sharp
peak stood at 80 days, a flat plateau at about 180 days, and the highest amplitude at 279 days.

## The evidence the chapter quotes

- Rank 1 against the strongest cycle, walk-forward 2019 to 2026 on the S&P 500 and the Dow, scored by the
  cyclic RSI set to each cycle: the page of the chapter "Better technical analysis" in this repository,
  `../technical-analysis/README.md`
  (rank 1: 81 signals, 41 % on point; the strongest: 140 signals, 40 % on point, 54 % of turns caught, its
  lead from one year; about 100 turns, differences within noise).
- Rank 1 with a Stability Score of at least 0.4 against wavelets, 211 real-market windows: the Stability
  Score chapter's page, `../stability-score/method-and-numbers.md`.
