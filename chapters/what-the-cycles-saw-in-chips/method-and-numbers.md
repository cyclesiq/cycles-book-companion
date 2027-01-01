# What the cycles saw in chips: method and numbers

The companion page of the chapter. It holds what the chapter's text does not print: how each number was checked, the readings day by day, the cycles behind them, and where the record is weaker than the story. Checked on 23 November 2026 against the cycles API, on closes through 20 November 2026. Updated on 28 November 2026 (closes through 27 November, section 11) and on 25 December 2026 (closes through 24 December, sections 12 and 13).

Nothing in this folder computes a cycle, a score or a phase. Every such number is an answer of the cycles API; the scripts fetch closes, send them, save the answers and print them side by side.

## 1. The data

- **Series:** the chip index (PHLX Semiconductor), daily closes through the data route of the cycles API. 6,762 closes from 3 January 2000 to 20 November 2026 (`fetch_closes.py`). It is the series the newsletter's daily scan runs on.
- **The closes of the chronology agree** with the newsletter's archive to the cent: every one of the 24 closes of its price table was compared.

| Day (2026) | Close | Against |
|---|---|---|
| 30 March | 7,142.33 | the low of the spring |
| 7 May | 11,160.99 | first article with the index on the ceiling side |
| 12 May | 11,717.26 | |
| 3 June | 13,916.96 | a first peak |
| 5 June | 12,220.76 | 12.2% below 3 June, in two sessions |
| 8 June | 12,906.69 | the day of the article and the show |
| 16 June | 13,294.22 | last close before the article of 17 June |
| **22 June** | **14,634.72** | **the all-time high**: 104.9% above 30 March (57 sessions), 31.1% above 7 May (30 sessions), 13.4% above 8 June (9 sessions), 10.1% above 16 June (3 sessions), 5.2% above 3 June |
| 23 June | 13,482.51 | 7.9% lower on the day |
| 30 June | 14,246.96 | the highest close after the high |
| 16 July | 11,867.50 | 18.9% below the high |
| 29 July | 10,447.49 | 28.6% below the high (26 sessions) |
| 14 September | 11,131.28 | the low between July and October |
| 6 October | 13,217.82 | the lower high: 26.5% above 29 July, 18.7% above 14 September (16 sessions), 9.7% below 22 June |
| 16 October | 11,137.29 | 11.4% below 9 October, five sessions |
| 4 November | 10,268.65 | data of the first floor reading |
| 5 November | 9,011.14 | 12.2% lower on the day |
| 13 November | 10,146.32 | data of the reading of 14 November |
| 20 November | 8,408.59 | 10.7% lower on the day, 17.1% in the week, 18.1% below 4 November, 36.4% below 6 October, 42.5% below 22 June, 24.7% below 7 May; the last lower close was on 7 April (8,003.87) |

## 2. The window of the score: 1,150 closes

The newsletter's daily scan asks the score route of the cycles API for a symbol (`GET /api/CycleConsensus/score/{symbol}`). That route answers with `barsAnalyzed: 1150`: it runs on the last 1,150 closes. The book's own number for a window is 1,200.

Both were run for every trading day from 1 December 2025 to 20 November 2026 (`chips_consensus.py`, with and without `--bars 1150`; the consensus route `POST /api/CycleConsensus/calculate` with the default settings, the cyclic RSI included).

- **On 1,150 closes every published reading of the chip index comes back exactly**: score, stage of the cyclic RSI, number of cycles and their lengths (the table in section 3). The settings the newsletter's script names (Bartels gate 10, lengths 15 to 400) are the defaults; passing them changes nothing.
- **On 1,200 closes the picture is the same and some days differ.** The ceiling stretch runs from 4 May to 15 July instead of 1 May to 16 July, with the same maximum days (12 to 15 May, 5 to 10 June) and the same −80 on the day of the high. The floor stretch of November starts on the same day, 4 November, with the same +100 on 11 to 13 November and +87 on 20 November. The days that differ: 7 May (−66 instead of −93, both in the zone), 16 July (−14 instead of −80), 14 September (−2 instead of +78), and the make-up of the floor of November (section 5).
- **For the chapter:** it tells the published readings, which are the public record. Its figures draw the score on 1,150 closes, the window that returns them. Where the text says something about the cycles behind a reading, it is said only where both windows agree.

The stretches the score spent in the zone (60 or beyond), December 2025 to 20 November 2026:

