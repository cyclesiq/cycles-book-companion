# The Stability Score: the method and the numbers

Companion notes to the chapter "The Cycle Stability Score" of *Decoding the Hidden Market Rhythm, Part 3: From Detecting Cycles to Trusting Them*, by Lars von Thienen. The chapter tells the story and keeps the numbers out of the text; here is everything behind its claims: the test series, the scores, the method in words, the Stability Dial and the tests. The scripts in this folder rebuild the data and most of the figures; `README.md` says which. The pictures on this page are not stored in the repository. The scripts draw them into `../figures/print/`, and then they show here.

## The test series

Two series of daily bars from 1 January 2000, built from three pure cycles. All at the same time: 160 sin(2πt/30) + 200 sin(2πt/50) + 300 sin(2πt/110), 989 bars. One after the other: the 50-bar cycle (amplitude 200) for bars 1 to 989, the 30-bar cycle (160) for bars 990 to 1,979 and the 110-bar cycle (300) for bars 1,980 to 2,969, each segment counted from its own start. One more made-up series for the dial of the phase section: a 110-bar cycle whose turns flip by half a cycle over its last three repetitions. `make_test_series.py` builds the series into `data/`.

## The scores

All scores come from the Cycle Scanner, scanned on 4 October 2026 with the app's default settings (cycles of 5 to 400 bars, Hodrick-Prescott detrending, no minimum Bartels score). A later version of the scanner may give slightly different numbers. The Bartels score is shown as the Cycle Scanner gives it, a percentage from 0 to 100 where high means real. Bartels himself, and Armstrong after him, reported the chance that the agreement between the pieces is an accident, a number between 1 and 0 where small means real (Armstrong's example: 1 in 185). On the stage in New York, with the version of June 2025, the in-sequence series scored 0.22, 0.18 and 0.69, the parallel series 0.82, 0.81 and 0.95, and the four S&P 500 cycles 0.71, 0.64, 0.43 and 0.17.

| Series | Cycle | Bartels | Stability Score |
|---|---|---|---|
| One after the other | 30 bars | 100.00 | 0.00 |
| | 50 bars | 100.00 | 0.13 |
| | 111 bars | 99.97 | 0.98 |
| All at the same time | 30 bars | 100.00 | 0.83 |
| | 50 bars | 99.99 | 0.81 |
| | 111 bars | 99.96 | 0.95 |
| S&P 500, 1 Feb 2022 to 6 Jun 2025 (840 days) | 173 days | 75.83 | 0.70 |
| | 119 days | 90.16 | 0.64 |
| | 52 days | 84.68 | 0.37 |
| | 140 days | 23.89 | 0.20 |
| | 41 days | 88.86 | 0.17 |

## The Stability Score in words

Step 1 isolates the cycle with Millard's cycle highlighter: a centered moving average of half the cycle length minus one of the full cycle length, with the data extended at both ends so that the filter reaches the last bar. The order matters for the picture: the average over the full length takes the cycle out and keeps the trend, the average over half the length keeps both, so the half minus the full leaves the cycle the right way up. Taken the other way round, the same wave comes out mirrored, its tops shown as lows; the turns come at the same time. Step 2 draws a sine wave with the scanner's length and average phase from the last bar back over the series. Step 3 measures how closely the isolated cycle follows the ideal wave, window by window from the last bar back over the last several repetitions, the newest window counting most. The result runs from 0 to 1.

## The three steps on the test series

The chapter shows the three steps on the S&P 500. Here they are on the test series where the cycles run one after the other, the opening example of the chapter.

![The test series after the three steps](../figures/print/fig-stab-03_cycle-explorer-110-and-30.png)
*The test series where the cycles run one after the other, after the three steps. Top: the series. Second: the 110-bar cycle as the data holds it (blue), against its ideal cycle, drawn back from today and projected (amber). Third: the same for the 30-bar cycle. Bottom: the box at the end of the third panel enlarged, the last five repetitions of the 30-bar cycle and the projection. Scores from the Cycle Scanner. This figure is not in the book.*

