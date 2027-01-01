# Companion material: The Cycle Consensus Score

Material for the book chapter "The Cycle Consensus Score: let the cycles vote" in the companion repository.

Two things are not in this repository. Figure CS1 cannot be redrawn from it, because the screenshot of the application that it is cut from is not here. And no price data is here: `fetch_readings.py` and `walk_2007.py` make the files in `data/` on your computer.

## Contents

| File | What it is |
|---|---|
| `method-and-numbers.md` | The method in words and numbers: the cycle selection, quality and contribution, the four phase bands and how to read them, the cycle score, the momentum layer, the reading table, the walk-forward test, the three Dow readings of the chapter's figures, the API route with its settings and fields, the score day by day after 19 July 2007, and the newsletter's walk-forward record (aggregate tables). |
| `fetch_readings.py` | Fetches the chapter's three Dow readings (19 July 2007, 5 March 2009, 12 June 2017) from the cycles API and saves them in `data/`. |
| `walk_2007.py` | Asks the API for the score on every trading day from 19 July to 31 December 2007, each on the last 1,204 closes (`--fixed`: on the July reading's window, growing), and saves `data/walk_2007.json`. |
| `figures.py` | Draws the chapter's figures (below). |
| `theme.py` | The colors of the print theme (white paper) and the screen theme (dark), the same palette as the other chapters. |
| `screenshot_parts.py` | Cuts three rectangles out of the author's screenshot of the application and places them on one canvas (Figure CS1). Needs Pillow. The screenshot is not in this repository, so the script shows how the figure was made and runs only with a screenshot of your own of the same size in `source/`. |
| `fonts/` | IBM Plex Sans, regular and semibold, the chart font of the book, with its license `OFL.txt` (SIL Open Font License 1.1). |
| `charts_print/` | Not in the repository: the folder `figures.py` makes when it writes the figures in the print theme, at the size they print. |
| `data/` | Not in the repository: the API's answers as `fetch_readings.py` and `walk_2007.py` save them. They hold licensed market data, so they stay on your computer. |

## Figures

| File | In the book as | What it shows |
|---|---|---|
| `cs-c11_front-page.png` | Figure CS2 | The evening of 19 July 2007 as a newspaper-like page: the headline "Dow 14,000" and the Dow's daily closes from 7 October 2002 to 19 July 2007. An illustration: the masthead is invented and is no real paper's, the columns are gray bars and no text, and the closes are the only data on the page (from `data/reading_2007-07-19.json`). |
| `cs-c12_app-screenshot.png` | Figure CS1 | Three parts of one screen of the Cycles IQ application for the reading of 19 July 2007, cut out of the author's screenshot (2,578 by 1,784 pixels, not in this repository) by `screenshot_parts.py` and set larger: the price chart over the whole window with the last close, the line that names the in-sample window, and the consensus panel with the dial at -80. Nothing is retouched or redrawn. 5.4 by 5.4 inches. |
| `cs-c1_cycle-trap.png` | Figure CS3 | The cycle trap: two cycles on the same bar, one close to its trough, one at its peak, their projections pointing opposite ways. Plain sine waves, an illustration. |
| `cs-c2_two-camps-one-number.png` | Figure CS4 | Two camps, one number: the chapter's example, bearish weight 6 against bullish weight 2, the needle at -50. |
| `cs-c5_2007-top.png` | Figure CS5 | The Dow to 19 July 2007, the score of -80 with its two camps, and what came after; the vote and the all-time high marked. |
| `cs-c8_after-the-vote-2007.png` | Figure CS6 | After the vote: the Dow from June to December 2007 and the score day by day from 19 July 2007, with the vote, the August low, the all-time high and the November low marked. |
| `cs-c6_2009-bottom.png` | Figure CS7 | The Dow to 5 March 2009, the score of +87 with its two camps, and what came after. |
| `cs-c7_quiet-score-2017.png` | Figure CS8 | The Dow to 12 June 2017, a quiet score of +3 with both camps present, and the trend that went on. |
| `cs-c10_dial.png` | Figure CS9 | The score as the application shows it: a half dial from -100 to +100 in a sailor's words, the needle at +87, the two camps above it; redrawn by script from a screenshot of the application. |
| `cs-c9_six-signals.png` | the companion page only; the chapter "The morning before the move" prints the test as its Figure CP8, with the second edge alone | Six signals through the same test: the edge over an ordinary day and the edge over days with the same move behind them, for the consensus calls and five classic indicators (section 11.14 of `method-and-numbers.md`). |
| `cs-c3_four-bands.png` | the companion page only | The four bands of the vote on one cycle, each a quarter of its length, with their phase scores and votes (section 3 of `method-and-numbers.md`). |
| `cs-c4_scale-of-the-score.png` | the companion page only | The scale of the score: the cycle vote up to +/-80, the 20 points of the momentum layer, the quiet zone within +/-20 (section 5). |

The book numbers its figures in reading order; the files keep the numbers they were made with.

The scripts draw; they compute no consensus score. The trap, the two camps, the four bands, the scale, the six signals and the dial draw numbers the chapter or its companion page state; the three readings and the walk draw the cycles API's answers.

**Size.** Every figure is drawn at the size it prints, on the book's text width of 5.4 inches, at 300 dpi, with the fonts at their printed size (8 to 9 pt for labels, ticks and annotations, 10 pt for titles, nothing below 7.5 pt), and saved at exactly that size, so the layout never scales it. The heights: the trap (`cs-c1`) and the walk (`cs-c8`) 5.0 inches (two panels, one below the other), and so the front page (`cs-c11`, a headline with a chart below it); the two camps (`cs-c2`), the three readings (`cs-c5`, `cs-c6`, `cs-c7`), the six signals (`cs-c9`) and the dial (`cs-c10`) 3.2 inches (a single chart each; the readings carry their gauge and the two camps inside the chart's free space); the two companion-page figures 3.2 inches as well. The figures are in color, and their colors differ in lightness, so they read in grayscale too.

## How to run

From this folder, with Python and the packages below installed:

```
python fetch_readings.py                 # the three readings through the API (the three reading figures need them)
python walk_2007.py                      # the score day by day, July to December 2007 (the walk figure needs it)
python figures.py                        # print theme  -> charts_print/
python figures.py --screen               # screen theme -> charts/
python figures.py --to-book              # also copy the figures to ../figures/print (made if it is missing)
```

`fetch_readings.py` needs an API key of your own (app.cyclesiq.com, page "API") in the environment variable `CYCLESIQ_API_KEY`; the key is never written to a file. It asks the API for the Dow Jones Industrial Average by the market's id in your account's market data. Set the environment variable `CYCLESIQ_MARKET_DOW` to that id; the search route of the API finds it, and market data is a feature of its own. Without it, give the script your own daily closes of the Dow: `python fetch_readings.py --csv dow.csv` (columns `date` and `close`), and it sends them in the request body. Six calls through the market data, three with your own file. `walk_2007.py` makes one call per trading day (115) and needs the market data feature and `CYCLESIQ_MARKET_DOW`; it has no mode for your own closes. The trap, the two camps, the four bands, the scale, the six signals and the dial need no data, no key and no network.

## Tested versions

Python 3.13.7, matplotlib 3.10.8, NumPy 2.4.3 (9 November 2026); the cycles API as documented on 4 November 2026.
