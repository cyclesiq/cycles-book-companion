# The morning before the move: the readings and the numbers behind the chapter

The companion page of the chapter "The morning before the move". The chapter tells four markets from Lars von Thienen's newsletter as stories; this page holds every reading behind them with its date and the close it means, the price checks, and the posts. Nothing here is computed from the book's methods: the readings are the newsletter's, the closes are the market's.

## How to read the dates

The newsletter goes out in the morning, before the US session, and reads the close of the previous trading day. An issue of Thursday, 3 September 2026 therefore reads the close of Wednesday, 2 September; a weekend issue reads Friday's close. The newsletter's own check-backs measure a call from that close ("the alert close"). One exception in the chapter: the Financials' floor call of 8 June is measured, as the newsletter itself did, from the close of 8 June (862.94), the day the issue went out. The figures put every mark of a reading on the last close the reading knew, the close before its issue went out, so that no reading looks later than it was. The chapter's percentages count from the close of the day the issue went out, the first close a reader could act on.

Each reading in the lists: the Cycle Consensus Score (from -100 to +100), the cyclic RSI state (Bull or Bear Exhaustion, Fatigue, Exit, or neutral) and the number of cycles in the vote. The newsletter lists a market only at 60 or beyond (a score of +60 or above on the bottoming list, -60 or below on the topping list); a market that is not listed had a reading inside that range. The issues of 29 and 31 March and 1 April used an older rating on another scale; the chapter quotes no number for them.

## Oil, spring 2026

The scan: WTI crude, the last 2,000 daily closes to 24 November 2025 (FRED, DCOILWTICO), the 157-day cycle with its phase from the last three repetitions, projected: low 12 December 2025, high 8 April 2026, low 31 July 2026. The turns the market made: 16 December 2025 (55.44), 7 April 2026 (114.58), and a trough a month wide with its lowest close on 6 July (69.60) and a second low on 5 August (76.78).

The newsletter's readings on Oil Futures (the newsletter's dominant cycle on the futures is 173 days; the chapter does not name it):

| Issue | Reading | WTI close the issue read (FRED) |
|---|---|---|
| 29 Mar, 31 Mar, 1 Apr | at the top of the topping list (the older rating); the alert in place since Thursday, 26 March (close 96.18) | 101.26 (27 Mar), 104.69 (30 Mar), 102.86 (31 Mar) |
| 2 Apr | -87, Bull Exhaustion, 4 cycles | 101.90 |
| 3 Apr | -87, Bull Exhaustion, 4 cycles | 113.23 |
| 8 Apr | -100, Bull Exit, 3 cycles (the maximum) | 114.58 (7 Apr, the high); 8 Apr closed at 96.17 |
| 10 Apr | -100, Bull Exit, 3 cycles | 99.62 |
| 16 Apr, 18 Apr | -80, neutral, 3 cycles | 93.04, 85.91 (17 Apr) |
| 24 Apr to 28 Apr | -71 to -80, neutral, 2 cycles | |
| 17 Jul | +80, neutral, 2 cycles (the bottoming list; carried to 6 September, +67 to +80) | 80.03 |

The ceasefire was announced at about 6:30 pm ET on Tuesday, 7 April 2026; WTI closed at 96.17 on 8 April, 16 percent below the high of the day before. From the first alert (the close of 26 March, 96.18) to the high: +19 percent; from the close of 1 April (101.90) to the high: +12 percent.

## Silver, August 2026

The newsletter scans the silver futures (the continuous contract, ticker SI=F); the closes here are that series, fetched through the data route of the cycles API. The live show of 24 August 2026 named "about 62.1" for the floor call of 5 August and "about 69.5" for the high: the futures closed at 62.10 on 5 August and at 69.47 on 21 August, so the show's prices are the closes of the days the issues went out, and the chapter and its figure follow that convention. Spot silver (XAGUSD) ran about two dollars below the futures that month.