| On 1,150 closes | On 1,200 closes | What price did |
|---|---|---|
| ceiling, 13 January to 18 March (with a gap of three sessions), maximum −100 | ceiling, 16 January to 6 March, maximum −100 | a high on 25 February (8,472.50), 9.4% above 13 January; then 15.7% lower to the low of 30 March. Recalculated; whether the newsletter printed it was not checked. |
| floor, 2 to 8 April, +66 | floor, single days, +62 to +63 | the low of 30 March lay three sessions back |
| **ceiling, 1 May to 16 July, 52 sessions**, maximum −100 | **ceiling, 4 May to 15 July, 50 sessions** | the all-time high of 22 June on the 35th session |
| floor, 17 to 20 August (+68) and 3 to 16 September (up to +99) | floor, 27 August to 11 September (up to +88) | the low of 14 September, then 18.7% higher in 16 sessions |
| none at the lower high of 6 October (−57, −58) | none (+8 to +11) | the high of 6 October is in neither |
| **floor, from 4 November**, +100 on 11 to 13 November, +87 on 20 November | the same | open on 20 November |

There was no floor reading at the low of 29 July (−33 on 1,150 closes, −23 on 1,200).

## 3. The published readings, checked

Each row: the article, the close its scan knew, what the article printed, and what the API returns today for that close on 1,150 closes. Cycle lengths in days.

