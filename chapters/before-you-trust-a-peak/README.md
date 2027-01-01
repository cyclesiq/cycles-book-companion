# "Before you trust a peak": the method page and the fetch scripts

The numbers behind the chapter, and the two scripts that fetch the closes they were computed on. Python only.

## What is here, and what is not

The six figures of the chapter (T1 to T6) cannot be redrawn from this repository. Their scripts compute the Bartels test and the detrending themselves, a measure of the book itself, and the engine's own code is not here. The test is written out step by step in `method-and-numbers.md`, with every number behind the text and the figures. Where that page says "this script", it means the chapter's own test script.

| File | What it does |
|---|---|
| `method-and-numbers.md` | the test step by step and every number behind the chapter |
| `fetch_yahoo.py` | downloads the daily closes of the S&P 500 from Yahoo Finance into `data/GSPC.csv` |
| `fetch_nvda.py` | downloads the daily closes of Nvidia through the data route of the cycles API into `data/NVDA.csv` |
| `theme.py` | the print colours, the book canvas and the font sizes of the figures |
| `fonts/` | IBM Plex Sans 400 and 600 with its SIL Open Font License (`OFL.txt`) |

## Run it

```
python -m pip install yfinance
python fetch_yahoo.py    # downloads data/GSPC.csv from Yahoo Finance (the S&P 500 is not redistributed, see below)
python fetch_nvda.py     # downloads data/NVDA.csv through the cycles API (needs an API key, see below)
```

All paths are relative to this folder, so you can run from anywhere. The `data/` folder is not in this repository; the two scripts create it. `fetch_yahoo.py` was tested with Python 3.13.7 and yfinance 1.8.0 on 15 Nov 2026. The book's figures were drawn with Python 3.13.7, numpy 2.4.3 and matplotlib 3.10.8 (6 Nov 2026; T1 to T3 again on 15 Nov 2026).

## Sizes

Every figure is drawn at the size it prints (the book's rule): the canvas is 5.4 inches wide, the text width of the page, at 300 dpi, with the fonts at their printed size (`theme.py`: labels, tick labels and annotations 8.5 pt, nothing below 7.5 pt, titles 10 pt), so nothing is scaled at layout. The heights: T1 5.4 in (the series above, the dial and its key below), T2 5.4 (two walks by two), T3 6.6 (the two dials one below the other at the full text width, a full page), T4 5.0 (a chart with the cycle panel below; the projection is drawn only as far as the third turn the chapter calls, the book's rule), T5 and T6 5.4 (two dials by two). The figures are in color and were checked once in grayscale; the colors differ in lightness, so they read either way. One convention holds in every figure: there is one ring, dotted, the reach of chance (why no ring stands at the scanner's line of 50 or at 70 is told in `method-and-numbers.md`). Under the two dials of T3 the verdicts read "stays on the list" and "filtered out", and T5 names a verdict for gasoline only ("pinned"). The three S&P 500 figures are drawn on the scan of 22 November 2022, 1,200 closes. The reading key in figure T1 says what that window shows: pieces 13, 14 and 15 crest in their first ten days and point the same way, and the arrows of pieces 13 and 14 share one label because they lie on each other. T1's upper panel has a fixed range from -17.5 to 13.5 percent, so that the legend stands below the series. In T2 the two S&P 500 walks are drawn at a closer view than the made-up one, and the number 7 stands at the longest arrow. In T3 a piece far bigger than all others is a hollow dot on the rim with its size beside it. T4 carries a zigzag line that joins the closes at the cycle's turns.

## The figures of the chapter

None of the scripts that draw them is in this repository (see above).

| Figure | File | What it shows |
|---|---|---|
| T1 | fig-test-01_one-repetition-one-arrow.png | the last three pieces of the S&P 500 at 80 days, each with its fitted wave, and the three arrows on the dial |
| T2 | fig-test-02_the-walk.png | the walk of arrows, two by two: a made-up cycle under noise, the S&P 500 at 80 days, the S&P 500 at 100 days, and how to read the walk |
| T3 | fig-test-03_the-dial.png | the Bartels dial for the same two S&P 500 cycles, one below the other |
| T4 | fig-test-04_walk-forward-nvda.png | Nvidia: the 1,200-close window to the scan date of 3 December 2024, the 80-day cycle projected from its last three repetitions as far as the third turn, the three turns after, a zigzag line from the last high before the scan through these turns, and the news of that winter; the x axis counts trading days |
| T5 | fig-test-05_four-markets-dial.png | four markets on the calendar dial, two by two; the yearly arrows come from the book's seasonality analysis (FRED data of 27 September 2026) |
| T6 | fig-test-06_sell-in-may-dial.png | the NASDAQ's yearly cycle in three periods, two by two with a reading key; the same yearly arrows |

The dial figures are two dials by two, never three or four in a row, so that each dial prints large enough on the book's page.

## Data

`data/GSPC.csv` holds the daily closes of the S&P 500 from Yahoo Finance (`^GSPC`, the closes as quoted). `fetch_yahoo.py` makes it; the book's snapshot was fetched on 15 November 2026. The in-sample window of the chapter is the running example of the book's Detect section: the 1,200 closes from 20 February 2018 to 22 November 2022, the window the Cycle Scanner saw on its scan of 22 November 2022. On the scan day the file's close is 4,003.58.

The S&P 500 belongs to S&P Dow Jones Indices LLC. The companion repository therefore carries the fetch script and not the CSV; each reader downloads the data for themselves.

`data/NVDA.csv` is the daily close of Nvidia's US listing from the data route of the cycles API. `fetch_nvda.py` makes it; the book's snapshot is of 5 November 2026, closes from January 2000 to 4 November 2026, adjusted for the stock splits. The walk-forward of figure T4 uses the 1,200 closes to 3 December 2024, the scan date (three repetitions of the longest cycle the scan looks for, the book's in-sample rule), and holds the projection against the eleven months after. `fetch_nvda.py` needs an API key in the environment variable `CYCLESIQ_API_KEY` (sent in the header `X-API-Key`, never written to disk). The data route needs market data in your account, which is a feature of its own.

## Method in short

Log closes minus a centred moving average twice the cycle long (reflected at the ends). Pieces one cycle long, the last piece ending on the last bar. One sine wave of the cycle length fitted to each piece by its two harmonic coefficients, on a common clock that starts at 0 in every piece; amplitude = the length of the arrow, the crest's position within the piece = its direction. The arrows head to tail; the reach of chance = the square root of the sum of the squared amplitudes; k = the distance reached divided by that reach; the chance of an accident = exp(-k²). On the Cycle Scanner's screen the same result is a score from 0 to 100, roughly 100 minus that chance in percent; the book reads it as a filter up front (below about 50 a cycle is filtered out, above 70 strong statistical backing) and sets no bar. Details and every number in `method-and-numbers.md`.

The numbers are the chapter's own test script's, not the Cycle Scanner's: the scanner detrends its own way and reports its result as a score from 0 to 100 (a high score means strong statistical backing). On the same window it gives the 80-day cycle 91.9.

## The cycles API

For your own markets you need no script of this chapter: the Cycle Scanner route of the cycles API returns, for every cycle it finds, its Bartels value, its rank and its stability in one call, on your data. The reference of the API in this repository (`api-reference/`) lists the fields and where each one is explained.
