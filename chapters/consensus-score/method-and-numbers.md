# The Cycle Consensus Score: method and numbers

Companion page to the book chapter "The Cycle Consensus Score: let the cycles vote". It holds what the chapter tells in words, and what the chapter's text leaves out to keep its story clear: the rules of the cycle selection, the formulas of the score, the four phase bands and how to read them, the four worked readings of the cycle vote, the seven states of the momentum layer, the reading table, the numbers of the walk-forward test, the three Dow readings of the chapter's figures as the cycles API computes them, and the API route with its settings and fields. Source: the technical paper "Cycle Consensus Score: A Predictive Approach to Change-in-Trend Detection Using Multi-Cycle Phase Analysis" (March 2026).

## 1. Cycle selection

1. Cycles are sorted by strength; a gap analysis finds the point where strength drops off sharply. Everything above the gap forms the core cluster (at least 3, at most 10 cycles).
2. Cycles with a stability below 0.4 are removed.
3. The top 3 cycles by rank and the top 3 by stability are checked; any of them not yet selected is added back if its stability is above 0.5 and its length above 30 bars.

## 2. Quality and contribution

```
CycleQuality = 0.6 x Stability + 0.4 x NormalizedRank
Contribution = CycleQuality x Strength
```

The rank is normalised so that rank 1 counts as 1.0 and rank 5 as 0.2.

## 3. The four phase bands

Each cycle votes by its average phase (its position averaged over all repetitions in the scanned window). The Cycle Scanner's phase score runs from -100 to +100.

| Band | Phase score | Where the cycle stands | Votes |
|---|---|---|---|
| Topping | +80 and above | within one eighth of its length of its peak, before or after it | bearish |
| Falling | -30 to -60 | past its peak, in the middle of its decline | bearish |
| Bottoming | -80 and below | within one eighth of its length of its trough, before or after it | bullish |
| Rising | +30 to +60 | past its trough, in the middle of its rise | bullish |

The phase scores do not take values in the gaps between the bands, so every selected cycle votes. The figure `charts_print/cs-c3_four-bands.png` draws the four bands on one cycle.

Two of the bands say "the turn is now" (topping, bottoming); two say "the turn is behind us" (falling, rising). Three readings on the bearish side, mirrored on the bullish side:

1. **Topping and falling cycles together:** bearish consensus with high conviction. Some cycles are turning down now, others have already turned and are falling.
2. **Only falling cycles, no topping:** the cycles have already turned; their peaks are behind them and the decline is under way. The reading confirms downward pressure; it does not announce a top that is still ahead.
3. **Only topping cycles, no falling:** the turn is happening now; the cycles are at their peaks, and none has moved into its decline yet.

A falling cycle is not on its way to a top; it has left its top. A bearish score that rests on falling cycles alone says that the cycles have turned, not that a turn is coming. For the same reason a bullish score is not the same as "bottoming": it can rest on rising cycles alone, whose troughs are behind them. Name the bands when you report a reading, or say bullish and bearish.

"Before the fact" (the lead of the score against the turn in price, section 7) and the bands (where each cycle stands against its own turn) are two different statements. A reading carried by falling cycles says the cycles have already turned while price may still be climbing: that is the divergence between the cycles and price, not a contradiction.

**Why the average phase.** The vote uses a cycle's average phase, its position averaged over all its repetitions in the scanned window, not the phase fitted to the last few bars. The choice was not the result of a long study: the scan works on the recent past anyhow, around a thousand bars, so there is not much history to average over, and the average phase is the simpler and the more common choice. It keeps the vote from being overcomplicated. The API reports both for every cycle (`avgPhaseScore`, `currentPhaseScore`); the vote uses the first.

```
Bullish = sum of Contribution over bottoming and rising cycles
Bearish = sum of Contribution over topping and falling cycles
```

## 4. The cycle score

```
T          = Bullish + Bearish
Direction  = (Bullish - Bearish) / T
Confidence = 0                     if T <= 1.0
           = (T - 1.0) / 5.0       if 1.0 < T < 6.0
           = 1                     if T >= 6.0
CycleScore = Direction x Confidence x 100, capped at +/-80
```

| Bullish | Bearish | T | Direction | Confidence | CycleScore |
|---|---|---|---|---|---|
| 12 | 0 | 12.0 | +1.00 | 1.00 | +80 (capped) |
| 8 | 4 | 12.0 | +0.33 | 1.00 | +33.3 |
| 2 | 0 | 2.0 | +1.00 | 0.20 | +20 |
| 0.5 | 0.3 | 0.8 | n/a | 0.00 | 0 |

## 5. The momentum layer (cyclic RSI)

The cyclic RSI is tuned to half the length of the best-quality cycle on the dominant side of the vote. Its reading is reduced to a score from -3 to +3, named after the trend that is exhausting:

| Score | State | Condition | Contribution to the final score |
|---|---|---|---|
| +3 | Bull Exit | was above the upper band, crossed below it within the last 4 bars | -20.0 |
| +2 | Bull Fatigue | above the upper band, turning down | -13.3 |
| +1 | Bull Exhaustion | above the upper band, still rising | -6.7 |
| 0 | Neutral | between the bands | 0 |
| -1 | Bear Exhaustion | below the lower band, still falling | +6.7 |
| -2 | Bear Fatigue | below the lower band, turning up | +13.3 |
| -3 | Bear Exit | was below the lower band, crossed above it within the last 4 bars | +20.0 |

```
FinalScore = CycleScore (capped at +/-80) - (CrsiScore / 3) x 20
```

Positive is bullish, negative is bearish. The cycle vote stops at +/-80 on purpose; the last 20 points belong to the momentum layer, so the full +/-100 is only reachable when the cycles and the momentum agree (bullish cycles at +80 plus a Bear Exit). The momentum layer moves the score by at most 20 points; it can change the sign only when the cycle score itself is within +/-20. The figure `charts_print/cs-c4_scale-of-the-score.png` draws the scale. A detected price-to-cRSI divergence changes the state's label, not its contribution.

## 6. Reading the net score

| Score | Reading | What to do |
|---|---|---|
| above +50 | strong bullish consensus | high alert for a turn up; look for price confirmation |
| +30 to +50 | moderate bullish | the cycles lean bullish; watch for entries |
| -30 to +30 | neutral or mixed | no clear cyclical bias; the trend is likely to continue |
| -30 to -50 | moderate bearish | the cycles lean bearish; watch for exits or hedges |
| below -50 | strong bearish consensus | high alert for a turn down; look for price confirmation |

Quiet zone: below 20 in absolute terms (the cycles disagree, the trend tends to continue). Loud zone: above 20 in absolute terms (the conditions for a turn exist). The strongest readings are the ones that diverge from price: a bearish consensus while price is still rising, a bullish consensus while price is still falling. When the score and the price trend agree, the reading confirms the trend rather than announcing a turn. A change of sign, from bullish to bearish or back, means more than a level that persists.

## 7. The walk-forward test

Dow Jones Industrial Average, daily data, 1982 to 2026, 11,402 bars, 19 walk-forward rounds (March 2026). Intermediate trend changes are defined with a 5% ZigZag: 284 of them in the period.