Here is its 110-bar cycle, in the second panel. The dashed line is the ideal cycle, drawn back over the whole history. The blue line is what the data really holds at that length. For years, it shows only small swings of the other cycles, or nothing at all. The 110-bar cycle simply was not there. Then, in the last third, the two lines lock together, and the newest windows, which count most, give the score of 0.98.

Now the same view for the 30-bar cycle, the one that ran in the middle third. There, the blue line swings hard. In the first third, the blue line swings too: that is the 50-bar cycle, coming through the filter at its own length. Millard's filter is wide, and 50 bars is close enough to 30. But those swings never keep step with the ideal 30-bar wave: they can lower the score, they cannot fake it. At the right edge, though, the picture is hard to read at this scale. So the bottom panel enlarges the last five repetitions, the newest stretch, which counts most for the Stability Score. Now it is plain to see. The 30-bar cycle is gone. What the data holds at 30 bars is a slow echo of the 110-bar cycle: one wide swing, where the ideal wave makes five. The two lines no longer move together, and the score is 0.00. It is the same story the dial told, now as the number that the scanner computes for every cycle in the spectrum.

## The Stability Dial

It builds on Bartels' harmonic dial (Bartels, 1935): the series is cut into pieces of one cycle length, and in each piece one sine wave of that length is fitted. Its direction gives the timing of that repetition, its length the size. The Stability Dial uses the isolated cycle from the Cycle Explorer, turns the dial so that the scanner's average phase points up, and shows the repetitions in time order, the newest dark. The distance from the center is relative: for the test series, against the cycle at its strongest over the whole history; in the other dials, against the largest dot shown.

## The tests behind the timing lesson

In October 2026, I tested the score against versions that measure length, phase and amplitude separately, by one question: does a higher score today go with a better projection of the next turns? On 3,000 simulated cycles that wobble in known ways, and on 4,047 cases from three markets (NASDAQ Composite, WTI crude oil and Henry Hub natural gas, daily, data from FRED), the plain timing score predicted the next turns best. Every version that also measured size did worse.

## The scanner check

The same three markets, 211 scans of 2,000 bars each, 5,760 cycles, with the scanner's own scores. A hit means the next projected turn arrived within an eighth of a cycle of the real turn. A random phase hits about 22% of the time. Cycles that passed Bartels (49 or more) but failed the Stability Score (below 0.4) hit about 24% of the time, no better than chance. Cycles that passed both hit about 28% of the time, a quarter more often than chance. The Stability Score sorted the cycles by their next hits clearly better than the Bartels score, which on its own showed no value for timing. A second run with the one-sided Hodrick-Prescott filter gave the same picture.

## Wavelets against the Goertzel spectrum

A continuous Morlet wavelet transform (Torrence and Compo, 1998) does show when each cycle of the in-sequence test series was active. At the right edge of the chart, where a projection starts, it is weaker. On 100 noisy test cycles (lengths of 40 to 150 bars, with a trend and noise, 1,500 bars each, built from a fixed seed), the wavelet's timing was off by more than an eighth of a cycle in about 19% of the cases when read in the middle of the data, 26% one cycle before the end, 40% half a cycle before the end and 62% at the last bar. Its length was about 3% off in the middle and about 13% at the last bar (medians). The Cycle Scanner, read at the last bar, missed the length by about 0.5% and the timing by more than an eighth of a cycle in 14% of the cases. On the three real markets, cycles that a wavelet found active at the last bar hit their next turn about as often as the scanner's cycles with a Stability Score of 0.4 or more (about 28% against a chance of about 22%): a wavelet only reports cycles that are still running, the same question the Stability Score answers.

## The two errors taken apart

