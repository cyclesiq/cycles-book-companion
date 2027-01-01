# Dynamic cyclic channels: method and numbers

Companion page to the book chapter "Hurst's envelope rebuilt: dynamic cyclic channels". It holds what the chapter tells in words and the numbers that were kept out of its text: the settings of the channels, the full tables of the walk-forward record, the measurements behind the level pin, the decisions taken against alternatives and why, and where every number comes from. The chapter explains why; this page records how and how much. The numbers come from the pilot's research record of August 2026. Sections 12 and 13 hold passages that are not in the printed chapter.

**A word on words.** The pilot's record, and so this page, calls the bar on which the convergence score crosses its upper threshold "the trigger". The book keeps that word for something else: price itself, measured by the cyclic RSI, inside a condition. In the book the dark stripe is the condition, the alignment of the floors with price pressing into them. Read "trigger" on this page as "the dark stripe". The arrows in the chapter's Nasdaq 100 figure are the author's own marks, set by hand, and belong to no record on this page.

## 1. The construction in short

**Scanner.** The Cycle Scanner reads the last 1,000 bars of closes (log scale; the channels' pilot ran on this window, and every number on this page was measured with it; the book's standard scan window is 1,200 bars, three repetitions of the longest cycle a scan looks for), with cycle lengths from 15 to 400 bars, the scanner's standard detrending and a Bartels limit of 10 (the test of the chapter "Before you trust a peak"). The scan is repeated every 50 bars.

**Channels.** Up to three cycles carry a channel each: taken in order of strength, with a Stability Score of at least 0.5, each length at least 1.5 times the one before it, and at least three full cycle lengths of data behind it. The window of each channel is its cycle's length rounded to an odd number of bars, so that the average can be centered. The 0.5 is the pilot's rule; the book's dominant-cycle rule uses 0.4 as its veto, and the one number for the book is settled in the recommendations chapter.

**Midline.** The centered moving average of the log close, with the cycle's length as its window. A centered average with a window of N bars removes the N-bar wave; the midline of the short channel therefore carries the medium and the long wave, the midline of the medium channel only the long wave, and the midline of the long channel is close to the trend.

**Width.** The 0.97 quantile of the deviations of the close from the midline, computed above and below the midline separately. No standard deviation, no amplitude; the band records where price has actually strayed.

**Live edge.** The last half-window of each channel has no centered average, because the bars it needs do not exist yet. The gap is filled in three steps: the measured cycles are continued past the last close, just far enough to complete the average, with a fit over a window of three times the longest cycle and a prior on the measured phase (strength 3); the continuation is pinned to the last close (the level pin of Pilot 2, on by default); and the rebuilt midline is then smoothed as little as possible so that every close stays inside the band (strength 25). The channel ends at the last bar. There is no forecast zone.

**Convergence score.** Per side, the squeeze (how tightly the floors, or the ceilings, of the channels have drawn together) times the pressure (how far price presses into them), scaled to 100 (edge factor 0.4, price cap 1.5, product combination). A context stripe appears at a score of 15 (top) and 10 (bottom); the trigger at 80 (top) and 70 (bottom). The bottom threshold is the dial between the number and the quality of the signals (section 4).

**Two signal layers.** The live layer redraws as bars arrive; the walk-forward layer stamps each bar with the data of that bar only and never revises it. Every number on this page is scored on the walk-forward layer.

## 2. The walk-forward record, daily

Five markets, daily bars: the S&P 500, Apple, gold, EURUSD and Bitcoin. The thresholds were tuned on four markets and tested on the fifth, in rotation. The payoff is the mean drift of the close over the 10 and the 20 bars after a bottom trigger, in basis points, with no costs or slippage, over overlapping windows, with 20 to 40 episodes per fold. The record itself calls this a thin sample.

| Market | Unconditional drift, 10 / 20 bars | After the bottom trigger | Reading |
|---|---|---|---|
| S&P 500 | 57 / 120 | 146 / 247 | 2.6 and 2.1 times the normal pace |
| Apple | 68 / 139 | 179 / 347 | 2.6 and 2.5 times |
| Gold | 80 / 162 | -90 / -208 | negative, despite an onset precision of 0.80 |
| EURUSD | 4 / 9 | no fires at 70 | inert |
| Bitcoin | 56 / 114 | -35 / -94 | falling knives |

Under the aligned scanner the onset precision of the bottom trigger reached 0.5 or better on two of the five markets (the S&P 500 at 0.50). The record calls both signal tiers weak evidence and the regime shading the robust layer.

