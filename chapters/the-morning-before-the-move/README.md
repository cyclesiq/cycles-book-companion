# Scripts of "The morning before the move"

The figures of the chapter and the numbers behind it. Nothing here computes a cycle, a score or a reading: the readings are the newsletter's, published before the fact, and the scripts only fetch closes and draw them with the readings marked.

No price data is in this repository. `fetch_closes.py` makes the files in `data/` on your computer, or you save your own closes there. The WTI series is a download from FRED that you save yourself (see `data/` below).

| File | What it does |
|---|---|
| `fetch_closes.py` | Downloads the daily closes of the silver futures (the continuous contract), the Euro FX futures (the continuous contract) and the S&P 500 Financials sector index through the data route of the cycles API into `data/`. Standard library only. Each market is asked for by its id in your account's market data: set the environment variables `CYCLESIQ_MARKET_SILVER`, `CYCLESIQ_MARKET_EURO` and `CYCLESIQ_MARKET_FINANCIALS` to those ids. The search route of the API finds an id, and market data is a feature of its own. Without it, save your own daily closes as `data/SILVER-FUT.csv`, `data/EURO-FUT.csv` and `data/SP500-40.csv` (two columns: date, close). The key comes from the environment variable `CYCLESIQ_API_KEY`, sent in the `X-API-Key` header, never written anywhere. |
| `figures.py` | Draws the eight figures into `../figures/print/` (a folder beside this one, made if it is missing) at book size (the text width of 5.4 inches, 300 dpi, fonts at printed size; color, checked in grayscale). `fig-cip-01_oil-forecast.png` 5.0 inches (WTI crude, the scan of 24 November 2025, its three dates and the market's turns, the cycle below). `fig-cip-02_oil-readings.png` 5.0 inches (the newsletter's readings on oil in 2026, and the headlines of the spring on the cycle). `fig-cip-03_silver.png` 3.2 inches (silver futures, November 2025 to September 2026, with the marks of the author's own picture: the fall, the bowl of the floor with the three readings under it, the rise). `fig-cip-04_financials.png` 3.2 inches (the S&P 500 Financials, September 2025 to November 2026, with his marks: floor, rise, ceiling, fall, and the two windows in which the sector was on the newsletter's lists). `fig-cip-05_euro.png` 3.2 inches (the Euro FX futures, August to October 2026). `fig-cip-06_seventy-seven.png` 3.2 inches (164 squares, 126 filled: the move of 5 percent within 120 days). `fig-cip-07_first-count.png` 3.2 inches (where price stood 30 and 60 days after a reading, against any day; paired bars on an axis from zero). `fig-cip-08_six-signals.png` 3.2 inches (what each of six signals saw beyond the stretch). The same run writes three variants of the chart of the first count into `../figures/proposals/` (A paired bars, B dot plot, C squares); the book prints A. The readings are typed in from the published posts as dated marks, each on the last close the reading knew; the numbers of figures 6 to 8 stand in the functions; no cycle and no score is computed here. |
| `silver_consensus.py` | Asks the API's consensus route for the score on the silver futures at every close in a date range (the last 1,200 closes each time) and saves the answers in `data/silver_consensus.json`; the table is on the companion page. It sends the closes in the request body, so it needs the key and `data/SILVER-FUT.csv` but no market id. No figure needs it. |
| `theme.py` | The print theme (white paper, dark ink), shared with the other chapters. |
| `newsletter-record.md` | The numbers behind the newsletter's record and the test of the six signals (aggregates only). The same text stands as section 11 on the companion page of the chapter "The Cycle Consensus Score". |
| `method-and-numbers.md` | Every reading per case with its issue date and the close it means, the price checks and the posts. |
| `fonts/` | IBM Plex Sans for the figures, with its license (`OFL.txt`). |
| `data/` | Not in the repository. The fetched closes are licensed market data; `fetch_closes.py` makes them. WTI crude is FRED's public series DCOILWTICO: download it as a CSV file from fred.stlouisfed.org and save it as `data/DCOILWTICO.csv` (the two oil figures need it). |

Run, from this folder:

```
python fetch_closes.py
python silver_consensus.py 2026-06-01 2026-09-10
python figures.py
```

Tested with Python 3.13, matplotlib 3.10, on Windows (19 November 2026).
