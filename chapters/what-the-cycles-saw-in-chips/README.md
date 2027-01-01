# Scripts of "What the cycles saw in chips"

The numbers behind the chapter. Nothing here computes a cycle, a score or a phase: the readings are the newsletter's, published before the fact, and every number of the check is an answer of the cycles API. The scripts fetch closes, send them to the API, save the answers and print them side by side.

| File | What it does |
|---|---|
| `cyclesiq.py` | The small client the other scripts share: the key from the environment variable `CYCLESIQ_API_KEY`, sent in the `X-API-Key` header and never written anywhere; GET and POST; the saved closes. Standard library only. |
| `fetch_closes.py` | Downloads the daily closes of the chip index (PHLX Semiconductor) through the data route of the cycles API into `data/SOX.csv`. The market's id comes from the environment variable `CYCLESIQ_MARKET_SOX`. |
| `chips_consensus.py` | Asks the consensus route for the score of the chip index at every close from 1 December 2025 on, each time on the last 1,200 closes (the book's window) or, with `--bars 1150`, on the last 1,150 (the window of the API's score route, on which the newsletter's published readings come back exactly). Saves the score, the stage of the cyclic RSI and the cycles of the four states into `data/`. |
| `chips_cycles.py` | Asks the Cycle Explorer for the cycle in each of four bands of length as of 39 days between April and November 2026 and prints, per day, the length and the dates the API gives for the last and the next top and low. |
| `chips_series.py` | Fetches the series the figures draw: single cycles with their projection from the Cycle Explorer (the three ranked cycles as of 8 June 2026; the 80-day cycle as of a day shortly after each turn of the index), and the cyclic RSI with its bands. Saved in `data/chips_series.json`. |
| `chips_composite.py` | Asks the composite route for the sum of the five cycles of the bearish camp as of 8 June 2026 (the lengths from the saved consensus answers, the same 1,150 closes, 160 bars ahead) and saves the answer with its turning points. The newsletter's chart of that day drew the same line. |
| `figures.py` | Draws the four figures into `../figures/print/` at book size (5.4 inches wide, 300 dpi, fonts at printed size, color on white): `fig-chips-01_year.png`, 5.4 inches high (the year, the two windows, the score, and the number of cycles in the bullish and in the bearish camp of the vote), `fig-chips-02_three-tops.png`, 5.0 inches (three cycles as of 8 June 2026, each drawn to its next low only), `fig-chips-03_composite.png`, 5.0 inches (the composite of the five cycles as of 8 June 2026, as the issue of that day drew it), `fig-chips-04_eighty-days.png`, 5.0 inches (the 80-day cycle, measured again after each turn and carried to the next turn only). The price lines run to 24 December 2026. The time axis runs in trading days. Nothing is computed. |
| `theme.py`, `fonts/` | The print theme (white paper, dark ink) and IBM Plex Sans with its license (`OFL.txt`), shared with the other chapters. |
| `method-and-numbers.md` | The companion page: every close and reading checked, the two windows compared, condition and trigger at the ceiling, the cycles through the year, the limits of the record. |
| `data/` | The fetched closes and the saved answers (licensed market data, not in the repository; the scripts recreate them). |

Before the first run, set two environment variables: `CYCLESIQ_API_KEY`, your key for the cycles API, and `CYCLESIQ_MARKET_SOX`, the id of the chip index in your account's market data. The search route of the API finds that id; market data is a feature of its own. Without market data, save your own daily closes as `data/SOX.csv` (a header line, then one line per day: the date as YYYY-MM-DD, a comma, the close) and leave out `fetch_closes.py`; the other scripts read that file.

Run, from this folder:

```
python fetch_closes.py
python chips_consensus.py --bars 1150
python chips_consensus.py
python chips_cycles.py --bars 1150
python chips_cycles.py
python chips_series.py
python chips_composite.py
python figures.py
```

Tested with Python 3.13, matplotlib 3.10, on Windows (28 November 2026; run again on 25 December 2026 for the record to 24 December).