| Article (2026) | Data of | Printed | The API today (1,150 closes) | On 1,200 closes |
|---|---|---|---|---|
| 7 May | 7 May | −93, bull fatigue, 4 cycles, "79-day dominant cycle" | −93, bull fatigue; 79, 66, 58 (three; the fourth is not returned today) | −66, bull fatigue; 79, 66 |
| 13 May | 12 May | −100, bull exit, 4 cycles | −100, bull exit; 79, 66, 120, 58 | −100, bull exit; 79, 66, 58 |
| 15 May | 15 May | −100, bull exit, 4 cycles | −100, bull exit; 79, 119, 182, 66 | −100, bull exit; 79, 120, 66 |
| 20 May | 19 May | −80, neutral, 5 cycles | −80, neutral; 79, 119, 183, 66, 58 | the same |
| 8 June | 5 or 8 June | −100, bull exit, 5 cycles (30, 67, 79, 120, 184 on the chart) | 5 June: −100, bull exit; 120, 184, 79, 67. 8 June: −100; 30, 120, 184, 79, 67 | the same, 121 for 120 |
| 17 June | 16 June | −80, neutral, 3 cycles | −80, neutral; 185, 79, 68 | −80, neutral; 121, 184, 80, 67 |
| 26 June | 25 June | −80, neutral, 4 cycles | −80, neutral; 121, 185, 80, 68 | −80; 121, 185, 80 |
| 17 July | 16 July | −80, neutral, 4 cycles | −80, neutral; 185, 80, 121, 85 | −14 |
| 23 July | 22 July | −11 (out of the table) | −12 | +4 |
| 6 September | 4 September | +89, bear fatigue, 2 cycles | +89, bear fatigue; 120, 81 | +67 |
| 9 and 12 September | 8 and 11 September | +99, bear exit, 3 cycles (35, 81, 119) | +99, bear exit; 120 or 119, 35, 81 | +88, bear exit |
| 16 September | 15 September | +85, bear exhaustion | +85, bear exhaustion | −1 |
| 10 October | 9 October | −57, bull exit (below the table's line) | −57, bull exit; 81, 87, 262 against 119 | +8 |
| 5 November | 4 November | +84, bear exhaustion, 3 cycles | +84, bear exhaustion; 79, 35, 122, with 257 still falling | +87; 80, 35, 121 |
| 8 November | 6 November | +87, bear exhaustion, 4 cycles | +87; 79, 40, 35, 122 | +87 |
| 11 November | 10 November | +93, bear fatigue, 4 cycles | +93, bear fatigue | +93 |
| 14 November | 13 November | +100, bear exit, 5 cycles (35, 40, 79, 123, 255) | +100, bear exit; 79, 255, 35, 40, 123 | +100, bear exit; 80, 35, 40 |
| 19 November | 18 November | +61, neutral, 3 cycles | +61, neutral | +54 |
| 22 November | 20 November | +87, bear exhaustion, 4 cycles (40, 79, 197, 254), three at their lows | +87, bear exhaustion; 79, 254, 197 bottoming, 40 rising | +87, bear exhaustion; 80 bottoming, 40 and 121 rising |

One difference of a single cycle on 7 May (the article counted four, the route returns three today, with the same score and stage). Everything else agrees.

**The first day.** On 1,150 closes the score first stood in the zone at the close of 1 May (−100, bull exit). The newsletter had no article between 1 May (data of 30 April, −45) and 7 May, so 7 May is the first day the reading was public. On 27 April the show had named "early May" for the opening of the window on the Nasdaq.

## 4. Condition and trigger at the ceiling

The stage of the cyclic RSI, day by day, as the score route reports it (both windows agree here):

- 4 to 11 May: above the upper band (bull exhaustion, one day bull fatigue). **12 to 15 May: back inside the band (bull exit), score −100.** The index closed at 11,717.26 on 12 May; the high came 24.9% higher, 27 sessions later.
- 18 May to 2 June: inside the band, no stage, score −80.
- 3 and 4 June: above the band again (13,916.96 on 3 June). **5 June: back inside, score −100**, on a day the index lost 10.3% (12.2% in two sessions). 8 to 10 June: the same stage, confirmed.
- 11 June to 16 July: no stage, score −80. **The cyclic RSI never reached its band again.** On 22 June, the day of the all-time high, the line stood at about 62 against an upper band at about 75 (the route `POST /api/DSP/CRSI`; with the length the score uses, 39, the line is 62.5 and the band 75.2; with the full length of 79 days, as the route is documented, 63.3 and 68.2). Price made a higher high than on 3 June, by 5.2%; the cyclic RSI made a lower one.

So the trigger came twice, on 12 May and on 5 June, both before the high. The final high came without one.

**At the floor.** As the score route reports it: below the lower band from 3 to 10 November (bear exhaustion, bear fatigue), back inside on 11 to 13 November (bear exit, +100), below again on 20 November (bear exhaustion). With the full length of 79 days passed to the cyclic RSI route, the line stays below its lower band on every day from 28 October to 20 November and there is no bear exit at all. The two differ because the score passes half the dominant cycle to the cyclic RSI; the published stage is the score's.

## 5. The cycles: two questions

`chips_cycles.py` asks the Cycle Explorer for the cycle it finds in each of four bands of length (74 to 90, 112 to 128, 176 to 200 and 245 to 270 days) as of every Friday from 24 April to 20 November 2026 and on the key days, 39 days in all, on both windows. Per cycle the API gives the length, the state of the phase and the bars to the last and the next top and low; the script turns the bars into dates on the index's trading calendar. An asterisk in its output marks a date beyond the saved closes.

### The 80-day cycle is one cycle through the whole year

Its length stayed between 79 and 81 days in all 39 scans, on both windows. Its turns stayed where they were, and the next turn was named ahead each time:

| Scanned on | What the API gave for the 80-day cycle | What price did |
|---|---|---|
| 24 April | last low 30 March | the low of the spring, 30 March |
| 7 to 15 May | next top 18 May | the index ran on |
| 22 May to 26 June | last top 19 May to 1 June (it moves later by some days from scan to scan) | the all-time high came on 22 June, three to five weeks after this cycle's top |
| 5 June | next low 22 July | |
| 22 June | next low 28 July | |
| 26 June to 10 July | next low 29 July | **the low of 29 July** |
| 29 July | next top 22 September | |
| 14 September | next top 30 September or 1 October, next low 25 to 27 November | |
| 2 October | next top 2 to 5 October | **the lower high of 6 October** |
| 6 October | next low 27 November to 1 December | |
| 30 October | next low 17 November | |
| 13 November | at its low: last low 13 November (1,150), next low 16 November (1,200) | |
| 20 November | last low 16 or 17 November | the lowest close so far, 20 November |

Four of the five turns of the index in 2026 lie within days of this cycle's turns: the low of 30 March, the low of 29 July, the lower high of 6 October, and the low of November, which is open. The fifth, the high of 22 June, came three to five weeks after the cycle's top. Along its halves price went with it each time: 30 March to 29 May, up 79.6%; 29 May to 29 July, down 18.6% (after the run to the high); 29 July to 2 October, up 25.7%; 2 October to 17 November, down 26.6%.

The projections of the next turn moved by up to two weeks before the turn came: the top named on 29 July for 22 September came on 6 October, and the low named on 6 October for the end of November was placed at 16 or 17 November by the scans of November. That is the rule of the book at work: only the next turn, and measured again before it.

It is the cycle the newsletter named: "on a 79-day dominant cycle" (7 May), and the cycle length 79 in the table of 22 November.

### The 120-day cycle is one cycle too, and it is not at a low in November

Its length stayed between 119 and 124 days from May to November.

- Its top: named on 15 May for 4 or 5 June and on 5 and 8 June for 9 or 10 June; placed at 15 to 17 June by the scans of late June and July. The all-time high was on 22 June.
- Its low: named in June for 3 to 10 September; placed at 31 August to 2 September by the scans of September. The low of that stretch was on 14 September.
- **As of 14 September it had just made its low and pointed up, with its next top between 24 and 27 November** and its next low in the middle of February 2027.
- On 20 November it is in its rise (last low placed between 14 and 23 September, next top in the middle of December). The score counts a rising cycle on the floor side, so it stands in the bullish camp of November, but it is not one of the cycles at their lows.

### The other two bands

- **About 185 days:** 182 to 187 days from May to October, its top placed between 3 and 22 June, its low between 6 and 22 October. On 1,150 closes the scans of 4 November find a cycle of 197 or 198 days in its place, with a low on 5 to 9 November; on 1,200 closes the length stays at 181 or 182 with the low in October. Not the same cycle in the strict sense on the newsletter's window.
- **About 255 to 270 days:** weak until June (the band's edge of 270 days, a small amplitude), in the bearish camp as a falling cycle of 257 to 267 days from August, its top placed in July. On 20 November the API calls it approaching its bottom, with the low at the turn of the year.

### Answer to the first question: the chip index as of 14 September 2026

On the show of 14 September the two cycles of 80 and 119 days were shown on a basket of 24 AI stocks: "a double top. One, two", then "their both next upcoming lows into late November". The chip index, scanned as of the same day, had both lengths (81 and 119 days on 1,150 closes, in the bullish camp, score +78; 80 and 122 on 1,200 closes).

- **Its 80-day cycle said the same as the basket's:** a top around 30 September or 1 October (the lower high came on 6 October) and the next low between 25 and 27 November (the scans of November placed it at 16 or 17 November; the lowest close so far is 20 November).
- **Its 120-day cycle did not.** It had made its low two weeks before and pointed to a top in late November.

So the sentence of the show holds for the chip index in its 80-day cycle and not in its 120-day cycle. The chapter quotes it as said on the basket and says what the chip index's own 80-day cycle showed on the same day; it does not say that the chip index showed the same picture in both cycles.

### Answer to the second question: the cycles of June and of November

- The ceiling of June rested on the 80-day cycle (past its top of late May, falling), the 120-day cycle and the 185-day cycle (both at their tops, placed between 3 and 17 June), with a 67-day cycle and for some days a 30-day cycle. The tops lay within about four weeks; the price high came at the end of them.
- After the top the same three cycles reached their lows one after the other: the 80-day cycle at the end of July, the 120-day cycle at the start of September, the 185-day cycle in October. At the first two the index made the low of its stretch, on 29 July and on 14 September. At the third it did not: in the middle of October the index was falling (16 October, 11,137.29, after 11.4% in five sessions) and went lower.
- The floor of November rests on the 80-day cycle at its low, the 40-day cycle (half its length), and the long cycles (197 and 254 days on 1,150 closes), with the 120-day cycle in its rise.
- **So one cycle is the same at both ends, the 80-day cycle,** in length and in phase. The 120-day cycle is the same cycle too, but in November it is rising and near its next top. "The same lengths at both ends", as the newsletter put it, is true; "the same cycles at their tops in June and at their lows in November" is true of the 80-day cycle alone.

### The floor of November on the two windows

| | 1,150 closes | 1,200 closes |
|---|---|---|
| 4 November | +84; 79, 35, 122 on the floor side, 257 falling | +87; 80, 35, 121, none falling |
| 13 November | +100; 79, 255, 35, 40, 123, none falling | +100; 80, 35, 40 |
| 20 November | +87; 79, 254, 197 bottoming, 40 rising | +87; 80 bottoming, 40 and 121 rising |

On both windows no cycle behind the score points down on 13 and on 20 November. "Three of four cycles at their lows at once", and the weekly study's "never before in 99 weeks", belong to the window of 1,150 closes; on 1,200 closes it is one cycle at its low and two in their rise. The chapter says what both windows show.

## 6. The limits of the record, with the numbers

1. **Between the opening of the window and the high: 31.1%.** From the close of 7 May the index rose another 31.1% in 30 sessions. The trigger of 12 May came 24.9% below the high, the trigger of 5 June 19.8% below it. The first peak of 3 June, two sessions before that trigger, lay 5.2% below the high.
2. **The October high was in no window.** The score stood at −57 and −58 with a bull exit from 8 to 13 October on 1,150 closes, short of the line of 60, and near zero on 1,200 closes. The 80-day cycle had its top there (2 to 5 October).
3. **The floor readings of November came early.** From the close of 4 November (10,268.65) to 20 November the index lost 18.1%. The reading of +100 with a bear exit stood on 11 to 13 November; the week after it the index lost 17.1%.
4. **The show's sentence on late November was said on the AI basket,** and holds for the chip index in one of the two cycles (section 5).
5. **An earlier ceiling stretch in the same year,** January to March, was followed by a high six weeks after it opened and a fall of 15.7%. It is here for completeness; the chapter does not tell it.

**The floor side in September 2026.** On 1,150 closes the score stood at or above +60 on four days from 17 to 20 August (up to +68) and on nine trading days from 3 to 16 September (up to +99). The lowest close of August and September is that of 14 September, 11,131.28, inside the second stretch. From there the index rose 18.7 percent to its lower high of 6 October, 13,217.82. The fall to the lowest close of 20 November began after that high, with the score between about -60 and +25 through October. The chapter tells this because the blue block of September in Figure SX1 is easily read as a floor reading that failed.

## 7. Files

| File | What it does |
|---|---|
| `cyclesiq.py` | the small client: the key from the environment, GET and POST, the saved closes |
| `fetch_closes.py` | the chip index's closes through the data route, into `data/SOX.csv` |
| `chips_consensus.py` | the score on every trading day, on 1,200 closes or with `--bars 1150` on the score route's window, into `data/chips_consensus.json` and `data/chips_consensus_1150.json` |
| `chips_cycles.py` | the Cycle Explorer on four bands of length as of 39 days, on both windows, into `data/chips_cycles.json` and `data/chips_cycles_1150.json` |
| `chips_series.py` | the series of the figures: single cycles with their projection (Cycle Explorer, 1,200 closes) and the cyclic RSI with its bands (1,150 closes, the length the score passes), into `data/chips_series.json` |
| `chips_composite.py` | the composite of the five cycles of the bearish camp as of 8 June 2026 (composite route, 1,150 closes, 160 bars ahead), into `data/chips_composite.json` |
| `figures.py` | the four figures of the chapter, at book size |
| `data/` | fetched closes and saved answers; licensed market data, not in the repository |

## 8. What the figures show, in numbers

- **SX2, the scan of 8 June 2026 (1,200 closes):** the 79-day cycle, last top 26 May, next low 22 July; the 121-day cycle, next top 10 June, next low 8 September; the 184-day cycle, last top 4 June, next low 15 October. Ranks 1, 3 and 2 on 1,200 closes (1, 2 and 3 on 1,150); the 67-day and the 30-day cycle of the vote carried no Rank on that day.
- **SX1, the cycles per camp (1,150 closes, the vote of the score):** the bullish camp (bottoming and rising cycles) is empty on every trading day from 1 May to 16 July 2026, while the bearish camp (topping and falling) holds three to five cycles (two on one day, 22 June). In November the bullish camp holds three cycles on 4 November, four from 5 November and five from 12 to 16 November; the bearish camp holds one cycle until 11 November, none from 12 to 16 November, one on 17 and 18 November and none on 19 and 20 November. On 1,200 closes the bullish camp is empty from 4 May to 15 July.
- **SX3, the composite of 8 June 2026 (1,150 closes, the five cycles of the bearish camp: 30, 67, 79, 120 and 184 days; the average phase, as the applications draw it):** the composite's last top before the scan on 27 May; ahead of the scan a low on 3 August, a top on 28 August, a low on 26 October, then a rise into December (4 December a small top, 30 December the next). Its proportions are those of the newsletter's published chart of that day (the low of March, the peak, the two lows and the rise into December stand at the same heights in both).
- **SX4, the 80-day cycle after each turn (1,200 closes):** scan of 7 April: next low 8 April, next top 4 June. Scan of 26 June: last top 1 June, next low 29 July. Scan of 31 July: last low 28 July, next top 23 September. Scan of 14 September: next top 30 September, next low 25 November. Scan of 9 October: last top 2 October, next low 27 November. Scan of 20 November: last low 17 November.
- **The close-up of the ceiling with the cyclic RSI (not a figure of the printed chapter; its numbers stay here and in section 4):** above its upper band until 11 May and on 3 and 4 June; back inside on 12 May and on 5 June; 62.5 against a band at 75.2 on 22 June.

Sources of the record that are not in this repository: the newsletter's archive, the posts on research.marketzeitgeist.com, and the captions of five episodes of Cycles TV on YouTube.

## 9. The red line: what June and September said about November (28 November 2026)

The chapter says that the low of November was expected. What that rests on:

- **The chart of 8 June 2026,** published in the open post of that day and seen there: the composite of the five cycles (30, 67, 79, 120 and 184 days), drawn forward into 2027. From its peak at the right edge of the data it falls to a first low in the summer (about the end of July), rises into the early autumn and falls to a deeper low late in the autumn (about the turn from October to November), then rises into the end of the year. The index made its low of the summer on 29 July, a lower high on 6 October and its lowest close so far on 20 November. **In the chapter it is Figure SX3,** printed as far as the issue drew it, because that is what the issue showed in June, before the fact. It is drawn by script from the composite route: lows on 3 August and 26 October. Against the market: the low of the summer on 29 July, three trading days before the line's; the lowest close on 20 November, 19 trading days after the line's deeper low. The text says both and gives the four weeks as the reason for the book's rule (the next turn only; cycles drift).
- **The 80-day cycle, measured again (section 5 and section 8):** scan of 29 July, next low 17 November; 31 July, 18 November; 14 September, 25 November; 9 October, 27 November; 30 October, 17 November. So from the end of July on every scan placed that low between 17 and 27 November on 1,200 closes (up to 1 December on 1,150 closes).
- **The show of 14 September 2026,** said on the basket of 24 AI stocks: the cycles of 80 and 119 days "synchronize their both next upcoming lows into late November" (22:47); the 41-week cycle of the basket "is now turning down anyhow into December" (29:54); "a synchronization of the daily as also the weekly lows into end of the year" (30:48). On the chip index itself the 80-day cycle agreed that day; its 120-day cycle did not (section 5).
- **November:** the bullish camp held three cycles on 4 November, four from 5 November and five from 12 to 16 November (section 8).

## 10. The press of May and June 2026 (for the opening and for "What the headlines said")

Read on 28 November 2026, each page fetched and its headline, author and date taken from the page:

- CNBC, 1 May 2026, Kai Nicol-Schwarz: "The Tech Download: Chip stocks surge in 'historic' month as investors' AI buildout concerns ease". The PHLX Semiconductor index rose about 35 percent in April (the saved closes: 35.4 percent from 31 March to 29 April).
- CNBC, 6 May 2026, Tobias Burns: "The incredible chip sector rally is leaving behind its most notable stock. What's wrong with Nvidia?" The raised spending plans for 2026 in a Bank of America tally: Alphabet 185, Amazon 200, Meta 135 and Microsoft 190 billion dollars, together 710 billion; Evercore and Bank of America put 2027 above 1 trillion dollars.
- CNBC, 30 June 2026, Tobias Burns and Fred Imbert: "Chip stocks close out their best first-half and quarter on record. What investors should do now", with the sentence of a CLSA analyst, "It is too early to be fearful."
- CNBC, 30 June 2026, Kif Leswing: "Record chip rally adds $2 trillion in combined value to Micron, Intel and AMD in second quarter" (not cited in the chapter).
- Not readable from here and not used: Bloomberg, 31 May 2026 ("AI-Fueled Chipmaker Surge Lifts Sector to Top of S&P 500 Performance") and Bloomberg, 30 June 2026 ("Chip Stocks Put Up Their Best Quarter Ever With Some Wild Swings").

## 11. The record to 27 November 2026 (for the end of "The floor window")

Fetched on 28 November 2026; no close up to 20 November changed against the first snapshot.

| Day | Close | Change | Score (1,150 closes) | Cyclic RSI stage of the score |
|---|---|---|---|---|
| 20 November | 8,408.59 | -10.7 % on the day; -42.5 % from the high of 22 June | +87 | Bear Exhaustion |
| 23 November | 9,588.05 | +14.0 % on the day | +93 | Bear Fatigue |
| 24 November | 8,832.50 | -7.9 % | +93 | Bear Fatigue |
| 25 November | 8,774.86 | -0.7 % | +93 | Bear Fatigue |
| 27 November | 9,186.71 | +4.7 %; +9.3 % from 20 November; -37.2 % from the high | +100 | Bear Exit |

- 26 November: no session (Thanksgiving).
- **The gain of 23 November** is the largest of the index on one day since 9 April 2025 (+18.7 %) and the fourth largest in the saved closes since 2000. The losses of 5 November (-12.2 %) and 20 November (-10.7 %) are the second and the fifth largest on one day in the same closes.
- **The low of early November** is the close of 5 November, 9,011.14. The issue of 22 November named a close back above it as the first step to watch for. Closes above it: 23 November and 27 November; below it: 24 and 25 November.
- **The cyclic RSI.** With the length the score passes (40, half of the 80-day cycle) it stands inside its band again from 25 November (38.1 against 38.0) and clearly on 27 November (40.5 against 38.0); the score's stage is Bear Exit on 27 November. With the full length of the cycle (80) it is still below its band on 27 November (42.5 against 44.8). This is the same question as at the ceiling (section 4). An earlier Bear Exit of the score, on 11 to 13 November, was followed by a loss of 17.1 percent to 20 November. For these reasons the chapter tells the answer of price in price alone and does not name the trigger at the floor.
- **The bullish camp** holds four cycles on every day from 19 to 27 November (79 or 80, 197, 254 and 40 days); the bearish camp is empty.
- **Nvidia** (closes through the data route of the cycles API): 125.53 on 20 November, 165.05 on 23 November (+31.5 %), 150.49 on 27 November (+19.9 % from 20 November). The newsletter's issue of 26 November 2026, "Nvidia answers first", gives the same 31.5 percent and calls it the stock's largest gain on one day in more than four years of data (that last statement is the issue's and was not checked here).

## 12. The record to 24 December 2026 (the final update of "The floor window")

Fetched on 25 December 2026: 6,785 closes to 24 December 2026, 23 sessions since 20 November. No close up to 27 November changed against the snapshot of 28 November. Two tests were read on these closes: no close below the close of 20 November (8,408.59), and the last close above the close of 27 November (9,186.71). Both hold.

| Day | Close | Change on the day | Against the close of 20 November | Score (both windows) |
|---|---|---|---|---|
| 27 November | 9,186.71 | +4.7 % | +9.3 % | +100, Bear Exit |
| 30 November | 9,438.71 | +2.7 % | +12.3 % | +100, Bear Exit |
| 1 December | 9,883.19 | +4.7 % | +17.5 % | +100, Bear Exit |
| 2 December | 9,626.80 | -2.6 % | +14.5 % | +80, neutral |
| 3 December | 10,002.29 | +3.9 % | +19.0 % | +80, neutral |
| 4 December | 9,362.48 | -6.4 % | +11.3 % | +80, neutral |
| 7 December | 8,991.85 | -4.0 % | +6.9 % | +80, neutral |
| 8 December | 8,933.82 | -0.6 % | +6.2 % | +80, neutral |
| 9 December | 9,228.14 | +3.3 % | +9.7 % | +80, neutral |
| 10 December | 8,794.95 | -4.7 % | +4.6 % | +80, neutral |
| 11 December | 9,167.84 | +4.2 % | +9.0 % | +80, neutral |
| 14 December | 8,886.08 | -3.1 % | +5.7 % | +80, neutral |
| 15 December | 8,840.19 | -0.5 % | +5.1 % | +80, neutral |
| 16 December | 9,369.93 | +6.0 % | +11.4 % | +80, neutral |
| 17 December | 10,180.03 | +8.6 % | +21.1 % | +80, neutral |
| 18 December | 10,194.41 | +0.1 % | +21.2 % | +80, neutral |
| 21 December | 10,125.62 | -0.7 % | +20.4 % | +80, neutral |
| 22 December | 9,662.63 | -4.6 % | +14.9 % | +80, neutral |
| 23 December | 9,831.27 | +1.7 % | +16.9 % | +80, neutral |
| 24 December | 9,743.25 | -0.9 % | +15.9 % | +80, neutral |

- **The low held.** The lowest close since 20 November is 8,774.86 on 25 November (+4.4 %). The two lows of December are 8,794.95 on 10 December (+4.6 %) and 8,840.19 on 15 December (+5.1 %); the chapter says "about 5 percent above the close of 20 November". The highest close since the low is 10,194.41 on 18 December (+21.2 %). The last close, 9,743.25, is 15.9 percent above the low, 6.1 percent above the close of 27 November and 33.4 percent below the high of 22 June.
- **The low of early November (9,011.14)** was not a level that held: the index closed below it on 24 and 25 November and again on 7, 8, 10, 14 and 15 December, and above it on every day since 16 December. The chapter tells the close of 27 November back above it as the first step and the two falls of December as tests; it does not print the level.
- **The score** stands at +100 with a Bear Exit from 27 November to 1 December and at +80 with a neutral cyclic RSI on every day from 2 to 24 December, on 1,150 and on 1,200 closes alike. +80 is the full vote of the cycles without the points of the cyclic RSI, so the floor window is still open on the day the chapter closes. The bearish camp is empty on every day from 24 November to 24 December on both windows (on 1,200 closes one cycle of 121 days stood in it on 23 November; on 1,150 closes it is empty from 19 November).
- **The cyclic RSI with the full length of the cycle (80), the same on both windows:** below its band until 1 December; inside from 2 to 7 December; below again from 8 to 15 December (43.7 against 43.9 on 15 December); inside from 16 December to the last close (47.8 against 43.9). With the length the score passes (40) it is inside its band on every day from 25 November. So the trigger in the book's sense, the cyclic RSI back inside its band, came on 2 December, was lost in the first fall of December and came again on 16 December, the day before the gain of 8.6 percent. The chapter tells the answer of price in price alone and does not name the trigger at the floor, as at the ceiling (section 4).
- **The cycles as of 24 December (Cycle Explorer, the same answer on 1,150 and on 1,200 closes for the first and the third):** the 80-day cycle is 81 days long, in its rising half, its last low on 25 November, three trading days after the lowest close; a cycle of about 200 days has its last low on 18 or 19 November. As of 27 November the 80-day cycle's last low was 18 November, as of 11 December 23 November. Its length stays in the range of 79 to 81 days. The chapter prints the low of 25 November and no date ahead of the record.
- **The newsletter in December** (the newsletter's archive; checked facts only): the issue of 18 December 2026, "Global Cycles Watch: Tuesday's low, Thursday's rally", carries the sentence the chapter quotes, "The chips show how wide such a window can be.", and gives the close of 17 December as 21 percent above the close of 20 November, which is the number above. The post was for paying readers when it went out.
- **The figures** were drawn again on these closes: SX1 runs to 24 December with the floor window shaded to the right edge; the price lines of SX3 and SX4 run to 24 December. No cycle, no composite and no mark changed.

## 13. The show passages against the audio (25 December 2026)

The quotations from the three shows were first set from YouTube's automatic captions. On 25 December 2026 the audio of the three episodes was transcribed again with a local speech-to-text model (large-v3-turbo) and each passage compared. The caption times are the starts of caption blocks of about a minute; the times below are those of the sentence in the audio.

| Show | In the audio at | The sentence as heard | Result |
|---|---|---|---|
| 27 April 2026 | 26:46 | "cycles very often or more often synchronize their changes in trend at major bottoms so it's easier to spot cycle bottoms by the use of cycles than to spot cycle tops because at tops they are not synchronizing their timing at the exact point in time like cycles more often do at market bottoms" | as printed; the quotation ends after "point in time" |
| 8 June 2026 | 12:45 | "as always this is just a condition this is not a trigger this is not a signal cycles just show us a possible condition" | as printed |
| 8 June 2026 | 21:45 | "we have a clear alignment on the cycle phase topping just right now in the time frame of june" | as printed |
| 8 June 2026 | 27:11 | "so we have five cycles which is forming the sharp composite peak here" | **one word corrected:** the captions had "chart composite peak"; the audio says "sharp" (the passage transcribed seven times, alone and in context, each time "sharp") |
| 8 June 2026 | 27:31 | "so this is when you have that cluster of cycles forming a top at the same point in time" | as printed |
| 14 September 2026 | 23:17 | "the most important cycles ... which is just the 119 and the 80 days cycle" | the two lengths as printed |
| 14 September 2026 | 23:26 | "those two cycles yeah indicate here what i would call a double top yeah one two and then they synchronize their synchronize their both next upcoming lows into late november" | as printed, with two repairs that were there before: the filler "yeah" and the repeated "synchronize" are out |
| 14 September 2026 | 30:10 | "so that long-term cycle is now turning down anyhow into december" | "into December" as printed |

The basket of 24 stocks is said at 3:30 and 7:44 of the show of 14 September. The numbers in the text point to the start of each passage: 26:40 (27 April), 26:42 and 12:35 (8 June; the semiconductors begin at 26:42), 23:17 (14 September). A model's transcript is a second reading and not an ear; the author's own listening at these times stays the last word.