**Hourly S&P 500:** onset precision 0.56, recall 0.48, 32 episodes, drift after the trigger about four times the normal pace. Hourly bars are softer evidence than daily ones, so hold this number loosely.

## 3. The level pin (Pilot 2, August 2026)

**The gap.** On 5 August 2026, on the daily S&P 500, the close stood at 7,723.6 and the cycle model's value at the last bar at 7,522.5: a gap of 2.6 percent, about one in-sample tracking error. The model had followed the shape of the waves over hundreds of bars and did not care about the level of the last close.

**The pin.** One offset, so that the continuation starts at the last close. The error of the live edge against the later confirmed centered average fell by 35 percent pooled, and it fell on every symbol and every span tested. A continuation shaped like the ideal composite instead came out 6.3 percent worse pooled and 21.9 percent worse on the S&P 500.

**At the signal level** (the S&P 500 and Apple pooled, 2,000 walk-forward bars each, the bottom trigger):

| | Before the pin (Pilot 1, thresholds 90 / 70) | After the pin (thresholds 80 / 70) |
|---|---|---|
| Signal bars | 221 | 41 |
| Episodes, mean length | about 33, 6.7 bars | 9, 4.6 bars |
| Mean drift after 10 bars | +162 bp | +574 bp |
| Mean drift after 20 bars | +320 bp | +1,013 bp |
| Onset precision | 0.52 | 0.67 |

At the statistically best threshold the episodes averaged 13 bars; the thresholds 80 / 70 were chosen for crisp marks at the lows instead of long ribbons.

## 4. The frequency dial

Under the pin, the bottom threshold trades the number of signals against their quality (fires in 2,000 pooled bars, then the mean drift after 10 and 20 bars):

| Bottom threshold | Fires | Drift after 10 bars | Drift after 20 bars |
|---|---|---|---|
| 10 | 299 | +208 bp | +397 bp |
| 20 | 200 | +273 bp | +520 bp |
| 40 | 107 | +436 bp | +728 bp |
| 70 | 41 | +574 bp | +1,013 bp |

In words: before the pin the daily S&P 500 showed about three green signals a year (Pilot 1); under the pin a green trigger comes about once a year per equity market (nine episodes in 2,000 pooled bars of two markets).

## 5. Tops

No top trigger ships. Across the designs tried, the onset precision at tops ran from 0.33 to 0.52 on the walk-forward layer, below the bottom trigger. On the finished chart (in sample) the top signals of the S&P 500 looked right about half the time (precision 0.53); stamped live, a fifth to a third of the time (0.19 to 0.34). After a red stripe on daily equities, the forward returns ran below their average: a caution light. On Bitcoin, price climbed after red stripes at about four times its normal pace: the crests were platforms, not tops.

## 6. The controlled test

A synthetic series with known truth: a gentle uptrend plus two clean waves, `y = 4.60 + 0.0002 t + 0.030 sin(2 pi t / 40) + 0.015 sin(2 pi t / 113 + 1)`, 600 bars, without noise, channels with windows of 41 and 113 bars. The series was cut off at 50 different points and the live edge rebuilt each time with the two waves as its cycle model. The largest error of the rebuilt edge against the true centered average was 1.7e-10 basis points.

## 7. The Bollinger baseline

A Bollinger band of 20 days and two standard deviations was scored on the same walk-forward footing. Its touch of the lower band was competitive on bottom-touch timing on several markets, on three of the five the strongest single bottom signal, and weaker at tops. The two were not blended (section 9). The line "tops beaten on four of five markets" exists in the decks only, not in the validation report, and the chapter does not quote it.

## 8. The two dated episodes

The S&P 500 of 27 March 2026 (the trigger with the index near 6,370; the swing low the next trading day; about +8 percent after 10 trading days and +12 percent after 20) and the early signals of August and September 2022 before the low of October 2022 come from the article and the decks, not from the validation report. They are episodes, told in words in section 12; the measured rate is the record above.

## 9. Decisions against, and why

- **No top trigger**: no design reached a usable precision at tops out of sample; tops smear in drifting markets.
- **Nothing drawn beyond the last bar**: a channel projected past the last price added nothing to any validated signal and invited reading it as a prediction.
- **No Bollinger blend**: the baseline is reported next to the channels, not mixed into them.
- **No ladder guardrails**: rules that forced a harmonic or a coverage structure on the three cycle lengths lost to the plain rule (the strongest steady cycles with the ratio floor); the best harmonic ladder found was the one the plain rule had picked.
- **The pin on, close only, no forecast zone**: the adopted configuration of August 2026.

## 10. How to read the numbers