![The wavelet's two errors at the edge, taken apart](../figures/print/fig-stab-10_stacking-errors.png)

*Projected turns off by more than an eighth of a cycle, for the next four turns after the last bar: the wavelet's phase error alone, its length error alone, both together as the wavelet projects, and the Cycle Scanner (100 noisy test cycles). This figure is not in the book.*

The phase error alone moves every projected turn by the same amount: a flat line. The length error alone starts small and grows with every turn. Together they stack. In the middle of the data the same wavelet reads length and timing well; it is the edge.

On the same 100 test cycles, projected from the last bar over the next four turns: with the wavelet's phase but the true length, 62% of the turns were off by more than an eighth of a cycle, at every turn; with the true phase but the wavelet's length, 2%, 41%, 62% and 68% from the first to the fourth turn; with both, as the wavelet projects, 66%, 71%, 77% and 79%; with the Cycle Scanner, 14%, 15%, 16% and 17%. The wavelet's length was off by about 13% at the last bar and about 3% in the middle of the data (medians); the scanner's by 0.5%.

## Goertzel, Stability and Cycle Prominence

With the scanner's PeakFinder ranking switched on (the same 211 windows), the top-ranked cycle with a Stability Score of 0.4 or more hit its next turn in about 35% of the cases (95 cycles; chance about 21%), the strongest wavelet cycle per window in about 29% (chance about 22%). Ranks 2 and 3 added nothing. The sample of top-ranked steady cycles is small, so the lead over the wavelet (about 8 points above chance) is not yet proven; it points in the same direction as the precision tests.

## The next turn

In the same real-market check, a cycle's projection carried its edge for the next turn. Over all turns of the next two cycles, and for the third and fourth turns alone, neither the scanner's stable cycles nor the wavelet's cycles did better than chance.

## The two phases

In the same check, the current phase projected slightly better than the average phase only for unsteady cycles; for steady cycles, both did equally well. When the two phases were more than a quarter of a cycle apart, the Stability Score averaged 0.06, and neither phase hit the next turn better than chance.

## After the talk: the next turn

The four S&P 500 cycles of the talk, projected from its last bar (6 June 2025), against the S&P 500 up to 2 October 2026 (`fetch_sp500_followup.py` for the two steady cycles; the same method for the other two). Only the next turn counts: a projection should never be trusted further. The realised turn is the turn of the band-passed cycle in the later data, the highest (lowest) point within a quarter cycle on both sides; a hit is within an eighth of a cycle.

| Cycle | Stability Score on 6 Jun 2025 | Next projected turn | The turn that came | Off by |
|---|---|---|---|---|
| 173 days | 0.70 | top, 12 Aug 2025 | 12 Aug 2025 | 0 trading days (hit) |
| 119 days | 0.64 | top, 3 Jul 2025 | 24 Jun 2025 | 7 trading days early (hit) |
| 52 days | 0.37 | low, 24 Jun 2025 | 9 Jun 2025 | 10 trading days early, a fifth of a cycle (miss) |
| 140 days | 0.20 | top, 29 Jul 2025 | 11 Jul 2025 | 12 trading days early (hit) |

![The two steady cycles after the talk](../figures/print/fig-stab-13_sp500-after-the-talk.png)

*The S&P 500 from May to October 2025, and the 119-day and 173-day cycles as projected on 6 June 2025 (dashed) against the cycle as the data later held it (blue), both in index points. Triangle: the projected top; dot: the top that came. This figure is not in the book.*

Both steady cycles hit their next turn. Of the two unsteady ones, one missed and one hit; in single cases, luck has its share, and four cases prove nothing. The S&P 500 kept rising through both tops of the steady cycles, more slowly after the 173-day top (+6.7% in the 43 trading days before it, +3.2% in the 43 after). A scan of 1 February 2022 to 2 October 2026 still finds both steady cycles, at 120 days (Stability Score 0.57) and 182 days (0.64). `py figures_sp500.py --table` rebuilds the table.

A note on momentum indicators, since the price only rose: the S&P 500's rate of change over half a cycle (60 and 86 trading days) peaked on 7 July and 12 August 2025, right at the projected tops. That is no independent confirmation. Both cycles had their low in the sell-off of April 2025, and a rate of change over n days jumps n days after a sharp low, whatever n is. A 14-day RSI peaked on 28 July; longer RSIs peaked weeks later.

## The running example: the S&P 500 scanned on 22 November 2022

The book follows one scan through several chapters: the S&P 500 scanned as if today were 22 November 2022. This chapter builds the score on its cycles and tells what its dominant cycle did next. The numbers come from `fetch_sp500_nov2022.py` and from the script that draws the chapter's figures on this example, which is not in this repository:

- **The window:** 1,200 daily closes from 20 February 2018 to 22 November 2022 (Yahoo Finance, `^GSPC`, closes as quoted). Close on the scan day: 4,003.58.
- **The scan** (HP filter, lengths of 30 to 400 days, the peak finder and the Stability Score on): 20 peaks, 13 of them with a Bartels score of 49 or more. Three carry a Rank: 80 days (Rank 1, Bartels score 91.9, Stability Score 0.79, amplitude 66.8 points), 287 days (Rank 2, 74.8, 0.66, amplitude 100.7) and 168 days (Rank 3, 96.6, 0.48). The strongest cycle of the list is 49 days (91.4, 0.53), without a Rank.
- **The four cycles of the chapter's figures:** 80 days (0.79), 287 days (0.66), 71 days (Bartels score 75.4, Stability Score 0.33) and 39 days (79.4, 0.15). Three of them are shown on the last 600 closes, because the swing of March 2020 would flatten everything else on the scale. The 287-day cycle is shown on all 1,200 closes: it repeats only four times in the window.
- **The dials** (degrees against the average timing, plus is late; the newest twelve repetitions at most, oldest first). 80 days: +144, +113, -81, +18, -50, -68, -6, -50, -65, -3, +6, +13; the dot at +18 is the largest, the repetition of early 2020. 287 days, four repetitions: -27, +30, -139, -4, with sizes 0.38, 0.78, 0.25 and 1.00 of the largest. 71 days: +8, -46, +13, -7, +6, +123, +115, +149, -139, -90, -25, +11. 39 days: +99, -180, -170, -69, -2, +36, +2, -116, -60, -80, +33, -159. An eighth of a cycle is 45 degrees.
- **The projection:** the length of the scan, the current phase, the next turn only. The 80-day cycle's next top falls 7 trading days after the scan day, on 2 December 2022.
- **What the index did:** high close 4,080.11 on 30 November 2022, two trading days before the projected day; 14.1 percent above the low close of 12 October 2022 (3,577.03). From the high the index fell over four weeks, with a bounce to 4,019.65 on 13 December, to its low close of 3,783.22 on 28 December 2022, 19 trading days after the high and 7.3 percent below it. The figure ends on 30 December 2022 (3,839.50). After that the index rose: it closed at 4,076.60 on 31 January 2023 and at 4,119.21 on 1 February 2023, 1 percent above the high of November. 1 February is the day on which the cycle of the scan, carried on unchanged, would have had its low. So the cycle measured in November was good for its next turn and not for the one after, which is why a projection is used for its next turn only.
- **The halves of the cycle before the scan,** close to close at the turns of the scan's wave carried back: low 16 February to top 14 April 2022, minus 1.8 percent; top 14 April to low 13 June, minus 14.6 percent; low 13 June to top 10 August, plus 12.3 percent; top 10 August to low 6 October, minus 11.1 percent; low 6 October to the high of 30 November, plus 9.0 percent. The scan has seen these closes; this part is a description, not a forecast.
- **The show of the evening before:** "US markets cycles update: How will 2022 end and 2023 start?", Market Cycles Report (Cycles TV), 21 November 2022, https://www.youtube.com/watch?v=qZZx19opbWU. The two phrases the chapter quotes are spoken at about 14:34. The Stability Score was not on the screen yet.
- **The hit rates** of the book's tests (211 scans; 35 percent against 21 by chance for the top-ranked cycle with a score of 0.4 or more; 28 against 24 and 22 for the larger group) are not in the printed chapter. They are under "The scanner check" and "Goertzel, Stability and Cycle Prominence" above.

## The four cycles of the talk

The three steps, the four cycles and the dials on the window of the talk in New York (the S&P 500 from 1 February 2022 to 6 June 2025, 840 closes) are not in the printed chapter: 173 days (Stability Score 0.70), 119 days (0.64, the top-ranked cycle of that window), 52 days (0.37) and 140 days (0.20). These are the four cycles shown on stage, with the scores of today's scanner. Their figures are `fig-stab-04` and `fig-stab-05`, by `figures_sp500.py`, and `fig-stab-06`, whose script is not in this repository; what they did after the talk is in the section "After the talk: the next turn" above.

## What the book tells in short

These passages are not in the printed chapter. They answer questions that other cycle analysts ask more often than readers do. So the book keeps them short, and they stand here in full.

### Where I talked about the three kinds of variation

For many years, I have talked about how a cycle varies in length, phase and amplitude. I presented these ideas at the power user conferences of Wave59, a charting software for traders. In Las Vegas in 2011, I spoke on cycles in geomagnetic activity, the very field in which Bartels built his test. In London in 2013, my title was "Time is cyclical". New York in 2025 was one more stop.

### One more word on correlation

One more word on correlation, because the match in Step 3 is one. I have always warned against correlation, and I still do. The usual way is to correlate the price with an ideal wave. That mixes up two things: whether the turns come on time, and how big the cycle's swings are compared with the moves of the price. A cycle with perfect timing gets a lower number when its swings grow and shrink, when a trend runs underneath, or when other cycles are mixed in.

In the Stability Score, the correlation does one job only: timing. The score isolates the cycle first, so trend and other cycles are gone. It takes the match window by window, newest first. And a correlation hardly cares how big the swings are. What the match asks is simple: do the ups and downs line up in time? Used this way, the correlation turned out to be the best judge of timing I tested.

### Which phase to project with

The Stability Dial also explains a setting that confuses many users of the scanner. Every cycle comes with two phases. The current phase comes from the latest repetitions only. The average phase comes from all repetitions in the window. Which one should you use?

For a projection, use the current phase, because it is closest to the here and now. This is the rule of the chapter "Before you trust a peak": the current phase counts, not the phase averaged over the full data set.

Think of the clock and the rhythm from the chapter "Cycles in seconds". If a market cycle were a clock, the two readings would always be the same, and we would not need to tell them apart. A market cycle is a rhythm, and a rhythm drifts. That is why its current phase differs from its average phase. The average phase has its own job. It is the steadier reading, and the Stability Score takes it as its reference.

But the two phases also carry a message. For a steady cycle, they agree, because the newest dots on the dial sit where all the dots sit. When they differ, the cycle has moved.

Here is an extreme case, made up to show the effect. A steady 110-bar cycle runs for years. Then, over its last three repetitions, its turns flip by half a cycle. Many cycle analysts call this an inversion.

*The figure `fig-stab-07_dial-phase-flip.png`, whose script is not in this repository, so it does not show here: A made-up steady 110-bar cycle whose turns flip by half a cycle over its last three repetitions. Top: the last 1,000 bars, the flipped stretch in amber and the old beat carried on as a dashed line. Below: the Stability Dial, the average phase up. The current phase (amber) points to the newest dots. Scores from the Cycle Scanner.*

Bartels still gives this cycle 100, because for most of its history the cycle was perfect. The Stability Score gives it 0.00, and that is right. The score asks about the newest repetitions only, and all three of them run against the ideal wave.

Suppose the flip had happened six repetitions ago, and the cycle had held its new beat since. Then the score would be back near 0.8. The newest windows would be in step again, with the new timing. The score does not punish a cycle for its past. It tells you where the cycle stands now. And on the dial, the current phase points to the newest dots, on the opposite side from the average phase.

So here is my rule. Project with the current phase. But when the scanner's two phase readings disagree a lot, take it as a warning, just like a low Stability Score, and do not trust that projection. In my tests, cycles whose two phases were more than a quarter of a cycle apart did no better than chance.

The warning only works one way. A big gap means trouble, but a small gap does not mean the cycle is fine. The 140-day cycle of the S&P 500 had two almost identical phase readings, and a Stability Score of 0.20. Always check the score.

### Why not wavelets? The short version

At this point in a talk, I expect a hand to go up: what about wavelets? They deserve a closer look, because they seem to solve exactly the problem of the two test series. A spectrum cannot tell you when a cycle was active. A wavelet can. It slides a short wave along the series and reads one stretch at a time.

The map a wavelet draws of the first test series shows the sequence beautifully. First comes the 50-bar cycle, then the 30-bar cycle, then the 110-bar cycle. Only the last one is still running at the end. It looks as if the problem from the beginning of this chapter is solved.

But a projection needs something other than a picture of the past: the length of the cycle and its phase, both at the last bar. Everything else is history, and the priority is the here and now.

And the last bar is exactly where a wavelet is at its weakest. To read a cycle at a certain bar, a wavelet needs data on both sides of that bar. After the last bar there is none, so it fills the gap with a guess. The length comes out blurred, and the wavelet reads the phase for that blurred length.

A wrong phase moves every projected turn by the same amount. A wrong length adds a drift on top, a little more with every cycle you project forward. The two errors stack up. I tested this on 100 cycles with trend and noise. The wavelet missed the timing at the last bar in most of them. The Goertzel spectrum of the Cycle Scanner, read at the same bar, hit it in most of them.

This is physics again. The wavelet chose time over length, and it pays at the last bar. The spectrum chose length over time, and it pays with the time axis.

That is why I do not try to beat physics with one single tool. The Goertzel spectrum gives me the length and the phase at the last bar, as sharp as possible. The Stability Score brings back the time the spectrum lacks. And the Rank tells me how clearly the cycle stands out in the spectrum.

On real markets, I used decades of daily data from the Nasdaq, crude oil and natural gas. The top-ranked cycle with a steady score hit its next turn more often than anything else I tested, wavelets included.

Wavelets are not useless. There is no good or bad algorithm, only the right one for the job. For a look back at when a cycle came and went, the wavelet map is a fine picture. But for the right side of the chart, where we trade, I stay with the spectrum, the score and the Rank.

Wavelets come in a beautiful wrapper, and they look as if they solve the problem of time. If you think about using wavelets, or someone tells you they are the great new thing after Fourier, ask one question. How precise are their length and phase at the last bar? That is where every projection starts, and that is where they fall short. It took me years of experience and testing to reach this conclusion. In my own work, wavelets never outperformed the scanner when it came to projections and the precision of length and phase.

## Why not wavelets: the argument in full

The book keeps one paragraph on wavelets, in the section "Physics, not a weak algorithm". This is the full argument, with its two figures. These passages are not in the printed chapter.

At this point in a talk, I expect a hand to go up: what about wavelets? They deserve a closer look, because they seem to solve exactly the problem we started with. A spectrum cannot tell you when a cycle was active. A wavelet can.

![](../figures/print/fig-stab-08_wavelet-map.png)
*The wavelet map of the test series where the cycles run one after the other. Dark means a strong cycle at that length and time. Shaded at both ends: the zones where the wavelet runs out of data and its readings become unreliable.*

Here is the wavelet map of our first test series. It shows the sequence beautifully: the 50-bar cycle first, then the 30-bar cycle, then the 110-bar cycle. It even shows that only the 110-bar cycle is still running at the end. So wavelets answer my second question too: is the cycle still running? It looks as if the problem from the beginning of this chapter is solved.

But a projection does not need a beautiful picture of the past. It needs two things at one single place: the length of the cycle and its phase at the last bar. Everything else is history. The priority is the here and now.

And the last bar is exactly where a wavelet is at its weakest. To read a cycle at a certain bar, a wavelet needs data on both sides of that bar. At the right edge, there is no data after the last bar. So the wavelet has to fill the gap with a guess. That is the shaded zone on the right of the map. It grows with the length of the cycle, and every projection starts inside it.

How much does that matter? I measured it on 100 test cycles with trend and noise, where the true cycle is known.

![](../figures/print/fig-stab-09_wavelet-edge.png)
*Left: how often the timing read by the wavelet is off by more than an eighth of a cycle, from the middle of the data to the last bar, for 100 noisy test cycles; the blue dot is the Cycle Scanner at the last bar. Right: one typical test cycle (the one closest to the typical error of both methods), with the projections of the wavelet and of the Cycle Scanner from the last bar.*

In the middle of the data, the wavelet reads the timing of a cycle well. Then, the closer it gets to the last bar, the more often it is off. At the last bar itself, it misses the timing in most of the test cycles. The Goertzel spectrum of the Cycle Scanner, read at the same last bar, hits it in most of them. And it gets the length almost exactly, where the wavelet is off by more than a tenth. The typical case on the right says it all. The wavelet projects its turns too late, and the scanner's turns sit almost on top of the true ones.

Why does the edge hurt so much? Because a projection is built from two numbers, and at the edge the wavelet gets both wrong at once. First the length: at the last bar, the wavelet only knows it roughly. Then the phase: the wavelet reads it for that rough length, from data that runs out half way. A wrong phase moves every projected turn by the same amount. A wrong length adds a drift on top, a little more with every cycle you project forward. The two errors stack up. The further you project, the larger they grow.

The Goertzel spectrum avoids both. It measures the length over the whole window, as sharp as the data allows. Then it reads the phase at the last bar for exactly that length. The Stability Score then checks that a cycle of this length has really been there, in step, over the last several repetitions. Only then is a projection worth drawing.

This is physics again, not a weak wavelet. The wavelet has chosen time over length, and it pays at the edge. The Goertzel spectrum has chosen length over time, and it pays with the time view. My approach does not try to beat physics with one single tool. It uses three measurements, each for the job it does best:

1. **The Goertzel spectrum:** the length of the cycle and its phase at the last bar, as sharp as possible.
2. **The Stability Score:** the time view the spectrum lacks. Has a cycle of exactly this length been there, in step, over the last several repetitions, and is it still running right now?
3. **The rank:** how prominent a cycle stands out in the spectrum, as the chapter "What the eye sees in a spectrum" showed.

And on real markets? Over decades of daily data from the NASDAQ, crude oil and natural gas, the top-ranked cycle with a steady score hit its next turn more often than anything else I tested. Wavelets included.

So, are wavelets useless? No. There is no good or bad algorithm, only the right one for the job. For a look back at when a cycle came and went, the wavelet map is a fine picture. But for the right side of the chart, where we trade, I stay with the spectrum, the score and the rank.

So if you think about using wavelets, or someone tells you they are the great new thing after Fourier, ask one question. How precise are their length and phase at the last bar? That is where every projection starts, and that is exactly where they fall short. It took me years of experience and testing to reach this conclusion. In my own work, wavelets never outperformed when it came to projections and the precision of length and phase. Now you have seen why.

## References

- Armstrong, Charles E. (1973): "Testing Cycles for Statistical Significance. Applying the Bartels' Test of Significance to a Time Series Cycle Analysis", *Cycles*, October 1973, pp. 231 to 235, reprint of Publication No. 12 of the Foundation for the Study of Cycles (1944).
- Bartels, Julius (1935): "Random fluctuations, persistence, and quasi-persistence in geophysical and cosmical periodicities", *Terrestrial Magnetism and Atmospheric Electricity* 40(1), pp. 1 to 60.
- Torrence, Christopher, and Gilbert P. Compo (1998): "A Practical Guide to Wavelet Analysis", *Bulletin of the American Meteorological Society* 79(1), pp. 61 to 78 (confirmed at Crossref).
- Millard, Brian J. (1999): "Channels & Cycles: A Tribute to J. M. Hurst", Traders Press, ISBN 978-0-934380-50-8.

Text and figures under CC BY 4.0, code under the MIT licence (see the root of the companion repository).