| Measure | Value | Definition |
|---|---|---|
| Turns with a strong score nearby | 97% | share of the 284 turns with a strong reading within 15 bars |
| Strong readings near a turn (precision) | 51% | share of strong readings that sat near a turn; the rest fired during sustained trends |
| Direction accuracy | 59% | share of the readings near a turn with the right sign |
| Trend continuation | 62% | share of quiet readings (below 10 in absolute terms) with no turn within the next 20 bars |
| Lead | 70% | share of strong readings that appeared before or exactly at the turn; on average 4 bars ahead |
| Lag of the rest | about 7 bars | the remaining 30% of the readings came after the turn |
| Bullish lead | 5.1 bars, 76% direction | bullish readings against swing lows |
| Bearish lead | 2.8 bars, 52% direction | bearish readings against swing highs |
| Robustness | CV 2.1% | variation across analysis windows from 500 to 1,300 bars |
| Weekly filter | about +8 percentage points | gain in precision and direction accuracy when the weekly score points the same way |

Fixed-horizon return accuracy (50 or 100 days) is about 50%; the score is built to flag turning conditions, not to predict returns over a fixed horizon.

The chapter's text quotes none of these numbers. The book prefers a forward record to a backtest: the chapter "The morning before the move" gives the walk-forward record of the newsletter's topping and bottoming calls since March 2026 instead (section 11).

## 8. The three Dow readings of the chapter

The chapter's three readings (the book's figures CS5, CS7 and CS8; the files `cs-c5_2007-top.png`, `cs-c6_2009-bottom.png` and `cs-c7_quiet-score-2017.png`) show three readings on the Dow Jones Industrial Average, each the score at the last bar of its window, computed on 4 November 2026 by the cycles API with its default settings (cycle lengths 15 to 400 bars, Bartels limit 10, the cyclic RSI included). `fetch_readings.py` fetches them, `figures.py` draws them.

| Reading | Window | Score | Bullish camp | Bearish camp | Cyclic RSI |
|---|---|---|---|---|---|
| 19 July 2007 | 7 Oct 2002 to 19 Jul 2007 (1,204 bars) | -80 | none | 6.45: topping 60 and 168 days, falling 94 and 143 days | neutral |
| 5 March 2009 | 28 Feb 2003 to 5 Mar 2009 (1,515 bars) | +87 (+80 from the cycles, +6.7 from a Bear Exhaustion) | 7.3: bottoming 78, 83 and 283 days, rising 215 days | none | Bear Exhaustion |
| 12 June 2017 | 1 Sep 2012 to 12 Jun 2017 (1,201 bars) | +3 | 5.40: bottoming 50, 88 and 161 days | 5.04: topping 98 days, falling 56 and 242 days | neutral |

On 20 November 2026 the application's consensus panel showed a bearish weight of 6.9 on the window of 19 July 2007, while the API's default settings give 6.45. The score is -80 in both, and the cause of the difference is open.

The scores of 2007 and 2009 are the ones of the New York talk (June 2026). The camp weights differ from the talk's (7.4 and 8.5 then, 6.45 and 7.3 today): the direction and the score are the same, and the book gives today's numbers, the ones a reader gets from the API. The 2017 reading was chosen from a walk through 2013 and 2017 in steps of ten trading days: a quiet score with both camps present in the middle of an uptrend. After it, the Dow did not close below the level of 12 June 2017 for more than seven months and rose from 21,236 to 26,617 on 26 January 2018.

## 9. The score through the API

The route is `POST /api/CycleConsensus/calculate` of the cycles API (`api.cyclesiq.com`, documentation at `/apidocs`). It takes the closes in the body (`datapoints`, at least 100 values) or one of your datasets with `?datasetid=` (with `from`, `to` and `maxbars` for the window). Settings in the body, with their defaults: `bartelsLimit` 10, `minCycleLength` 15, `maxCycleLength` 400, `savgolSmoothing` false, `includeCrsi` true. The answer is the consensus at the last bar of the window, so a walk-forward test calls the route once per day. The same calculation is on the Cycle Scanner route with `includeConsensus=true`, and in the MCP connector as `consensus_score`.