- Forward drift is not a trading return: no costs, overlapping windows, a thin sample.
- About every second signal marks a real low across the markets tested; the 27 March 2026 episode is the best case, not the rate.
- Timing is not profit: gold's lows were well timed (0.80) and the drift afterwards was negative.
- The hourly numbers are softer evidence than the daily ones; the hourly Bitcoin result rests on five episodes and is not quoted.
- The composite comparison in section 3 is about the shape that steers the live edge, not a verdict on the composite as a tool.
- A red stripe on equities is a caution light, never a short entry.

## 11. Where the numbers come from

The validation report of the pilot (August 2026, section 0 for every number quoted; sections 3, 5, 6 and 8 for the controlled test, the layers, the baseline and the decisions), the handover of Pilot 2 (the level pin) and the article draft of August 2026: three unpublished research records of the author. Where they differed, the validation report decided. The price data behind the record came from the cycles API's own market feed and is not redistributed here; the application computes the channels live. The channels run in the Cycles IQ application; a route in the cycles API is planned, and its name follows here when it exists.

## 12. The record in words

This passage is not in the printed chapter. It tells the walk-forward record in words, and its heading was "What the markets said, and where there is no edge". It carried too many facts and figures for the reader's flow, so it stands here, word for word, for the reader who wants the record in words. The numbers are those of sections 2 to 8.

All of this would be a nice story if we had not tested it the hard way: walk-forward on five markets, the S&P 500, Apple, gold, the euro against the dollar and Bitcoin, on daily and on hourly bars, with the thresholds tuned on four markets and tested on the fifth, in rotation. The payoff was measured as the drift of price in the ten and twenty bars after a signal, not as a trading account: no costs, overlapping windows, a few dozen episodes per market. A thin sample, by the record's own word, and I ask you to read the numbers in that light.

The green signal works at equity bottoms. On the daily S&P 500 and on Apple, price after a dark green stripe drifted upward at about twice the market's normal pace over the following two to four weeks, between 2.1 and 2.6 times. The hourly S&P 500 showed the same picture on a shorter clock, at about four times the normal pace, though hourly bars give a softer kind of evidence and I hold that number more loosely.

Pinning the projection to the price made the signals fewer and sharper. On the S&P 500 and Apple together, over 2,000 walk-forward bars each, the dark green stripe went from about 33 episodes of a week and a half to nine of about a week, the drift in the twenty days after it from about three percent to about ten, and the share of signals that marked a real low from one in two to two in three. Under the pin a dark green stripe comes about once a year per equity market. Before it, the daily S&P 500 showed about three a year. Fewer, and worth more. Across all the markets and versions we tested, about every second signal marked a real low. That, and not the best case, is the number to size with. One in two is a good rate for catching the low of a decline in which several cycles bottom. It is not certainty, and the channels never pretend it is.

The best case was 27 March 2026. The S&P 500 had been selling off for weeks, the three floors had drawn together, and price knifed into the cluster. With the index near 6,370 the trigger fired. The swing low printed on the next trading day. Ten trading days later the index stood about eight percent higher, after twenty about twelve.


And the honest counterpart. In the long grind down to the bear-market low of October 2022, the trigger fired in August and again in September, early, into further decline, before the October signals caught the turn. A trader who bought in August was under water for weeks before the market agreed with the cycles.


There is no top signal, because tops smear, as we saw. In every version we tried, the signals at tops could not reach the timing of the signals at bottoms once they were scored live, so the method ships none. The red stripe is a caution light on equities: after it, the market's forward returns ran below their average. Tighten stops, take partial profits. Never treat it as a short entry.

And the method tells you where it has no edge, which is the part of a record I trust most. On the euro the cycles turn and the market barely drifts afterwards; there is little to harvest. On daily Bitcoin, converged lows were falling knives. On gold the timing of the lows was good, four signals in five near a real low, and the drift afterwards was negative all the same. Timing is not profit.

Finally, the comparison that started the chapter. We ran the plain Bollinger band, twenty days and two standard deviations, against the channels on the same walk-forward footing, and credit where it is due: its touch of the lower band was competitive, on three of the five markets the strongest single bottom signal there was. The difference lies in what each band knows. The volatility band flags every stretch. The cycle context says which touch deserves capital.

## 13. The builder's steps

These passages are not in the printed chapter. The printed chapter is about half as long as the text they come from, and they stand here word for word: why the envelope left the charts, how the lengths are chosen, how the blind zone is filled, the width, the composite, and what a stripe is on its own day.

