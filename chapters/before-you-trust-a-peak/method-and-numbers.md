# "Before you trust a peak": the method and the numbers

The companion page of the chapter. The chapter tells the why; this page holds the how and every number behind the text and the figures. The numbers were computed with the chapter's own test script, which follows the steps below. That script and the scripts that draw the figures are not in this repository, because they compute a measure of the book itself. Where this page says "this script", it means that test script.

## The test, step by step

1. **Take the trend out.** Log closes minus a centred moving average of twice the cycle length (an odd window; the series is reflected at both ends so that the average runs to the last bar). The residual is the market's movement around its trend, in log units, shown as percent in the figures. Armstrong (1973) notes that deviations from a moving average or trend may be used with safety: whatever serial correlation they add appears on both sides of the ratio.
2. **Cut into pieces.** Pieces of exactly one cycle length (the integer part), the last piece ending on the last bar of the window. A remainder is dropped at the start, so the newest bars always count. (The Cycle Scanner's routine may cut from the first bar instead. For a test of "is it real over the history" the choice makes little difference.)
3. **One arrow per piece.** In every piece, fit one sine wave of the cycle length by its two harmonic coefficients, A = (2/L) Σ y cos(ωt) and B = (2/L) Σ y sin(ωt), with ω = 2π/L and t counted from the start of the piece. The fitted wave is amp · cos(ωt − φ) with amp = sqrt(A² + B²) and φ = atan2(B, A). The crest falls φ/(2π) of a piece after its start. The arrow has length amp and direction φ. Because every piece uses the same clock, a steady cycle gives arrows pointing the same way.
4. **The walk.** The arrows placed head to tail; the distance from the start to the end point is |Σ amp·e^(iφ)|. The average arrow (Bartels' average vector, the mass centre of the dots on the dial) is that sum divided by the number of pieces n.
5. **The reach of chance.** Random arrows of those sizes carry the walk about sqrt(Σ amp²) from the start (Bartels 1935, section 19: the expectancy of the sum of n random vectors; for the average vector, divide by n). This is Armstrong's "quadratic mean of the individual amplitudes divided by sqrt(n)", written for the sum instead of the average.
6. **The ratio and the chance.** k = distance / reach. The chance that random timing produces a walk at least this long is exp(−k²) (Armstrong 1973; Bartels 1935, his W(κ)). For orientation: odds of 1 in 100 are k = sqrt(ln 100) = 2.146, and the textbook's 1 in 20 is k = 1.731. The book sets neither as a bar (see the next section).

## The odds and the score on the screen, and why there is no bar

**How the book reads the score.** The Bartels score is a filter up front. A cycle with a score below about 50 is filtered out; that is the Cycle Scanner's own default gate (`bartelsLimit`, 49), so the cycles in a scan's list have already been through it. Above 70 a cycle has strong statistical backing. No score says that a cycle can be trusted, because the test cannot tell whether the cycle was still there at the end of the data; that is the Stability Score's question.

**The rule of thumb in the text: "Roughly, the score is 100 minus the chance in percent."** The engine computes the same probability as this script, exp(−k²). How it turns the probability into the score from 0 to 100 is not confirmed, so the rule rests on the pairs of this page and the text says "roughly" and "a few points":

| Cycle | This script's chance | 100 minus the chance in percent | The scanner's Bartels value |
|---|---|---|---|
| S&P 500, 80 days | 1 in 9 | 88.9 | 91.9 |
| S&P 500, 168 days | 1 in 45 | 97.8 | 96.6 |
| S&P 500, 49 days | 1 in 34 | 97.0 | 91.4 |
| S&P 500, 287 days | 1 in 3 (four pieces) | 62.5 | 74.8 |
| S&P 500, 100 and 200 days | 85 and 88 in 100 | 15 and 12 | not listed (below the gate of 49) |
| Nvidia, 80 days (the scanner: 81 days) | 1 in 149 | 99.3 | 95.9 |

The differences come from the scanner's own detrending (the Hodrick-Prescott filter where this script uses a centred moving average), its own cut of the pieces and, for Nvidia, the length it reads (81 days where the test is sharpest at 80). The chapter prints the scanner's 91.9 as 92 and its 95.9 for Nvidia as 96. For the cycle of the chapter the two numbers lie three points apart, for Nvidia three and a half; at 49 days and at 287 days (only four pieces) they lie six and twelve points apart, which is why the chapter calls the rule rough. (Two more scans of the same market give further pairs. The scan of 30 April 2024 on 2,261 closes: 1 in 273 against 97.9 at 174 days, 1 in 6 against 83.5 at 128 days, 1 in 55 against 99.0 at 80 days. The scan of 30 September 2025: 1 in 167 against 99.2 at 177 days, 1 in 14 against 91.6 at 126 days, 1 in 22 against 98.5 at 79 days.)

**Where the numbers of the screen lie on the walk and on the dial**, by the same rule of thumb:

| | Chance of an accident | k (distance over the reach of chance) |
|---|---|---|
| a score of 50, the filter line | 50 in 100 | 0.83 |
| the reach of chance, the dotted ring of every figure | 37 in 100 (a score of about 63) | 1.00 |
| a score of 70 | 30 in 100 | 1.10 |
| a score of 90 | 10 in 100 | 1.52 |
| a score of 99 | 1 in 100 | 2.15 |

So the filter line and the 70 both lie within a hair of the reach of chance, the one a little inside it and the other a little outside. That is why the figures keep one ring, the reach of chance (Bartels' expectancy), and draw neither a ring at 50 nor one at 70: three rings between k 0.83 and k 1.10 would print as one. The chapter's text ties the filter line to the ring in words ("Its walk ended about where chance alone would have left it").

**Why the odds are no proof.** The formula assumes that the pieces are independent of each other. The repetitions of a market cycle are not: one leans on the next, and what the detrending leaves in the residual leans too. A simulation for the book ran the test on random markets without any cycle: where the formula promises a false alarm in 5 of 100 runs (odds of 1 in 20) it raised one in about 11 of 100, and where it promises 1 of 100 it raised one in about 3 of 100. That is what the chapter means by "the odds flatter every cycle a little". Those numbers are the simulation's. (They are one of the two reasons why a high score is no proof. The other is that the test weighs every piece the same and so cannot see the end of the data.)

## The numbers behind the chapter (S&P 500, 1,200 closes from 20 February 2018 to 22 November 2022)

The running example of the book (the book's rule: a cycle shown as an example must show in price along its phases). Close on the scan day: 4,003.58.

| Length | Pieces | k | Chance of an accident | Scanner's Bartels value | Scanner's rank |
|---|---|---|---|---|---|
| 80 days | 15 | 1.48 | 1 in 9 | 91.9 | 1 |
| 287 days | 4 | 0.99 | 1 in 3 | 74.8 | 2 |
| 168 days | 7 | 1.95 | 1 in 45 | 96.6 | 3 |
| 49 days | 24 | 1.88 | 1 in 34 | 91.4 | none (the strongest cycle of the list) |
| 100 days | 12 | 0.41 | 85 in 100 | not listed | none |
| 150 days | 8 | 0.95 | 1 in 2 | not listed | none |
| 200 days | 6 | 0.36 | 88 in 100 | not listed | none |

The scanner's values are from the scan of 22 November 2022 through the cycles API (Bartels limit 49, lengths 30 to 400, the peak finder and the Stability Score on; 20 peaks, 13 listed from 31 to 287 days). A reader gets the same scan with the 1,200 closes sent in the body, or with the market named by its id in the account's market data (`to=2022-11-22`, `maxbars=1200`; the search route of the API finds the id, and market data is a feature of its own). The test run over every length from 30 to 400 days shows the test's best value near 80 days at 78 and 79 days (k 1.60, 1 in 13); at 76 days the chance is already 32 in 100 and at 83 days 53 in 100, so the test is sharp in length, and the scanner reads the peak at 80. The lowest chance of the whole scan lies at 168 to 169 days (1 in 45 to 1 in 47, seven pieces).

The fifteen arrows of the 80-day cycle (amplitude in percent, crest in days after the start of the piece, oldest first): 1.85 at day 4, 2.67 at 59, 4.46 at 15, 1.81 at 45, 2.14 at 27, 4.75 at 62, 14.47 at 12, 1.58 at 54, 1.75 at 70, 1.35 at 7, 0.72 at 70, 2.82 at 69, 3.37 at 7, 3.94 at 7, 5.63 at 10. Their average arrow: 1.83 percent, crest at day 6 of a piece. The reach of chance for the average arrow: 1.24 percent; k = 1.48.

What the walk of figure T2 shows, in numbers (the position after each step, in units of the reach of chance): after six steps the walk stands 0.10 from its start; the seventh step alone (16 January to 11 May 2020, the crash of the spring of 2020 and the recovery, 14.47 percent) carries it to 0.76; after eleven steps it stands at 0.77; the last four steps (18 August 2021 to 22 November 2022) carry it to 1.48. Seven of the fifteen crests fall in the first twenty days of a piece (pieces 1, 3, 7, 10, 13, 14 and 15). The last three pieces, the ones of figure T1: 10 December 2021 to 5 April 2022, 6 April to 1 August 2022, 2 August to 22 November 2022, with crests on days 7, 7 and 10 (21 December 2021, 18 April and 16 August 2022).

In figure T3 a piece whose swing is more than one and a half times the second biggest of its dial is drawn as a hollow dot on the rim, with its size beside it, so that the other dots keep their room: piece 7 of the 80-day cycle (14 percent) and piece 6 of the 100-day cycle (9 percent, 14 February to 8 July 2020). Both are the spring of 2020. In figure T2 the two S&P 500 walks are drawn at a closer view (the panel spans 2.4 times the reach of chance to each side, the made-up walk's panel 4.0).

Armstrong's worked example in the chapter has twelve pieces, k 2.27 and odds of 1 in 185 as he prints them (the exact ratio 2.2725 gives 1 in 175; the 185 is his arithmetic of 1944). The chapter's cycle has fifteen pieces, k 1.48 and 1 in 9, and the chapter says plainly that it did not get as far.

The made-up cycle of figure T2: a wave of amplitude 1 and length 80 under white noise with standard deviation 1.2 (seed 7), fifteen pieces; k = 3.72.

## The Nvidia example (figure T4)

The book's rule for the projection, as the chapter states it: the length from the long window, the phase and size from the last three or four repetitions only. Nvidia (NVDA, the US listing), the last 1,200 daily closes to 3 December 2024 (28 February 2020 to 3 December 2024), from the data route of the cycles API (`fetch_nvda.py`; the snapshot of 5 November 2026, adjusted for the stock splits). The window follows the book's in-sample rule: three repetitions of the longest cycle the scan looks for, 400 days (the rule is stated in the chapter "My recommendations"). The Bartels test over every length from 30 to 240 days (a length needs five full pieces in the window) finds its smallest chance at 80 days: 15 pieces, k 2.24, chance 0.0067 (about 1 in 149). The projection is the 80-day wave with the phase and size of the average of the last three arrows (11.1 percent), carried forward from the scan bar: low 20 Dec 2024, high 21 Feb 2025, low 21 Apr 2025, high 17 Jun 2025. The turns the market made after the scan (swings of at least 10 percent between closes, the book's one threshold; to 31 Oct 2025): high 4 Dec 2024 at 145.08, low 18 Dec at 128.87, high 6 Jan 2025 at 149.38 (the highest close to that date), low 14 Jan at 131.72, high 23 Jan at 147.17, low 3 Feb at 116.62, high 20 Feb at 140.06, low 10 Mar at 106.94, high 14 Mar at 121.64, low 4 Apr at 94.29, high 9 Apr at 114.30, low 21 Apr at 96.89; after that no swing of 10 percent to 31 Oct 2025 (the stock rose to 207.02 on 29 Oct 2025, a high only confirmed by the decline of December 2025). At a threshold of 12 percent the three small turns of 4 Dec, 14 Jan and 23 Jan drop out and nothing else changes: the three nearest turns are the same at both thresholds. The figure marks, for each of the first three projected turns, the actual turn of the same kind nearest to it: 18 Dec 2024 (two trading days from the projected low), 20 Feb 2025 (one day from the projected high) and 21 Apr 2025 (the projected low's own date). The fourth projected turn, the high of 17 Jun 2025, has no high within an eighth of the length (the nearest, 9 Apr, is 47 trading days off). The figure stops the projection at the third turn and shows the market to June 2025, as the book's rule has it (a static cycle is not plotted that far into the future); the fourth turn is recorded on this page only. The two details of the text in numbers: the February high is the lower of two tops (6 Jan 149.38, 20 Feb 140.06, with the DeepSeek day between them: 118.38 on 27 Jan from 142.57 on 24 Jan, minus 17.0 percent), and the April low is the second of two (94.29 on 4 Apr after the tariff announcement of 2 Apr: 110.39 on 2 Apr, 101.78 on 3 Apr, minus 14.6 percent in two days; 114.30 on 9 Apr, plus 18.7 percent on the day of the pause; 96.89 on 21 Apr). From 21 Apr to 29 Oct 2025 the stock rose from 96.89 to 207.02 with no pullback of 12 percent between closes. The projection keeps the length of the long window (80 days) and takes only the phase and the size from the last three pieces. A check of 12 Nov 2026: fitted freely on the last three repetitions alone, the length comes out at about 85 days (83 to 86 fit equally well), on the last four at about 94 days (78 when the trend is taken out at that length); with 85 days the three projected dates would have been 3 Jan, 7 Mar and 8 May 2025, that is 6, 5 and 13 trading days from the market's turns. Three or four repetitions do not pin a length; the long window does. Its x axis counts trading days, with dates as tick labels: the wave is a function of the bar, and on a calendar axis every weekend and holiday would bend it.

The window does not make the cycle. The test's best length is 80 days (79 in two cases) in every window from 800 to 1,360 closes and at 2,000; what moves with the window is the piece count and with it the chance: 1 in 168 at 800 closes (10 pieces), 1 in 192 at 880, 1 in 101 at 960, 1 in 88 at 1,000 (12 pieces), 1 in 76 at 1,040, 1 in 124 at 1,120, 1 in 149 at 1,200, 1 in 207 at 1,280, 1 in 141 at 1,360, 1 in 116 at 2,000 (25 pieces). Between 1,440 and 1,600 closes the best length moves to 94 or 95 days and the 80-day chance rises to 1 in 15 to 1 in 34; from 2,000 it is back at 80. The projection from the last three arrows is the same to the day in every window, because the last three pieces are the same bars whatever the window's length. (At 2,000 closes: 25 pieces, k 2.18, 1 in 116.)

The Cycle Scanner of the cycles API, run on the same 1,200 closes (lengths 30 to 400, Bartels limit 49, dominant-peak finder and stability on), ranks an 81-day cycle first: Bartels value 95.9, stability 0.75; its rank 3 is a 50-day cycle (0.52, 83.6), rank 4 a 93-day cycle (0.54, 72.8). On 1,000 closes it is the same picture (81 days, rank 1, stability 0.75, Bartels 94.6), and on 2,000 closes the scanner reads the peak at 80.0 (rank 1, stability 0.74, Bartels 94.1, with a 320-day cycle at rank 2). The scanner's value and this script's chance are not the same number (different detrending and segmentation), and the scanner reads the peak at 81 where the test is sharpest at 80; the chapter quotes the script's odds and names the scanner's rank. At 81 days the projection from the last three arrows would be 24 Dec, 25 Feb and 24 Apr (four, three and three trading days from the actual turns). The scan three weeks later, of 24 Dec 2024 on 2,000 closes, finds the same cycle (rank 1, stability 0.74, Bartels 99) and projects a high for 24 Feb 2025 (actual 20 Feb), a low for 22 Apr (actual 21 Apr) and a high for 18 Jun (no turn). For your own markets, the scanner route of the API gives the Bartels value, the rank and the stability of every cycle in one call; the reference of the API in this repository (`api-reference/`) has the fields.

The example was found by a search over 15 markets and about 950 scan dates on windows of 2,000 closes (5 November 2026). The search itself is not part of this repository.

The zigzag line of figure T4 joins four closes: the highest close within a quarter of a cycle of the cycle's last crest in sample (the crest of the drawn wave falls on 24 October 2024, the close is 148.82 dollars on 7 November 2024), then the three turns after the scan (128.87 on 18 December 2024, 140.06 on 20 February 2025, 96.89 on 21 April 2025). The chapter does not quote the hit rates of the book's tests (35 percent against 21 percent by chance); they belong to the tests of the chapter "The Cycle Stability Score" and are on that chapter's page.

## The calendar dials (figures T5 and T6)

The yearly arrows come from the book's seasonality analysis (FRED data). The numbers the chapter's text rests on, with the rule of thumb for the score:

| Dial | Years | k | Chance of an accident | As a score, roughly | Crest |
|---|---|---|---|---|---|
| Gasoline (GASREGW) | 34 | 4.16 | under 0.001 in 100 | 100 | July |
| WTI crude (DCOILWTICO) | 39 | 1.97 | 2 in 100 | 98 | July |
| Natural gas (DHHNGSP) | 21 | 0.91 | 44 in 100 | 56 | November |
| Nasdaq (NASDAQCOM), all years | 54 | 1.18 | 25 in 100 | 75 | May |
| Nasdaq, 1972 to 1989 | 18 | 1.54 | 9 in 100 | 91 | May |
| Nasdaq, 1990 to 2008 | 19 | 0.94 | 41 in 100 | 59 | March |
| Nasdaq, 2009 to 2025 | 17 | 0.49 | 78 in 100 | 22 | September |

Read with the filter: gasoline is pinned; crude carries the summer far more loosely; natural gas lies just above the line of 50 and far from 70, the seasonal the test does not back; the Nasdaq over all 54 years lies above 70 although almost nothing of its yearly wave is left since 2009, which is the chapter's example of what a score over the whole record cannot tell.

## Sources

- Armstrong, Charles E. (1973): "Testing Cycles for Statistical Significance", Cycles, October 1973, pp. 231 to 235 (reprint of FSC Publication No. 12, 1944).
- Bartels, Julius (1935): "Random fluctuations, persistence, and quasi-persistence in geophysical and cosmical periodicities", Terrestrial Magnetism and Atmospheric Electricity 40(1), pp. 1 to 60; sections 6, 7, 19, 20, 28, 29, 33, 34 and 36.
