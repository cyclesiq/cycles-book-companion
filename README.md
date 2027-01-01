# Companion repository to "Decoding the Hidden Market Rhythm, Part 3"

This repository holds the how behind Lars von Thienen's book *Decoding the Hidden Market Rhythm, Part 3:
From Detecting Cycles to Trusting Them*, the follow-up to Part 1 ("Dynamic Cycles") and Part 2 ("Metonic Cycles").

The book says why. Here you find, chapter by chapter, the settings of every scan, the full results of every test,
and the scripts behind the figures.

## What is here

| Chapter | Folder | Start with | Scripts |
|---|---|---|---|
| Cycles in seconds: what a cycle is, and the trap | [`chapters/cycles-in-seconds/`](chapters/cycles-in-seconds/) | [README](chapters/cycles-in-seconds/README.md) | 0 |
| The Cycle Scanner in short: how a cycle is measured | [`chapters/cycle-scanner/`](chapters/cycle-scanner/) | [method page](chapters/cycle-scanner/method-and-numbers.md) | 3 |
| Better technical analysis with cycles | [`chapters/technical-analysis/`](chapters/technical-analysis/) | [README](chapters/technical-analysis/README.md) | 5 |
| When the RSI learned to keep the beat: the cyclic RSI | [`chapters/cyclic-rsi/`](chapters/cyclic-rsi/) | [README](chapters/cyclic-rsi/README.md) | 6 |
| Before you trust a peak | [`chapters/before-you-trust-a-peak/`](chapters/before-you-trust-a-peak/) | [method page](chapters/before-you-trust-a-peak/method-and-numbers.md) | 2 |
| What the eye sees in a spectrum (the Cycle Rank) | [`chapters/cycle-rank/`](chapters/cycle-rank/) | [method page](chapters/cycle-rank/method-and-numbers.md) | 5 |
| The Cycle Stability Score | [`chapters/stability-score/`](chapters/stability-score/) | [method page](chapters/stability-score/method-and-numbers.md) | 13 |
| The Cycle Consensus Score: let the cycles vote | [`chapters/consensus-score/`](chapters/consensus-score/) | [method page](chapters/consensus-score/method-and-numbers.md) | 4 |
| The morning before the move | [`chapters/the-morning-before-the-move/`](chapters/the-morning-before-the-move/) | [method page](chapters/the-morning-before-the-move/method-and-numbers.md) | 3 |
| What the cycles saw in chips | [`chapters/what-the-cycles-saw-in-chips/`](chapters/what-the-cycles-saw-in-chips/) | [method page](chapters/what-the-cycles-saw-in-chips/method-and-numbers.md) | 8 |
| The Bitcoin dance: five steps up, three steps down | [`chapters/bitcoin-dance/`](chapters/bitcoin-dance/) | [method page](chapters/bitcoin-dance/method-and-numbers.md) | 3 |
| Hurst's envelope rebuilt: dynamic cyclic channels | [`chapters/cyclic-channels/`](chapters/cyclic-channels/) | [method page](chapters/cyclic-channels/method-and-numbers.md) | 3 |
| My recommendations: how I apply it in financial markets | [`chapters/my-recommendations/`](chapters/my-recommendations/) | [README](chapters/my-recommendations/README.md) | 1 |

The chapters "Opening", "What you can do next", "Closing" tell their story without a scan of their own and have no folder.

Also here:

- [`api-reference/`](api-reference/): the cycles API, route by route, for readers who build.
- [`markets-open.md`](markets-open.md): which markets you can analyze, with your own closes or by a market's id. This can change, so the page is here and not in the book.
- The shows and articles the book names, by their numbers: [marketzeitgeist.com/book3](https://marketzeitgeist.com/book3).

The Cycles IQ AI guide, the book's guide for your AI assistant, has a page of its own: [guide.cyclesiq.com](https://guide.cyclesiq.com).

## The engine's own code is not here

The scripts call the cycles API and work with its answers: they fetch, scan, save and draw. They do not compute a spectrum,
a Bartels score, a Stability Score, a Rank or a consensus themselves. That is my choice. The knowledge is open,
in the book and on these pages. To use it, use the API.

## Running a script

Each chapter folder has a README with the exact commands. The scripts are Python and use relative paths only,
so they run from any copy of the folder.

A script that calls the cycles API reads your key from the environment variable `CYCLESIQ_API_KEY` and sends it
in the `X-API-Key` header to `api.cyclesiq.com`. You create a key in the Cycles IQ application, under Account and API.
Never put a key into a file.

Prices are not in this repository. Where a script needs them, a fetch script in the same folder gets them from their source
or through the API, or you supply your own closes. The README of the folder says which.

Some figures of the book cannot be redrawn from here, because their script computes one of the book's measures itself.
The README of each folder says which ones.

## Licence

- Code (all scripts): MIT, see [LICENSE](LICENSE).
- Method pages, READMEs and other text: Creative Commons Attribution 4.0 International (CC BY 4.0), see [LICENSE-CONTENT.md](LICENSE-CONTENT.md).
- The chart font IBM Plex Sans travels with its SIL Open Font License (`fonts/OFL.txt`).
- Data of third parties keeps the terms of its source. Each chapter README names the source.