The figures they point at are `channels-f2_nested-live-edge.png`, `channels-f3_controlled-example.png` and `channels-f4_composite-vs-channels.png`. The pictures are not stored in this repository. Run `python make_figures.py` in this folder, and it draws them into `../figures/print/`, where the lines below look for them. The passages call them CH2, CH3 and CH4, their labels in the longer text. In the printed chapter these three labels belong to other figures (see the README).

### From "What Hurst drew, and why it left the charts" (the three problems in full)

Three problems kept the envelope off the charts.

The first: the cycle length was guessed. Hurst picked his windows by eye from a fixed menu of standard lengths, his nominal model. He had no tool that could measure which cycles were running in a market, and neither had Millard. I call it more a static nominal model, not that tuned to the market vibration.

The second is built into the centered average itself. If each value is plotted sixty days back, the last sixty days of the chart have no value at all. The average needs future bars that do not exist yet. So Hurst's envelope ends half a window before the last bar. It goes dark exactly where trading happens, at the right side of the chart, in the here and now. I call this the "blind zone". It turned a trading idea into a research tool.

The third is quieter. The band was as wide above the midline as below it. In a rising market, panics are violent and rallies are modest. Every crash stretches a symmetric band. Afterward it floats so far above price that tops never touch it, and the upper band stops meaning anything.

When I decided to rebuild the envelope, the first problem was already solved, by the Cycle Scanner. The other two I had to solve myself.

### The lengths come from the market

Before a single band is drawn, the Cycle Scanner reads the market's recent history. It reports which cycles are running right now, each with its length, its strength, how steadily it has kept its rhythm, and where it stands in its phase. The phase tells us the bar of the cycle's most recent trough. From that list I take the strongest cycles that are steady enough and give each one its own channel. Usually there are three, a short, a medium and a long one, nested inside each other. Each channel is a centered average with a window of its cycle's length, wrapped in a band.

That is the "dynamic" in the name. Hurst's lengths came from a menu. Here the next scan sees it when the market's cycle structure morphs, and the channels morph with it.

I confess I tried to be cleverer than the scanner. I wrote rules that forced a tidy harmonic spacing between the three lengths, each a simple multiple of the next, the way the textbooks like it. The rules lost to the plain choice of the strongest steady cycles. The best harmonic ladder I found was the one the plain rule had picked anyway. When harmonic structure is really in a market, the scanner finds it on its own. When it is not, forcing it draws channels around cycles that are not there.

One thing about the nesting is easy to miss, and you need it to read the figures. A centered average with a window of 40 bars smooths the 40-bar wave away. What remains in that midline are the longer waves. So the short channel's midline swings with the medium and the long cycle. The short wave shows up as price moving up and down inside the short channel's band. The medium channel's midline carries only the long wave, and the long channel's midline is nearly the trend. Each channel holds its own cycle and rides on the cycles above it.

![Figure CH2](../figures/print/channels-f2_nested-live-edge.png)
*Figure CH2: Two nested channels on a synthetic market, a short one of 41 bars and a long one of 97. Solid where the centered average has all its bars. Dashed over the last half-window, where it is rebuilt up to the last bar and not one bar further, as the next section tells.*

### Filling the blind zone

The last half-window of every channel has no centered average, because the future bars it needs do not exist yet. The rebuild fills that gap. We know which cycles are running, and we know where each of them stands. If the scanner says the 121-day cycle bottomed forty bars ago, we know roughly where that wave is today and where it will be over the next sixty bars. So I let the measured cycles run on, just far enough past the last close to complete the average. The midline reaches the last bar. Then I bend this rebuilt midline, as little as possible, so that the band still contains every actual close. Hurst's own principle, price lives inside the envelope, holds right up to today. Look again at the dashed section of the last figure. That is the live edge.

Do not mistake this for a forecast. The cycles are continued for one purpose, to complete the average up to today. The channel ends at the last bar. Nothing is drawn beyond it. You could draw it further. Millard did that, and cycles offer that beautiful opportunity to plot something into the future. But I had learned that you need to be really careful with projecting cycles into the future. I did not want to project the channels into the future based on cycles.

I tested that version too, a channel projected past the last price, and it added nothing to any signal. What it added was the temptation to read it as a prediction, so it went. If we trade, we trade now, not in two weeks.

The here and now has priority over a mathematical fit with the past. The continued cycles start at the last close, where the price is. They do not start where a model fit to the last six hundred bars says the price should be. The first version started there. The day I plotted its projection, it sat below the market, as if the price were somewhere it was not. Pinned to the last close, the live edge came clearly closer to the centered average that the later bars confirmed, on every market and every channel length I tested. The signals became fewer and sharper.