Fields of the answer: `combinedScore` (the net score, -100 to +100), `bullishConsensus` and `bearishConsensus` (the two camps), `bullishCycleCount` and `bearishCycleCount`, `crsiScore` (-3 to +3) with `crsiSignal`, `crsiLength` (the half cycle the cyclic RSI runs on) and `crsiSourceCycleLength` (the best-quality cycle of the stronger side), `hasBullishDivergence` and `hasBearishDivergence`, `dominantPeakFinder` (whether the ranking answered), `combinedScoreReasoning` (every step in words), and the four lists `toppingCycles`, `fallingCycles`, `bottomingCycles`, `risingCycles`; each cycle in them carries its length, `avgPhaseScore` and `avgPhaseStatus` (the vote's phase), `currentPhaseScore` and `currentPhaseStatus`, `strength`, `stabilityScore`, `rank`, `cycleQuality` and `contribution`. The answer also carries `breadthFactor`, which the documentation does not describe yet (0.8 in the 2007 and 2009 readings, 0.6 in 2017).

An API key is required (app.cyclesiq.com, page "API"); it is never part of the repository.

## 10. The score day by day after 19 July 2007

A question that came up: how did the score behave after the -80 of 19 July 2007, up to the all-time high of 9 October 2007? Was there an even more bearish reading on the way to the top? `walk_2007.py` asks the API for every trading day from 19 July to 31 December 2007, each on the last 1,204 closes up to that day (the window of the July reading, and the book's in-sample rule), with the default settings; `figures.py` draws the path as the figure `cs-c8_after-the-vote-2007.png`, Figure CS6 in the book. The answer is no. The key readings:

| Date | Dow | Score | Camps |
|---|---|---|---|
| 19 July 2007 | 14,000 | -80 | bearish 6.45 (4 cycles: 60, 94, 143, 168 days), bullish 0 |
| 27 July 2007 | | -80 | the last day at -80; from 30 July the bearish camp has three cycles and the bullish camp one |
| 16 August 2007 | 12,846 (the low) | -24 | bearish 11.17 (4), bullish 5.98 (3) |
| 20 August 2007 | | +30 | the first positive reading, two trading days after the low |
| 24 August 2007 | 13,379 | +86 | bullish 10.76 (5), bearish 2.24 (1) |
| September 2007 | | +57 to +73 | bullish throughout |
| 1 October 2007 | 14,088 | +76 | bullish 8.55 (3), bearish 1.17 (1) |
| 2 October 2007 | | +11 | the bullish camp dissolves |
| 9 October 2007 | 14,165 (the all-time high) | -43 | bearish 8.38 (3: 60 and 93 days topping, 54 falling), bullish 3.32 (2: 142 and 166 bottoming) |
| 16 to 18 October 2007 | | -62 | bearish 8.14 (3), bullish 1.91 (1) |
| 23 October to 8 November 2007 | | -18 to -7 | quiet |
| 26 November 2007 | 12,743 (a low) | +87 | bullish 8.94 (4), bearish 0, cyclic RSI Bear Exhaustion |
| 27 to 30 November 2007 | | +100 | bullish 9.69 (4), bearish 0, cyclic RSI Bear Exit |
| 10 December 2007 | 13,727 | | the bounce from the November low, +7.7 percent in ten trading days |
| 31 December 2007 | 13,265 | +5 | quiet |

A check with the talk's window (from 7 October 2002, growing day by day; `walk_2007.py --fixed`) gives the same picture: -80 to 27 July, +89 on 24 August, -52 on 9 October. The bullish vote of September dissolved a week earlier there (quiet from 1 October), and the late-November reading was +55 to +62 instead of +87 to +100. The two walks are in the same zone (loud bearish, quiet, loud bullish) on 96 of 115 days, with a mean difference of 22 points. The chapter uses the rolling window and says so.

## 11. The newsletter's walk-forward record (first and second passes, 8 November 2026)

*The record and the test of the six signals are told in the chapter "The morning before the move". The same section stands in that chapter's folder as `newsletter-record.md`.*

The book's answer to "does it work?" rests on this record, not on the walk-forward test of section 7. Every topping and bottoming call of Lars von Thienen's newsletter from 29 March to 8 November 2026 was published before the fact and measured afterwards on real daily closes; that is what makes it a walk-forward record. The issues belong to the newsletter's archive and the price data is licensed, so this page holds aggregates only: no issue text, no list of single calls, no price files.

**What was counted.** 59 issues. The newsletter lists only readings in the critical zone (score -60 or below, +60 or above): 1,001 readings (422 topping, 579 bottoming) on 45 assets (equity indices, sectors, ETFs and stocks, precious metals, energy, other commodities, currencies, crypto, rates and bonds). The three issues of 29 March to 1 April carry an older rating scale; their 18 readings are included with the side taken from the list they stand in. A run of consecutive issues with the same asset on the same side is one **episode**, counted once at its **first alert**: 231 episodes, 101 topping and 130 bottoming. The readings inside an episode are not independent; every listed reading is shown as a secondary view.

**Definitions.** The call price is the last daily close on or before the issue date. Horizons are 30, 60, 90 and 120 calendar days after the issue date. **At the horizon:** a topping call is right if the last close on or before that day is below the call price, a bottoming call if it is above. **Within the window:** right if any close up to that day went at least 2 percent beyond the call price in the called direction. A horizon after the last close available (6 November 2026 for most series) is open and not counted: 35 first alerts open at 30 days, 62 at 60, 95 at 90, 122 at 120. **Base rate (the chance level):** for each asset, all its trading days from 30 March 2026 with the horizon not open, the share on which the close N days later was lower, and the share on which it was higher; each decided call is compared with its own asset's share in the called direction, averaged over the group ("matched base rate"). Daily closes come from the cycles API's data route for the newsletter's own symbols; the Wilshire 5000 was taken from a complete sister series; Sunday futures bars were dropped; Bitcoin and Ethereum end on 2 November 2026.

### 11.1 At the horizon, by side (first alerts)

| Side | Horizon | episodes | decided | right | wrong | open | right % | matched base rate |
|---|---|---|---|---|---|---|---|---|
| topping | 30 d | 101 | 92 | 42 | 50 | 9 | 46% | 37% |
| topping | 60 d | 101 | 75 | 37 | 38 | 26 | 49% | 34% |
| topping | 90 d | 101 | 55 | 17 | 38 | 46 | 31% | 26% |
| topping | 120 d | 101 | 44 | 12 | 32 | 57 | 27% | 22% |
| bottoming | 30 d | 130 | 104 | 67 | 37 | 26 | 64% | 45% |
| bottoming | 60 d | 130 | 94 | 56 | 38 | 36 | 60% | 47% |
| bottoming | 90 d | 130 | 81 | 43 | 38 | 49 | 53% | 48% |
| bottoming | 120 d | 130 | 65 | 34 | 31 | 65 | 52% | 47% |
| all | 30 d | 231 | 196 | 109 | 87 | 35 | 56% | 41% |
| all | 60 d | 231 | 169 | 93 | 76 | 62 | 55% | 41% |
| all | 90 d | 231 | 136 | 60 | 76 | 95 | 44% | 39% |
| all | 120 d | 231 | 109 | 46 | 63 | 122 | 42% | 37% |

### 11.2 Within the window (a close at least 2 percent beyond the call price): right / decided, percent, base rate in brackets

| Side | 30 d | 60 d | 90 d | 120 d |
|---|---|---|---|---|
| topping | 51/92 55% (48%) | 50/75 67% (56%) | 39/55 71% (61%) | 33/44 75% (61%) |
| bottoming | 73/104 70% (59%) | 82/94 87% (74%) | 74/81 91% (81%) | 59/65 91% (84%) |
| all | 124/196 63% (54%) | 132/169 78% (66%) | 113/136 83% (73%) | 92/109 84% (75%) |

### 11.3 Excess over the matched base rate at the horizon, in percentage points, with a 90 percent interval (bootstrap over issue dates) and the number of issue dates

| Group | 30 d | 60 d | 90 d | 120 d |
|---|---|---|---|---|
| topping | +9 (-1 to +18), 38 days | +16 (+7 to +24), 29 days | +5 (-4 to +14), 22 days | +5 (-5 to +16), 17 days |
| bottoming | +19 (+11 to +28), 43 days | +13 (+2 to +23), 35 days | +5 (-5 to +15), 27 days | +6 (-2 to +14), 21 days |
| all | +14 (+7 to +21), 48 days | +14 (+8 to +20), 39 days | +5 (0 to +10), 30 days | +6 (0 to +12), 23 days |
| topping, without rates and bonds | +11 (0 to +22) | +20 (+10 to +29) | +7 (-5 to +17) | +6 (-5 to +18) |
| all, without rates and bonds | +16 (+9 to +23) | +16 (+9 to +22) | +6 (-1 to +12) | +6 (0 to +13) |

### 11.4 How far price moved (percent, decided episodes; positive in the called direction = as called)

| Side | Horizon | decided | median, called direction | mean, called direction | mean raw move | asset drift (mean raw) |
|---|---|---|---|---|---|---|
| topping | 30 d | 92 | -0.2 | -0.4 | +0.4 | +1.5 |
| topping | 60 d | 75 | -0.2 | -0.6 | +0.6 | +3.1 |
| topping | 90 d | 55 | -2.5 | -3.0 | +3.0 | +5.1 |
| topping | 120 d | 44 | -2.5 | -3.6 | +3.6 | +6.2 |
| bottoming | 30 d | 104 | +1.7 | +3.4 | +3.4 | -0.3 |
| bottoming | 60 d | 94 | +2.5 | +3.4 | +3.4 | -0.1 |
| bottoming | 90 d | 81 | +1.1 | +1.6 | +1.6 | +0.3 |
| bottoming | 120 d | 65 | +1.0 | +1.5 | +1.5 | +0.6 |

### 11.5 Breakdowns at the horizon (right / decided, percent right, matched base rate in brackets)

**Score band at the first alert**

| Topping | episodes | 30 d | 60 d | 90 d | 120 d |
|---|---|---|---|---|---|
| 60 to 79 | 52 | 18/46 39% (38%) | 17/36 47% (35%) | 8/27 30% (27%) | 6/21 29% (23%) |
| 80 to 99 | 38 | 21/35 60% (36%) | 17/28 61% (34%) | 7/20 35% (28%) | 5/16 31% (25%) |
| 100 | 9 | 3/9 33% (35%) | 2/9 22% (24%) | 0/6 0% (5%) | 0/5 0% (1%) |
| old scale | 2 | 0/2 | 1/2 | 2/2 | 1/2 |

| Bottoming | episodes | 30 d | 60 d | 90 d | 120 d |
|---|---|---|---|---|---|
| 60 to 79 | 64 | 32/53 60% (44%) | 25/46 54% (46%) | 20/40 50% (49%) | 14/29 48% (47%) |
| 80 to 99 | 49 | 20/35 57% (45%) | 17/32 53% (47%) | 13/25 52% (46%) | 9/21 43% (44%) |
| 100 | 7 | 5/6 83% (47%) | 6/6 100% (46%) | 4/6 67% (50%) | 4/5 80% (44%) |
| old scale | 10 | 10/10 100% (48%) | 8/10 80% (49%) | 6/10 60% (51%) | 7/10 70% (51%) |

**Cyclic RSI state at the first alert** ("confirming exit": a bull exit on a topping call or a bear exit on a bottoming call; one bottoming first alert with a bull exit is listed apart)

| Topping | episodes | 30 d | 60 d | 90 d | 120 d |
|---|---|---|---|---|---|
| confirming exit | 17 | 6/17 35% (37%) | 4/17 24% (30%) | 1/12 8% (16%) | 1/9 11% (9%) |
| no exit | 84 | 36/75 48% (37%) | 33/58 57% (35%) | 16/43 37% (28%) | 11/35 31% (25%) |

| Bottoming | episodes | 30 d | 60 d | 90 d | 120 d |
|---|---|---|---|---|---|
| confirming exit | 18 | 10/16 62% (44%) | 11/16 69% (45%) | 8/15 53% (48%) | 6/12 50% (41%) |
| contrary exit | 1 | 1/1 | 1/1 | 1/1 | 1/1 |
| no exit | 111 | 56/87 64% (45%) | 44/77 57% (47%) | 34/65 52% (48%) | 27/52 52% (48%) |

An exit at the first alert did not add to the hit rate; on the topping side it did worse (four of those 17 are Treasury yields).

**Asset class, both sides**

| Both sides | episodes | 30 d | 60 d | 90 d | 120 d |
|---|---|---|---|---|---|
| equity indices | 49 | 30/42 71% (46%) | 25/38 66% (47%) | 17/26 65% (46%) | 16/25 64% (44%) |
| equity sectors, ETFs, stocks | 74 | 42/58 72% (44%) | 32/56 57% (44%) | 25/48 52% (47%) | 18/36 50% (47%) |
| precious metals | 19 | 5/16 31% (34%) | 4/13 31% (36%) | 3/12 25% (34%) | 1/9 11% (16%) |
| energy | 12 | 6/11 55% (50%) | 9/10 90% (50%) | 6/10 60% (49%) | 7/8 88% (51%) |
| other commodities | 25 | 13/23 57% (46%) | 12/18 67% (40%) | 7/13 54% (30%) | 2/11 18% (22%) |
| currencies | 15 | 5/12 42% (37%) | 7/9 78% (34%) | 1/8 12% (21%) | 1/6 17% (3%) |
| crypto | 12 | 3/11 27% (49%) | 4/11 36% (50%) | 1/8 12% (53%) | 1/6 17% (64%) |
| rates and bonds | 25 | 5/23 22% (22%) | 0/14 0% (7%) | 0/11 0% (1%) | 0/8 0% (0%) |

| Topping | episodes | 30 d | 60 d | 90 d | 120 d |
|---|---|---|---|---|---|
| equity indices | 17 | 10/17 59% (38%) | 10/16 62% (37%) | 5/10 50% (25%) | 3/9 33% (19%) |
| equity sectors, ETFs, stocks | 19 | 11/17 65% (43%) | 7/16 44% (39%) | 3/12 25% (28%) | 3/9 33% (32%) |
| precious metals | 1 | 1/1 | 1/1 | 1/1 | 1/1 |
| energy | 7 | 2/6 33% (42%) | 4/5 80% (48%) | 3/5 60% (53%) | 4/5 80% (58%) |
| other commodities | 20 | 10/19 53% (44%) | 9/14 64% (34%) | 5/11 45% (22%) | 0/9 0% (8%) |
| currencies | 8 | 3/6 50% (38%) | 3/5 60% (34%) | 0/4 0% (24%) | 1/3 33% (5%) |
| crypto | 7 | 1/6 17% (39%) | 3/6 50% (47%) | 0/3 0% (40%) | 0/1 0% (23%) |
| rates and bonds | 22 | 4/20 20% (21%) | 0/12 0% (6%) | 0/9 0% (1%) | 0/7 0% (0%) |

| Bottoming | episodes | 30 d | 60 d | 90 d | 120 d |
|---|---|---|---|---|---|
| equity indices | 32 | 20/25 80% (51%) | 15/22 68% (54%) | 12/16 75% (60%) | 13/16 81% (58%) |
| equity sectors, ETFs, stocks | 55 | 31/41 76% (44%) | 25/40 62% (47%) | 22/36 61% (53%) | 15/27 56% (52%) |
| precious metals | 18 | 4/15 27% (31%) | 3/12 25% (33%) | 2/11 18% (29%) | 0/8 0% (5%) |
| energy | 5 | 4/5 80% (59%) | 5/5 100% (52%) | 3/5 60% (45%) | 3/3 100% (40%) |
| other commodities | 5 | 3/4 75% (56%) | 3/4 75% (60%) | 2/2 | 2/2 |
| currencies | 7 | 2/6 33% (35%) | 4/4 100% (34%) | 1/4 25% (18%) | 0/3 0% (0%) |
| crypto | 5 | 2/5 40% (60%) | 1/5 20% (53%) | 1/5 20% (61%) | 1/5 20% (73%) |
| rates and bonds | 3 | 1/3 | 0/2 | 0/2 | 0/1 |

Where the calls worked in this period: equity indices and sectors (bottoming above all) and energy. Where they did not: precious metals (18 of the 19 episodes were bottoming calls during a long fall) and Treasury yields (22 topping calls in a period of rising yields). Currencies (15 episodes, 8 topping calls on the US Dollar Index and 7 bottoming calls on the Euro FX futures) are too few to separate from the rest and swing from horizon to horizon.

### 11.6 Sensitivities and the secondary view (at the horizon; right / decided, percent, base rate in brackets)

| Variant | Side | 30 d | 60 d | 90 d | 120 d |
|---|---|---|---|---|---|
| call price = last close strictly before the issue date | topping | 40/92 43% (37%) | 35/75 47% (34%) | 20/55 36% (26%) | 11/44 25% (22%) |
| | bottoming | 70/104 67% (45%) | 56/94 60% (47%) | 46/81 57% (48%) | 33/65 51% (47%) |
| | all | 110/196 56% (41%) | 91/169 54% (41%) | 66/136 49% (39%) | 44/109 40% (37%) |
| without the 12 old-scale first alerts | topping | 42/90 47% (37%) | 36/73 49% (33%) | 15/53 28% (25%) | 11/42 26% (21%) |
| | bottoming | 57/94 61% (45%) | 48/84 57% (46%) | 37/71 52% (48%) | 27/55 49% (46%) |
| | all | 99/184 54% (41%) | 84/157 54% (40%) | 52/124 42% (38%) | 38/97 39% (35%) |
| without rates and bonds | topping | 38/72 53% (42%) | 37/63 59% (39%) | 17/46 37% (30%) | 12/37 32% (26%) |
| | all | 104/173 60% (44%) | 93/155 60% (44%) | 60/125 48% (42%) | 46/101 46% (40%) |
| every listed reading (1,001, not independent) | topping | 185/375 49% (38%) | 140/312 45% (31%) | 79/232 34% (25%) | 61/167 37% (25%) |
| | bottoming | 251/440 57% (42%) | 208/396 53% (43%) | 140/314 45% (45%) | 108/220 49% (44%) |
| | all | 436/815 53% (40%) | 348/708 49% (38%) | 219/546 40% (36%) | 169/387 44% (36%) |
| every listed reading, within the window (2%) | all | 528/815 65% (55%) | 525/708 74% (65%) | 437/546 80% (71%) | 328/387 85% (75%) |

The choice of call close moves the rates by zero to five points, in both directions. The old-scale calls of 29 March to 1 April (10 bottoming calls, all right at 30 days, just after the late-March lows) lift the bottoming rate at 30 days from 61 to 64 percent.

### 11.7 Caveats of the first pass

1. **Seven months, one market climate.** Over the period yields rose, precious metals fell and most equity indices rose, so the base rate is far from 50 percent and differs by asset. The matched base rate is the fair yardstick, but it uses each asset's realized drift with hindsight.
2. **The calls are not independent.** The 231 first alerts start on 57 issue dates; a day often brings a whole board of calls, and related assets move together. The bootstrap over issue dates (11.3) gives the fair uncertainty.
3. **Most long horizons are still open.** At 120 days 122 of 231 first alerts are open; the decided ones are the calls of the spring and early summer.
4. **What "right" means.** Only where price stood N days later against the call close, or whether it got 2 percent beyond within N days. Not timing, not the size of the move, not whether the reading stood down before the turn.
5. **The first alert, not the strongest reading.** Each episode is dated at its first listing; the secondary view counts every reading.

### 11.8 Second pass: a win at any time within the window

**The rule.** A topping call wins at the first close after the call that is below the call price by at least the minimum move, a bottoming call at the first close above it; minimum moves 0, 1, 2 and 5 percent. Windows: 120 and 200 calendar days after the issue date, and a cycle window of half the longest cycle in the call's camp (the cycle lengths behind the call in the issue's scan). A call is decided as soon as it wins, open while it has not won and its window has not ended (data to 6 November 2026), a loss when the window ended without a win. The base rate is the same rule applied to every trading day of the same asset from 30 March 2026 (for the cycle window from 1 July 2026), matched to each call's asset, window and minimum move. A bias to know: a recent call can only win or stay open, never lose, so the decided set leans toward wins; 11.9 repeats the count with complete windows only.

**Win rates (first alerts): wins / decided, win percent, matched base rate in brackets, gap in percentage points**

| Side | window | 0% | 1% | 2% | 5% |
|---|---|---|---|---|---|
| topping | 120 d | 93/94 99% (94%) +5 | 84/90 93% (85%) +8 | 77/88 88% (77%) +10 | 54/76 71% (56%) +15 |
| topping | 200 d | 93/93 100% (98%) +2 | 84/84 100% (96%) +4 | 77/78 99% (93%) +5 | 56/60 93% (85%) +9 |
| topping | half camp cycle | 55/55 100% (98%) +2 | 49/50 98% (95%) +3 | 47/48 98% (93%) +5 | 33/37 89% (85%) +4 |
| bottoming | 120 d | 116/117 99% (98%) +1 | 106/110 96% (94%) +2 | 99/105 94% (90%) +4 | 72/88 82% (74%) +8 |
| bottoming | 200 d | 116/116 100% (100%) +0 | 106/106 100% (99%) +1 | 99/99 100% (98%) +2 | 73/76 96% (94%) +2 |
| bottoming | half camp cycle | 54/54 100% (99%) +1 | 48/48 100% (98%) +2 | 43/43 100% (97%) +3 | 26/26 100% (90%) +10 |
| all | 120 d | 209/211 99% (96%) +3 | 190/200 95% (90%) +5 | 176/193 91% (84%) +7 | 126/164 77% (66%) +11 |
| all | 200 d | 209/209 100% (99%) +1 | 190/190 100% (98%) +2 | 176/177 99% (96%) +3 | 129/136 95% (90%) +5 |
| all | half camp cycle | 109/109 100% (99%) +1 | 97/98 99% (97%) +2 | 90/91 99% (95%) +4 | 59/63 94% (87%) +7 |

Open calls (of 231; of 130 for the cycle window): 120 days 20, 31, 38 and 67 at 0, 1, 2 and 5 percent; 200 days 22, 41, 54 and 95; cycle window 21, 32, 39 and 67. The gap for all calls with its 90 percent interval (bootstrap over issue dates): 120 days +3 (+2 to +4), +5 (+2 to +8), +7 (+3 to +11), +11 (+6 to +17); 200 days +1, +2, +3 (+2 to +5), +5 (+1 to +9); cycle window +1, +2, +4 (+2 to +6), +7 (+1 to +12). Chance alone is high under this rule: pooled over all assets and days, a lower close came within 120 days on 96 percent of days and a higher one on 99 percent; at 2 percent 87 and 93; at 5 percent 72 and 80; over 200 days even the 5 percent move came on 92 and 97 percent of days. Only the 2 and 5 percent moves over 120 days leave room to tell calls from chance. Secondary view, every listed reading: 120 days 98% (96%), 96% (90%), 92% (85%), 80% (68%) at 0, 1, 2 and 5 percent; 200 days 100% (99%), 99% (97%), 98% (96%), 94% (90%).

### 11.9 Complete windows only (no early-win lean)

Only calls, and base days, whose whole window ended by 6 November 2026: for 120 days the calls up to early July (109), for 200 days the calls up to about 20 April (37).

| Side | window | 0% | 1% | 2% | 5% |
|---|---|---|---|---|---|
| topping | 120 d | 43/44 98% (87%) +10 | 38/44 86% (73%) +13 | 33/44 75% (61%) +14 | 22/44 50% (36%) +14 |
| bottoming | 120 d | 64/65 98% (96%) +2 | 61/65 94% (90%) +4 | 59/65 91% (84%) +7 | 49/65 75% (63%) +12 |
| all | 120 d | 107/109 98% (93%) +6 | 99/109 91% (83%) +8 | 92/109 84% (75%) +10 | 71/109 65% (52%) +13 |
| all | 200 d | 37/37 100% (98%) +2 | 37/37 100% (94%) +6 | 36/37 97% (90%) +8 | 30/37 81% (67%) +14 |

The win rates are lower than in 11.8 (84 instead of 91 percent at 2 percent, 65 instead of 77 at 5), the gaps to chance the same or a little larger.

### 11.10 Score thresholds (second pass, 120-day window; wins / decided, percent, base rate in brackets, gap)

The 12 old-scale first alerts carry no score and are left out. **(a) By the first alert's score:**

| Side | level | episodes | 2% | 5% |
|---|---|---|---|---|
| topping | 60 and above | 99 | 75/86 87% (77%) +10 | 52/74 70% (55%) +15 |
| topping | 70 and above | 64 | 51/58 88% (77%) +11 | 38/51 75% (57%) +18 |
| topping | 80 and above | 47 | 37/43 86% (76%) +10 | 27/37 73% (56%) +17 |
| topping | 90 and above | 14 | 10/14 71% (73%) -1 | 5/12 42% (42%) -0 |
| topping | 100 | 9 | 5/9 56% (71%) -16 | 2/7 29% (31%) -3 |
| bottoming | 60 and above | 120 | 89/95 94% (90%) +4 | 62/78 79% (74%) +5 |
| bottoming | 70 and above | 83 | 59/63 94% (91%) +3 | 40/50 80% (75%) +5 |
| bottoming | 80 and above | 56 | 41/43 95% (91%) +4 | 28/35 80% (76%) +4 |
| bottoming | 90 and above | 15 | 13/13 100% (90%) +10 | 10/11 91% (78%) +13 |
| bottoming | 100 | 7 | 7/7 100% (86%) +14 | 5/6 83% (69%) +14 |

**(b) By the episode's peak score, the call dated at the first reading that reached the level; gap with its 90 percent interval:**

| Side | level | episodes | 2% | 5% |
|---|---|---|---|---|
| topping | 60 and above | 100 | 76/87 87% (77%) +10 (+5 to +16) | 53/75 71% (56%) +15 (+7 to +24) |
| topping | 70 and above | 79 | 63/71 89% (78%) +11 (+5 to +17) | 46/61 75% (58%) +17 (+8 to +26) |
| topping | 80 and above | 67 | 55/62 89% (78%) +11 (+4 to +18) | 41/54 76% (59%) +17 (+7 to +26) |
| topping | 90 and above | 35 | 28/32 88% (75%) +12 (+2 to +21) | 19/27 70% (54%) +16 (+4 to +29) |
| topping | 100 | 26 | 18/23 78% (80%) -1 (-15 to +11) | 13/19 68% (62%) +7 (-4 to +16) |
| bottoming | 60 and above | 124 | 93/99 94% (90%) +4 (0 to +7) | 66/82 80% (74%) +7 (0 to +12) |
| bottoming | 70 and above | 100 | 75/79 95% (89%) +6 (+2 to +9) | 52/65 80% (73%) +7 (-1 to +15) |
| bottoming | 80 and above | 83 | 61/65 94% (89%) +5 (0 to +8) | 44/54 81% (73%) +8 (0 to +15) |
| bottoming | 90 and above | 53 | 38/39 97% (87%) +11 (+6 to +16) | 29/32 91% (71%) +20 (+14 to +27) |
| bottoming | 100 | 37 | 25/26 96% (86%) +10 (+4 to +18) | 19/22 86% (72%) +15 (+5 to +23) |

What the levels show: on the topping side no threshold helps (from 60 to 90 the gap stays near +10 at 2 percent and +15 to +17 at 5 percent; the maximum reading, -100, is the weakest group, four of its nine first alerts being Treasury yields in a period of rising yields). On the bottoming side a level of 90 and above did better (38 of 39 won at 2 percent and 29 of 32 at 5 percent, gaps +11 and +20 against +4 and +7 for all bottoming calls; with complete windows only, gaps +16 and +28 on 21 calls). How firm: the +90 group is a subset of the +60 group on fewer issue dates, five levels on each side were tried, and the complete-window calls come from spring and early summer only. A hint worth re-checking when the autumn calls have run their course.

### 11.11 How long to the win, and how far against the call first (first alerts, 120-day window, medians)

| Side | min. move | wins | days to the win | base: days to the win | adverse move before the win | wins with more than 5% against first | losses: adverse move over the window |
|---|---|---|---|---|---|---|---|
| topping | 0% | 93 | 3 | 2 | 0.0% | 6% | 21.5% (1 loss) |
| topping | 1% | 84 | 7 | 5 | 0.6% | 11% | 14.2% (6) |
| topping | 2% | 77 | 12 | 9 | 1.4% | 13% | 12.0% (11) |
| topping | 5% | 54 | 28 | 21 | 1.9% | 20% | 7.3% (22) |
| bottoming | 0% | 116 | 2 | 2 | 0.0% | 8% | 11.3% (1) |
| bottoming | 1% | 106 | 5 | 5 | 0.2% | 10% | 13.5% (4) |
| bottoming | 2% | 99 | 7 | 8 | 0.5% | 12% | 11.6% (6) |
| bottoming | 5% | 72 | 13 | 21 | 0.8% | 17% | 11.3% (16) |

"Base: days to the win" is the median over all asset-days from 30 March 2026 that won under the same rule. The bottoming wins of 5 percent came faster than chance (13 against 21 days), the topping wins slower (28 against 21). Most wins came with little heat first (median adverse move below 2 percent), but one win in five or six at 5 percent first went more than 5 percent the wrong way.

### 11.12 Caveats of the second pass

1. **The rule is generous by design.** With any close beyond the level, chance alone wins 96 to 99 percent of the time within 120 days and nearly always within 200 days. Only the 2 and 5 percent moves over 120 days leave room to tell calls from chance; there the edge is +7 and +11 points for all calls (+10 and +13 with complete windows).
2. **Recent calls can only win or stay open.** The complete-window view (11.9) removes that lean; it shows lower win rates and similar gaps, but covers only the calls up to early July (120 days) or April (200 days).
3. **The cycle window covers the calls from 1 July 2026 only** (130 of 231), uses half the longest camp cycle, and is mostly still open at 5 percent.
4. The caveats of 11.7 hold here too: seven months, trending markets, calls clustered on issue days and on related assets.

### 11.13 The swing back taken out: the calls against days with a similar move behind them

A market that has run hard often swings back on its own. To see whether the calls only caught that swing, each call is compared with ordinary days of the same asset from 30 March 2026 that had a similar move behind them: the same sign of the 20-day return before the day as before the call (up before a topping call, down before a bottoming call) and the same quintile of its absolute size (quintile edges per asset), leaving out the 10 bars on each side of every call. The win rule is the second pass's 5 percent move within 120 days. Matched days per call: a median of 9 (decided view) and 5 (complete windows); calls without a match drop out.

| View | side | calls | win rate: calls | chance, matched days | chance, all days | gap to matched days (90% interval) |
|---|---|---|---|---|---|---|
| decided | topping | 73 | 53 = 73% | 62% | 56% | +11 (+1 to +22) |
| decided | bottoming | 84 | 69 = 82% | 77% | 73% | +6 (0 to +12) |
| decided | all | 157 | 122 = 78% | 70% | 65% | +8 (+2 to +14) |
| complete windows | topping | 40 | 21 = 52% | 40% | 34% | +12 (-1 to +24) |
| complete windows | bottoming | 58 | 43 = 74% | 67% | 61% | +7 (0 to +17) |
| complete windows | all | 98 | 64 = 65% | 56% | 50% | +9 (+3 to +16) |

The calls beat days with a similar move behind them, but by less than they beat all days: +8 points for all decided calls and +9 with complete windows, both intervals clear of zero. About 40 percent of the edge over all days is what the move before the call explains. (The "all days" chance here leaves out the 10 bars around each call, so it reads 65 and 50 percent where 11.8 and 11.9 print 66 and 52.)

### 11.14 The classic signals through the same test

Eight technical signals were run through the identical test on the same assets, the same months and the same price files, with standard settings fixed before the run (nothing tuned): **Bollinger Bands (20 days, 2 standard deviations)**, a close above the upper band a topping signal, below the lower band a bottoming signal, the first close outside the band after at least 5 closes inside; **RSI(14)** (Wilder's smoothing) above 70 topping, below 30 bottoming, the first close outside the range after at least 5 days inside; **the 200-day simple moving average**, the first close at or below it after at least 20 closes above as a bottoming signal (the rebound), the first close at or above it after at least 20 closes below as a topping signal; **Stochastic (14, 3, 3)**, the slow %K crossing back below 80 a topping signal, back above 20 a bottoming signal (highest and lowest close, since the files hold closes only); **RSI(2)** above 90 topping, below 10 bottoming; **MACD (12, 26, 9)**, the MACD line crossing below its signal line while above zero a topping signal, crossing above while below zero a bottoming signal; **the 20-day Donchian channel read against the trend**, a new 20-day closing high a topping signal, a new 20-day closing low a bottoming signal, not repeated within 10 bars; **the 50/200-day cross**, the death cross a topping signal, the golden cross a bottoming signal. Elliott Wave cannot be tested mechanically and was not substituted. Signals from 30 March 2026: Bollinger 320, RSI(14) 122, 200-day 52, Stochastic 616, RSI(2) 484, MACD 363, Donchian 314, 50/200 cross 34; consensus first alerts 231. The figure `cs-c9_six-signals.png` (drawn by `figures.py` in this folder) shows the first six rows of the decided view, both sides together, with one difference: its left bar for the consensus calls shows +11, the record paragraph's number (77 against 66 percent, 11.8, all decided calls), where this table gives +12, because the matched test leaves out the 10 bars around each call and the 7 calls without a similar day. The book's Figure CP8, in the chapter "The morning before the move", shows the right bars alone, the gap to similar days. RSI(2), the 20-day channel and the 50/200-day cross are the three signals the figures leave out.

**Decided view, both sides together** (win rate, chance, gaps in percentage points with their 90 percent intervals)

| Signal | n | win rate | chance, all days | gap to all days | chance, similar days | gap to similar days |
|---|---|---|---|---|---|---|
| Consensus calls (first alerts) | 157 | 78% | 65% | +12 (+6 to +20) | 70% | +8 (+2 to +14) |
| RSI(14) 70/30 | 79 | 76% | 63% | +13 (+4 to +22) | 74% | +2 (-5 to +9) |
| Stochastic (14, 3, 3) | 415 | 80% | 73% | +8 (+4 to +11) | 79% | +1 (-3 to +5) |
| RSI(2) 90/10 | 326 | 78% | 73% | +5 (+1 to +8) | 77% | +1 (-3 to +5) |
| MACD (12, 26, 9) | 274 | 75% | 69% | +6 (+2 to +10) | 74% | +1 (-3 to +5) |
| Bollinger Bands (20, 2) | 202 | 74% | 68% | +6 (0 to +11) | 76% | -2 (-8 to +5) |
| 200-day average | 26 | 81% | 76% | +5 (-5 to +14) | 83% | -3 (-10 to +3) |
| Donchian 20-day closing high/low | 213 | 77% | 76% | +1 (-4 to +6) | 81% | -4 (-9 to +2) |
| 50/200-day cross | 23 | 83% | 88% | -6 (-18 to +5) | 87% | -5 (-16 to +7) |

**Decided view, per side** ("thin": fewer than 20 decided cases)

| Signal | side | n | win rate | chance, all days | gap to all days | chance, similar days | gap to similar days |
|---|---|---|---|---|---|---|---|
| Consensus calls (first alerts) | topping | 73 | 73% | 56% | +17 (+7 to +28) | 62% | +11 (+1 to +22) |
| RSI(14) 70/30 | bottoming | 25 | 96% | 66% | +30 (+23 to +39) | 89% | +7 (+2 to +12) |
| Consensus calls (first alerts) | bottoming | 84 | 82% | 73% | +9 (+2 to +15) | 77% | +6 (0 to +12) |
| 50/200-day cross | bottoming | 10 (thin) | 90% | 85% | +5 (+2 to +8) | 86% | +4 (0 to +8) |
| Stochastic (14, 3, 3) | bottoming | 196 | 87% | 80% | +7 (+3 to +11) | 84% | +3 (-1 to +7) |
| MACD (12, 26, 9) | bottoming | 123 | 84% | 76% | +8 (+4 to +12) | 81% | +3 (-1 to +7) |
| RSI(2) 90/10 | bottoming | 140 | 86% | 80% | +6 (+2 to +10) | 84% | +2 (-4 to +7) |
| Bollinger Bands (20, 2) | bottoming | 79 | 87% | 75% | +13 (+7 to +18) | 88% | 0 (-7 to +6) |
| RSI(14) 70/30 | topping | 54 | 67% | 62% | +5 (-6 to +15) | 67% | 0 (-10 to +9) |
| 200-day average | bottoming | 17 (thin) | 88% | 78% | +10 (-3 to +23) | 88% | 0 (-9 to +7) |
| Stochastic (14, 3, 3) | topping | 219 | 74% | 66% | +8 (+3 to +14) | 74% | 0 (-6 to +5) |
| RSI(2) 90/10 | topping | 186 | 72% | 69% | +3 (-2 to +9) | 72% | 0 (-5 to +6) |
| Donchian 20-day closing high/low | bottoming | 96 | 85% | 81% | +5 (0 to +10) | 86% | 0 (-5 to +5) |
| MACD (12, 26, 9) | topping | 151 | 68% | 63% | +5 (-1 to +11) | 69% | -1 (-7 to +5) |
| Bollinger Bands (20, 2) | topping | 123 | 66% | 64% | +1 (-7 to +10) | 69% | -3 (-12 to +6) |
| Donchian 20-day closing high/low | topping | 117 | 70% | 72% | -2 (-10 to +6) | 77% | -7 (-15 to +2) |
| 200-day average | topping | 9 (thin) | 67% | 71% | -5 (-19 to +4) | 75% | -8 (-25 to 0) |
| 50/200-day cross | topping | 13 (thin) | 77% | 90% | -13 (-29 to +4) | 88% | -11 (-26 to +8) |

**Complete windows (signals whose 120 days ended by 6 November 2026), both sides together**

| Signal | n | win rate | chance, all days | gap to all days | chance, similar days | gap to similar days |
|---|---|---|---|---|---|---|
| Consensus calls (first alerts) | 98 | 65% | 50% | +15 (+9 to +22) | 56% | +9 (+3 to +16) |
| RSI(14) 70/30 | 46 | 59% | 40% | +19 (+6 to +31) | 52% | +7 (-6 to +18) |
| MACD (12, 26, 9) | 180 | 62% | 49% | +13 (+8 to +18) | 55% | +7 (+3 to +12) |
| Stochastic (14, 3, 3) | 246 | 67% | 55% | +12 (+9 to +16) | 62% | +5 (+1 to +10) |
| RSI(2) 90/10 | 196 | 65% | 57% | +8 (+4 to +13) | 62% | +3 (-2 to +9) |
| Bollinger Bands (20, 2) | 129 | 61% | 49% | +12 (+5 to +19) | 60% | +1 (-6 to +8) |
| 200-day average | 18 (thin) | 72% | 59% | +14 (0 to +26) | 71% | +1 (-7 to +7) |
| Donchian 20-day closing high/low | 137 | 65% | 60% | +5 (-1 to +11) | 68% | -3 (-10 to +3) |
| 50/200-day cross | 16 (thin) | 75% | 83% | -8 (-23 to +9) | 86% | -11 (-25 to 0) |

What the ranking shows: against all days most signals show an edge; against days with a similar move behind them the edge of every classic signal falls to within its interval of zero, while the consensus calls keep +8 (decided) and +9 (complete windows), first in both rankings. Their topping calls rank first among the topping signals in both views (+11 and +12 against similar days); their bottoming calls rank second, behind the RSI(14) oversold signal in the decided view (+7 on 25 cases) and behind MACD's bottoming crosses with complete windows (+9 on 93 cases). Read with care: seven months, one market climate, the signals fire on different days and in different numbers, standard settings, signals and calls clustered on the same days and on related assets; the intervals overlap, so this is an ordering with its uncertainty, not a proof that one method beats another.

### 11.15 The cycle-tuned RSI and the cyclic RSI through the same test

The chapters on technical analysis and the cyclic RSI say the standard settings miss a market's own rhythm, so two cycle-tuned rows were run once through the identical test. **The dominant cycle per asset:** one Cycle Scanner run per asset, fixed before the test period, on the last 1,200 daily closes ending on or before 27 March 2026 (the same series and cleaning as the test), with the scanner chapter's settings (Hodrick-Prescott detrending, cycles from 30 to 400 bars, the dominant-peak finder and the Stability Score on, the default Bartels gate); the book's rule, the rank-1 cycle unless its Stability Score is below 0.4, then the next ranked cycle that is steady. Rank 1 for 42 assets, rank 2 for two (where rank 1 was unsteady), one asset with no steady cycle (its rank 1 stands, flagged). Lengths from 73 to 355 bars, 32 of 45 at 100 or more. **Row A, the RSI at half the cycle:** Wilder's RSI with the period set to half the asset's dominant cycle (36 to 178 days), fixed bands 70 and 30, the first close outside after at least 5 days inside. **Row B, the cyclic RSI:** the API's cyclic RSI route on each asset's closes with the full dominant cycle as the length, the bands the API's own; the exit signals of the cyclic RSI chapter (after at least 5 days inside the bands the line goes above the upper band, and the first day it is back at or below it is a topping signal; the mirror below the lower band a bottoming signal). Row B gave 120 signals from 30 March 2026 (52 topping, 68 bottoming) on 44 of the 45 assets.

**Row A gave no signal at all.** In the test period no asset's RSI at half its cycle crossed 70 or 30 after five days inside; a slow RSI on fixed bands flattens out, which is the cyclic RSI chapter's own argument for adaptive bands.

| Signal | view | side | n | win rate | chance, all days | gap to all days (90% interval) | chance, similar days | gap to similar days (90% interval) |
|---|---|---|---|---|---|---|---|---|
| Consensus calls (first alerts) | decided | topping | 73 | 73% | 56% | +17 (+7 to +28) | 62% | +11 (+1 to +22) |
| Consensus calls (first alerts) | decided | bottoming | 84 | 82% | 73% | +9 (+2 to +15) | 77% | +6 (0 to +12) |
| Consensus calls (first alerts) | decided | all | 157 | 78% | 65% | +12 (+6 to +20) | 70% | +8 (+2 to +14) |
| cRSI exits (dominant cycle) | decided | topping | 43 | 74% | 59% | +15 (+5 to +26) | 71% | +3 (-9 to +16) |
| cRSI exits (dominant cycle) | decided | bottoming | 50 | 84% | 77% | +7 (-3 to +17) | 82% | +2 (-9 to +13) |
| cRSI exits (dominant cycle) | decided | all | 93 | 80% | 69% | +11 (+4 to +18) | 77% | +2 (-6 to +10) |
| RSI(14) 70/30 | decided | all | 79 | 76% | 63% | +13 (+4 to +22) | 74% | +2 (-5 to +9) |
| RSI at half the cycle (70/30) | decided | all | 0 | no signal | | | | |
| Consensus calls (first alerts) | complete windows | topping | 40 | 52% | 34% | +18 (+8 to +28) | 40% | +12 (-1 to +24) |
| Consensus calls (first alerts) | complete windows | bottoming | 58 | 74% | 61% | +13 (+4 to +22) | 67% | +7 (0 to +17) |
| Consensus calls (first alerts) | complete windows | all | 98 | 65% | 50% | +15 (+9 to +22) | 56% | +9 (+3 to +16) |
| cRSI exits (dominant cycle) | complete windows | topping | 23 | 52% | 29% | +23 (+11 to +36) | 35% | +17 (+5 to +30) |
| cRSI exits (dominant cycle) | complete windows | bottoming | 34 | 82% | 72% | +10 (-4 to +23) | 75% | +7 (-9 to +21) |
| cRSI exits (dominant cycle) | complete windows | all | 57 | 70% | 55% | +15 (+5 to +24) | 59% | +11 (0 to +21) |
| RSI(14) 70/30 | complete windows | all | 46 | 59% | 40% | +19 (+6 to +31) | 52% | +7 (-6 to +18) |
| RSI at half the cycle (70/30) | complete windows | all | 0 | no signal | | | | |

Five cRSI signals in the decided view and seven with complete windows had no similar day and drop out. What changes: the cyclic RSI exits tuned to the dominant cycle behave like the classic signals in the decided view (+11 against all days, +2 against similar days, the place of RSI(14), the Stochastic and MACD); with complete windows they come close to the consensus calls (+11, 0 to +21, against similar days on 57 signals, next to the consensus's +9, +3 to +16, on 98), and the cRSI topping exits do best of all topping rows there (+17 on 23 signals). The interval of the cRSI row touches zero; that of the consensus row does not. The consensus calls remain the only row whose gap to similar days clears zero in both views. The cyclic RSI is one input of the consensus score (its momentum layer), so the two rows are not independent methods. Read with care: seven months, one fixed scan per asset, signals clustered on the same days and on related assets, small complete-window samples.

The chapter "The morning before the move" quotes from this record: 56 against 41 percent after 30 days and 55 against 41 after 60 (11.1, all calls), bottoming 64 against 45 and topping 46 against 37 after 30 days (11.1), and 77 percent of the calls decided so far with a 5 percent move in the called direction within 120 days against 66 for an ordinary day (11.8, all calls; with complete windows only, 11.9, it is 71 of 109 calls, 65 percent against 52, a gap of 13 points).