| Issue | Reading | Futures close on the issue day |
|---|---|---|
| 26 Jun | +71, Bear Exhaustion, 4 cycles | 59.22 |
| 1 Jul | +72, Bear Fatigue, 4 cycles | 60.08 |
| 4 Jul (Saturday) | +79, Bear Exit, 4 cycles | 62.81 (3 Jul) |
| (off the list; the low 55.90 on 16 Jul, 11.0 percent below 62.81) | | |
| 1 Aug (Saturday) | +87, Bear Exhaustion, 5 cycles | 57.59 (31 Jul) |
| 5 Aug | +93, Bear Fatigue, 4 cycles (the floor call in the chapter) | 62.10 |
| 9 Aug (Sunday) | +100, Bear Exit, 5 cycles (the confirmation) | 63.33 (7 Aug; the post says up 3.4 percent on the day, close to close it is 3.1 percent, and the text says "more than 3 percent") |
| 12 Aug | +100, Bear Exit, 5 cycles | 65.56 (11 Aug closed at 64.77, down 0.5 percent) |
| 15 Aug (Saturday) | +80, neutral, 4 cycles | 64.99 (14 Aug) |
| 20 Aug, 22 Aug | +80, neutral, 4 cycles | 68.03, 69.47 (21 Aug, the high of the move: +11.9 percent from 62.10, +9.7 percent from 63.33) |
| (off the list from 26 Aug) | | |
| 10 Oct (Saturday) | +93, Bear Fatigue, 3 cycles | 60.67 (9 Oct) |
| 14 Oct to 31 Oct | +72 to +93, Bear Exhaustion or Fatigue | 49.10 on 30 Oct, the lowest close of the year to date |

The spring high: 115.08 on 26 January 2026; the low of 16 July, 55.90, was 51 percent below it. The chapter tells the floor call of 5 August, the confirmation of 9 August and the high of 21 August; the readings of 1, 12 and 15 August and of late June stand here.

### The score after the high, recomputed

The newsletter lists a market only at 60 or beyond, so the days between and after its readings are in no issue. `silver_consensus.py` asks the API's consensus route for the score at every close from 1 June to 10 September 2026, each time on the last 1,200 closes of the futures (the book's window, the API's default settings, the cyclic RSI included). The route reproduces the newsletter's readings on the days it printed them (+86.7 with a Bear Exhaustion on the close of 31 July, the 1 August issue; +93.3 with a Bear Fatigue on 4 August, the 5 August issue; +100 with a Bear Exit on 7 August, the 9 August issue; +80 and neutral from 13 August), which says the settings are the newsletter's. What it adds:

| Close of | Score | Bullish camp | Bearish camp | cRSI |
|---|---|---|---|---|
| 1 to 4 Jun | -5 to -51 | | | Bear Exhaustion or Fatigue (the futures 68 to 70) |
| 5 to 11 Jun | -73.3 | | | Bear Exhaustion (a topping reading the newsletter's issues of that week did not list; the futures 66 to 68, then down to 56 by 16 Jul) |
| 15 to 19 Jun | +37 to +75 | | | Bear Fatigue, then Bear Exit |
| 22 Jun to 1 Jul | +56 to +76 | 1.3 to 1.5 | 0 | neutral, then Bear Exhaustion and Fatigue (the issues of 26 Jun and 1 Jul: +71, +72) |
| 2 to 6 Jul | +83 to +86 | 1.3 | 0 | Bear Exit (the issue of 4 Jul: +79) |
| 7 to 30 Jul | +54 to +59 | 1.2 to 2.6 | 0 | neutral (below the zone; silver not listed) |
| 31 Jul | +86.7 | 14.1 | 0 | Bear Exhaustion |
| 3 to 6 Aug | +93.3 | 10.6 to 17.7 | 0 | Bear Fatigue |
| 7 to 12 Aug | +100 | 12.1 to 27.9 | 0 | Bear Exit |
| 13 to 21 Aug | +80 | 12.0 to 31.8 | 0 | neutral |
| 24 Aug (the first close after the high of 21 Aug) | +27.8 | 15.0 | 8.4 | neutral |
| 25 Aug to 18 Sep | +20 to +41 | | a bearish camp of 2 to 18 throughout | neutral |

The chapter tells the bottom only: the early readings of late June, the floor call, the confirmation and the 12 percent move. The rest stands here. The score never crossed to the topping side in August; it lost its bullish majority on the first close after the high, when a bearish camp formed for the first time since July, and it stayed in the quiet zone through September. The issue of 26 August, the first after that close, no longer listed silver. The larger trend was down (115.08 on 26 January to 55.90 on 16 July 2026), the August rise a counter-move inside it, and the quiet reading came as that trend resumed (49.10 on 30 October).

## The S&P 500 Financials, June to October 2026

Closes: the S&P 500 Financials sector index, through the data route of the cycles API. The series repeats 935.77 on 17, 20, 21 and 22 July (a gap in the data); the chapter quotes no close for the 23 July issue.

| Issue | Reading | Close the issue read |
|---|---|---|
| 29 Mar | on the bottoming list (older rating), Bear Exhaustion, 4 cycles | 796.34 (27 Mar, the low of the year) |
| 16 Apr to 20 May | +61 to +80, neutral, 3 to 5 cycles | |
| 8 Jun | +80, neutral, 3 cycles | 867.91 (5 Jun); the newsletter measures from the close of 8 Jun, 862.94 |
| 17 Jun | +73, Bull Exhaustion, 3 cycles | 885.40 |
| (off the list) | | 934.13 on 6 Jul (+8.2 percent from 862.94); 967.90 on 13 Aug (+12.2 percent) |
| 23 Jul | -75, Bull Exit, 3 cycles | (data gap, about 936) |
| 25 Jul | -75, Bull Exit, 3 cycles | 936.97 |
| 1 Aug | -68, Bull Fatigue, 3 cycles | 946.79 (31 Jul) |
| 20 Aug | -100, Bull Exit, 3 cycles | 954.86 (19 Aug); 20 Aug closed at 945.56, 21 Aug at 955.09 (+1.0 percent) |
| 22 Aug | -80, neutral, 4 cycles | 955.09 (21 Aug) |
| 26 Aug | -80, neutral, 4 cycles | 968.66 (25 Aug) |
| 29 Aug | -93, Bull Fatigue, 4 cycles | 965.19 (28 Aug) |
| 3 Sep | -100, Bull Exit, 3 cycles | 957.29 (2 Sep); 3 Sep closed at 972.16, the highest close of the year to the end of October |
| 6 Sep, 9 Sep | -80, neutral, 3 cycles | 964.77 (4 Sep), 950.98 (8 Sep, down 1.4 percent on the day) |
| (off the list) | | 888.55 on 30 Sep: -7.2 percent from 957.29, -8.6 percent from 972.16 |
| 10 Oct | +68, Bear Exit, 4 cycles | 910.52 (9 Oct) |
| 14 Oct | +68, Bear Exit, 4 cycles | 906.40 |
| | | 983.56 on 4 Nov, a new high (+8.0 percent from 910.52) |

## The euro, September to October 2026

The newsletter scans the Euro FX futures (the continuous contract, ticker 6E=F); the closes here are that series, fetched through the data route of the cycles API. The spot rate (EURUSD) runs a few pips from it.

| Issue | Reading | Futures close on the issue day |
|---|---|---|
| 9 Sep (Wednesday) | +80, neutral, 3 cycles (the alert) | 1.1631 |
| 12, 16, 19, 24 Sep | +80, neutral | 1.1596 (11 Sep), 1.1532 (16 Sep), 1.1453 (18 Sep), 1.1385 (24 Sep; the author's note of that day, in German: "Euro-Boden +80 seit 09.09. ohne Trigger", the euro floor at +80 since 9 September without a trigger) |
| 26 Sep (Saturday) | +87, Bear Exhaustion | 1.1409 (25 Sep) |
| 30 Sep | +86, Bear Exhaustion | 1.1341 |
| 7 Oct | +77, Bear Fatigue (the last reading in the zone) | 1.1204 (-3.7 percent from the alert) |
| (off the list; the 11 Oct post: "left without paying") | | 1.1143 on 27 Oct (-4.2 percent); no close above 1.1631 after 9 Sep (the nearest 1.1614 on 10 Sep) |

The bullish camp consisted of Rising cycles only (cycles past their troughs by their average phase); the cyclic RSI never reached a Bear Exit. A second euro episode began on 14 Oct (+80 on three Bottoming cycles) and was still open at the archive's end; the chapter does not tell it.

## The newsletter's record and the six signals

The numbers behind the chapter's sections "The whole record" and "Cycles against the indicators" are on a page of their own, `newsletter-record.md` in this folder (the same text stands as section 11 on the companion page of the chapter "The Cycle Consensus Score"). Figures CP6, CP7 and CP8 are drawn by `figures.py` from the numbers that stand in its functions; no data file is needed.

## The posts

All on research.marketzeitgeist.com (the newsletter "Global Dominant Cycle Watch" in April 2026, "Global Cycles Watch" from the summer). The four oil posts of 1, 2, 3 and 8 April are free in full. The posts behind silver, the Financials and the euro are listed in the chapter's References; the issues of 12 August (silver) and 20 August (the Financials) have no English post and are not cited; their readings stand in the tables above.

## Scripts

- `fetch_closes.py`: the daily closes of the silver futures, the Euro FX futures and the S&P 500 Financials through the data route of the cycles API, saved in `data/` (licensed market data, not in the repository). Each market is asked for by its id in your account's market data; the README says how to set the three ids, and how to use your own closes.
- `figures.py`: the eight figures, with the readings typed in as dated marks (the oil forecast figure draws the projected 157-day wave as a cosine through the three projected dates; no cycle is computed).
- `silver_consensus.py`: the consensus score on the silver futures, day by day, through the API's consensus route (the table above).

## The numbers that are not in the printed chapter

The chapter tells each market as a story and keeps a date or a price only where the story needs it. These numbers are not in the printed chapter. They stand here for a reader who wants to check:

- **Oil.** The live readings before the scan: the show of 17 November 2025 (a 121-day cycle on the oil futures at 60 dollars) and of 8 December 2025 (three weekly cycles of the oil to gold ratio, 396, 234 and 140 weeks). The scan of 24 November 2025 was made for the book on the closes to that day and was not published at the time. First alert on the close of 26 March 2026, 96.18; from there to the high of 7 April, 114.58, plus 19 percent; from the close of 1 April, 101.90, plus 12 percent. 8 April closed at 96.17, 16 percent lower; 17 April at 85.91, 25 percent below the high. The lowest close of the decline 69.60 on 6 July, nineteen trading days before the projected date; from there a bounce of 34 percent before the second low of 5 August at 76.78.
- **Silver.** 115.08 on 26 January 2026; 88.89 on 13 May; the low 55.90 on 16 July, 51.4 percent below the first and 37.1 percent below the second. The first week on the bottoming list: 26 June +71, 1 July +72, 4 July +79; from the first settled close after it (61.92 on 6 July) to the low, 9.7 percent. The score on the day of the low, recomputed: +59. 1 August +87; 5 August +93 at 62.10; 9 August +100 with a Bear Exit (63.33 on 7 August, 3.1 percent up on the day, the post says 3.4); 69.47 on 21 August, 24.3 percent above the low, 11.9 percent above the close of 5 August and 6.7 percent above the first close after the issue of 9 August; 69.43 on 27 August, 67.94 on 9 September, 60.10 on 30 September. The recomputed score fell from +80 to +28 on 24 August.
- **The Financials.** The high of 6 January 2026, 937.48; the low of 27 March, 796.34 (minus 15.1 percent); the high of 3 September, 972.16 (plus 22.1 percent from the low); the low of 30 September, 888.55 (minus 8.6 percent); 983.56 on 4 November. On the bottoming list: 29 March (the older rating), 16 April to 20 May (+61 to +80), 8 June (+80, at 862.94; 8.2 percent higher four weeks later) and 17 June. On the topping list: 23 and 25 July (-75, Bull Exit; 928.94 on 23 July, 4.7 percent under the later high), 1 August (-68), 20 August (-100), 22 and 26 August (-80), 29 August (-93), 3 September (-100, computed on 957.29), 6 and 9 September (-80). 8 September: minus 1.4 percent, the first close under 957. The newsletter's own count from 957: 7.2 percent. On the bottoming list again on 10 and 14 October (+68, Bear Exit).
- **The euro.** 1.1631 on 9 September 2026; +80 in five issues, +87 on 26 September with a Bear Exhaustion, +86 on 30 September, +77 on 7 October (1.1204, minus 3.7 percent); 1.1143 on 27 October (minus 4.2 percent).
- **The record.** After 30 days price stood on the side of the reading in 56 percent of the cases, against 41 percent on any day; after 60 days 55 against 41; the bottoming list 64 against 45 and the topping list 46 against 37 after 30 days (Figure CP7, paired bars on an axis from zero). The move of 5 percent within 120 days: 126 of 164 decided readings, 77 percent (Figure CP6); an ordinary day of the same markets 66 percent. Against an ordinary day the six signals of Figure CP8 stood at +11 (consensus score), +13 (RSI), +8 (Stochastic), +6 (MACD), +6 (Bollinger Bands) and +5 (200-day average) percentage points; against days with the same run behind them at +8, +2, +1, +1, -2 and -3, which is what the figure shows. All of it is in `newsletter-record.md`.