The dashed part of the channel is a live estimate. As new bars arrive, it refines itself, so the line you saw yesterday can look a little different today. Traders call that repainting. Yes, the live edge repaints. I did not hide that, and I will come back to it in a few pages.

I like to see a method work where the truth is known, so here is a controlled example. Take a gentle uptrend with two clean waves of 40 and 113 bars. Cut the series off at fifty different points, and let the live edge fill the blind zone each time. Because the series is synthetic, the true centered average is known. The rebuilt edge lies exactly on it, at every one of the fifty points. So when the cycles are what the scanner says, the live edge is exact, and every error on a real market comes from the market breathing.

![Figure CH3](../figures/print/channels-f3_controlled-example.png)
*Figure CH3: The controlled example. (a) A synthetic series: a gentle trend plus a 40-bar and a 113-bar wave. (b) The 41-bar centered average removes the 40-bar wave. (c) The 113-bar channel with its blind zone empty. (d) The blind zone rebuilt, dashed, lying on the true centered average.*

### As wide as price strayed

The third change is about the width of the band. Hurst set his band by hand, wide enough to hold most of the price action. I do the same thing, measured. For each channel I look at how far price has strayed above and below its midline in the past, and I set the band just inside the widest of those touches. There is no standard deviation in it, and the width measures nothing about nervousness. It records how far this wave's price has actually strayed.

And I set it separately for the upper and the lower half. In a rising market the lower band ends up wider than the upper one, because panics are deeper than rallies. A symmetric band would float away above price after every crash, as Hurst's did. With the asymmetric one, a touch of the upper band means something again.

### Why not a band around the composite?

You have met the composite in the earlier chapters. It is the other way to see a market's cycles together. Add the detected cycles into one curve and you get an elegant answer to the question where price should be if its cycles were perfect sines. So why not simply wrap the band around the composite?

Because the market is not a perfect sine. Real cycles breathe. Their amplitude swells and fades, their phase wanders, and their lows are sharp while their tops smear out over weeks. The further the market strays from the ideal shape, the more the composite floats free of price, because it is drawn from theory. The centered average is the market's own vibration, with the shape, the amplitude and the level the market really had. That's why a channel does not look like a picture-perfect sine wave. The next figure shows the difference on a market that breathes.

![Figure CH4](../figures/print/channels-f4_composite-vs-channels.png)
*Figure CH4: The same breathing market twice. Above, the ideal composite calls the low about a month early, and the market's own wave bottoms later. Below, the lower bands of three nested channels converge where the market actually bottoms.*

I measured this too, when I rebuilt the live edge. I let the ideal composite shape steer it. It landed further from the later confirmed average than the edge anchored to the traded price, and on the S&P 500 clearly further.

The composite would show you a synchrony of cycles too, by adding individual cycles on top of each other. But those are theoretical cycles. The cyclic channels work on the real price swings. They are derived from the real price oscillations, not from the theoretical cycle oscillation, and I think that is a new path.

### What you would have seen on the day

I promised to come back to repainting. A chart of the past always looks perfect. Was it drawn with data the market did not have yet?

For the stripes, the answer is no. Whether a bar gets a stripe is decided with the data that existed on that bar, and with nothing more. The decision is made once. No later bar can move a stripe, add one or take one away. So when you look back over the chart, you see what you would have seen on that day.

Only the bands near the last bar are still an estimate, and they settle as new bars arrive. A stripe is drawn with the bands as they stood on its own day, and it stays where it is when the bands settle.

My tests were scored the same way, with the data of each day only. Play any market forward through its history, one bar at a time, and you can watch the stripes appear, and sometimes fail. A signal you could not have seen on the day is not a signal.

### Single passages from the sections that are in the printed chapter

- "It looks like a simple technical indicator. Behind it sits the whole logic of this book. The scanner finds the strongest steady cycles and measures their length, phase and amplitude. The channels are built on the real wave rather than on a theoretical sine. And the stripes mark the moment when the floors and the price agree."

- "My tests on five markets showed the same. No version of a signal at tops reached the timing of the signals at lows, once each was scored with the data of its own day only."

- "Bunched floors with price far above them mean nothing. The waves may be lining up, but the market has not arrived. Price at one lone floor without the others is one wave's opinion. When both align, several independent cycles and the price itself say the same thing at the same place."

- "That is useful information, and nervousness is all it knows."

- "It cannot tell whether a wave is bottoming under that touch or whether the decline is only halfway through. And because its average trails behind price, the whole channel arrives late to every turn."

- "Price respected the band with a regularity that I can only call eerie."
