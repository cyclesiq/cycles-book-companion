# Cycles in seconds: how the figures are made

The page for the chapter "Cycles in seconds: what a cycle is, and the trap". The chapter's four figures are drawn from synthetic data only: no data files, no API key, no download.

**The four figures cannot be redrawn from this repository.** Their script, `figures.py`, computes a spectrum itself (one amplitude per cycle length), and the engine's own code is not here. So there is no command to run in this folder. This page says how each figure is built, with every number, so that you can rebuild it. A spectrum of your own series comes from the cycles API.

## The figures

**Book size:** every figure is drawn at the size it prints, 5.4 inches wide (the text width of the page), 300 dpi, color, with the font sizes as printed (labels, ticks and annotations 8 to 9 pt, titles 10 pt), and saved at exactly that size, without cropping, so the layout places it 1:1. Heights:

| Figure | Height | Why |
|---|---|---|
| WC1 one wave, three numbers | 3.2 in | a single chart |
| WC2 cycles within cycles | 5.0 in | three small wave panels above their sum |
| WC3 a spectrum, and the trap in it | 5.0 in | the price with the spectrum panel below |
| WC4 the wave past the last bar | 5.0 in | the price with the cycle panel below |

Checked once in grayscale: the colors differ in lightness (the marked peaks and the projected wave stay apart from the gray and the light blue).

A run of the script takes about two seconds and prints what it draws. The random noise in WC3 and WC4 uses a fixed seed, so the figures come out the same on every run.

Made with Python 3.13, numpy 2.5, matplotlib 3.11 (19 Oct 2026) and with Python 3.13, numpy 2.4, matplotlib 3.10 (5 and 6 Nov 2026, Windows; Pillow only for the grayscale check, not needed to draw).

## Files

- `figures.py` (not in this repository): the four figures.
  - **WC1** one cycle with its three numbers marked: length (crest to crest), amplitude (middle to crest), phase (where the last bar stands in the swing).
  - **WC2** cycles within cycles: three sine waves and their sum. The lengths and amplitudes are those of the three cycles ranked 1, 2 and 3 in the book's S&P 500 scan of 22 November 2022 on 1,200 daily closes (80 days, amplitude 67; 287 days, 101; 168 days, 81; the scanner's amplitudes rounded to index points). The phases are chosen for the picture.
  - **WC3** a spectrum, and the trap in it: the sum of WC2 plus a trend (0.55 points per bar) and a random walk (steps of standard deviation 9), detrended with a centred 251-bar moving average, and its spectrum: one amplitude per cycle length from 20 to 400 days, computed one length at a time (the Goertzel idea). Every local maximum is a grey dot (23 in all); the three real cycles are marked, and their peaks sit near 80, 175 and 293 days. The small peaks near 92 and 136 days (about 22 high against 75 for the 80-day cycle) come from the limited length of the series and the random walk, not from any cycle in the data, which is the chapter's point: a spectrum draws a peak for every wobble, and the picture alone cannot say which peaks are real.
  - **WC4** cycles in seconds: the made-up market of WC3 up to bar 700 of 900, the future shaded and empty, and under it the 80-day wave of WC2 drawn on past the last bar, with its next bottom and next top marked. The wave stops an eighth of a cycle after the second turn (a projection is drawn only as far as the turns the text names). No fitting: the wave is the one the market was built from, which is all the picture needs.
- `theme.py`: the colours of the print and screen themes (the same palette as the other chapters; colours differ in lightness, not only in hue). Only the figure script uses it.
- `fonts/`: IBM Plex Sans (SIL Open Font License) for the chart text.

## Licence

Code MIT, figures CC BY 4.0, as for the whole companion repository.
