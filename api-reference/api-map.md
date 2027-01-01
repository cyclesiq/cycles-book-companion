# The cycles API: every value in one table

Companion page to the reference "The cycles API, route by route" in `README.md`. The reference walks through the book section by section and names, for each chapter, the route and the fields that carry its numbers. This page holds what the reference leaves out: every value in one table, the arithmetic for the next turn, and the notes a script needs. The full and current reference of every route and field is the live documentation: https://api.cyclesiq.com/apidocs (schema) and https://marketzeitgeist.com/docs (guide). Names and scales below follow that documentation as read on 23 October 2026.

## Access

Host `https://api.cyclesiq.com`. Every call needs a Cycles IQ account and a key (signing up is free; a new account starts with a trial; the key is created on the API page of the application and shown once). Send the key in the header `X-API-Key` (or `Authorization: Bearer <key>`). A query parameter `?api_key=` works too, but a query string ends up in logs. Keep the key in an environment variable (the book's scripts read `CYCLESIQ_API_KEY`), never in a file under version control and never in a chat. Plans and limits: `GET /api/me/limits`.

## Input

- The values in the body: a plain JSON array of closes, oldest first; at least 101 values for the cycle analyses, 11 for the filters and the cyclic RSI. The consensus route takes an object (`{"datapoints": [...], ...}`).
- Or a stored dataset: `PUT /api/datasets/{name}` with bars `{"dateUnix": <seconds>, "close": <value>}`, oldest first; later calls name it with `?datasetid=<name>` and no body; `maxbars`, `from` and `to` choose the window.
- Or a market by id: `GET /api/data/SearchSymbols?search=...` returns a `symbolId`; pass it as `datasetid` (the answer carries the cycles, not the prices). This needs market data, a feature of its own: no plan includes it, and an account gets it on request. Your own closes, sent in the body or stored as a dataset, always work. What is open today: `markets-open.md` at the top of this repository.
- Lengths are counted in bars of the series (trading days on daily closes, hours on hourly bars).
- Every answer on a dataset names the window it analysed: `analysedWindow` (first bar, last bar, number of bars), and the headers `X-Dataset-First`, `X-Dataset-Last`, `X-Dataset-Bars`. Keep them with every result.
- **`from` and `to`:** the rule decided for the API on 17 October 2026 is that both are included, a date alone being the whole UTC day and a date with a time keeping its time (for intraday data). In a check through the MCP connector a date-only `to` once ended on the day before (`to=2025-09-30` on a daily dataset returned the window up to 29 September). So read `analysedWindow` after every call and set `to` so that the window ends on the bar you want.

## Every value of the book

The same map as a picture, in the order of the book's sections: run `python figures.py`, and it draws `charts_print/ca1_book-and-api-map.png`. The picture is not stored here and is not in the book. The script calls nothing and needs no key.

| Value | Route | Field | Scale or unit | Read it in |
|---|---|---|---|---|
| length | `POST /api/cycles/CycleScanner` | `peaks[].cycleLength` | bars | The Cycle Scanner in short |
| amplitude | same | `amplitude` | units of the series, around the trend | The Cycle Scanner in short |
| strength | same | `strength` | amplitude per bar, a raw number for comparing cycles, not a percentage | The Cycle Scanner in short; What the eye sees in a spectrum |
| current phase | same | `phase`, `phaseStatus`, `phaseScore`, `minBarNumCurrent` | radians at the bar after the last, -pi to pi; label; score -100 to +100; trough bar from the first value | The Cycle Scanner in short; The Cycle Stability Score |
| average phase | same | `avgPhase`, `avgPhaseStatus`, `avgPhaseScore`, `minBarNum` | the same scales, averaged over all repetitions | The Cycle Consensus Score |
| Bartels score | same | `bartelsValue`; gate `bartelsLimit` (default 49) | 0 to 100; a filter: below about 50 a cycle is sorted out, above 70 it has strong statistical backing | Before you trust a peak |
| Rank | same, with `dominantPeakFinder=true` (a plan with the PRO features) | `dominantRank`; gate `dominantPeakFinderBartels` | 1 = first; 0 = not ranked | What the eye sees in a spectrum |
| Rank of your own spectrum | `POST /api/cycles/CycleSpectrumPeakFinder` | `peaks_dominant`, `peaks` | lengths | What the eye sees in a spectrum |
| Stability Score | the scan, with `useStability=true` (every plan since 8 October 2026) | `stabilityScore` | 0 to 1, 1 = no variation; 0 when not switched on | The Cycle Stability Score |
| one cycle in detail | `POST /api/cycles/CycleDetails` (with `cycleLength`, `amplitude`, `phase` of a peak) | `stabilityScore`, `profitability`, `cycleHighlighter` | the highlighter one value per bar | The Cycle Stability Score |
| spectrum | the scan, with `includeSpectrum=true` | `spectrum` | one value per length | What the eye sees in a spectrum |
| the trend and the swing | `POST /api/DSP/Detrend` (`dtype`; `ret=true` the trend, `false` the swing) | the series | units of the series | The Cycle Scanner in short |
| cyclic RSI | `POST /api/DSP/CRSI` with `length` = the full dominant cycle | `crsi`, `ub`, `lb` | 0 to 100 | When the RSI learned to keep the beat |
| consensus | `POST /api/CycleConsensus/calculate`, or the scan with `includeConsensus=true` | `combinedScore`; `bullishConsensus`, `bearishConsensus`; `bullishCycleCount`, `bearishCycleCount`; `toppingCycles`, `fallingCycles`, `bottomingCycles`, `risingCycles` (each with `cycleLength`, `avgPhaseScore`, `currentPhaseScore`, `strength`, `stabilityScore`, `rank`, `cycleQuality`, `contribution`) | score -100 to +100: cycles up to 80 points, momentum up to 20 | The Cycle Consensus Score |
| momentum in the vote | same | `crsiScore` (-3 to +3), `crsiSignal`, `crsiLength` (half of the source cycle), `crsiSourceCycleLength` (the full cycle), `hasBullishDivergence`, `hasBearishDivergence` (near the last bar only) | the Exit states (+3, -3) hold for four bars after the crossing, Exhaustion and Fatigue bar by bar | The Cycle Consensus Score; When the RSI learned to keep the beat |
| the readings of the newsletter | `POST /api/CycleConsensus/calculate` with the last 1,200 closes up to the morning of the reading, the default settings | the same fields | reproduces the published readings | The morning before the move |
| dynamic cyclic channels | no route yet; one is planned | | | Hurst's envelope rebuilt: dynamic cyclic channels |
| next turn of the dominant cycle | `POST /api/cycles/CycleExplorer` | `nexttop`, `nextlow` (bars from the last value), `lasttop`, `lastlow` (bars back), `length`, `phase` | bars | Before you trust a peak; My recommendations |

The scan's settings that change the numbers: `dType` (the trend filter; 0 the Hodrick-Prescott filter of the Cycle Scanner; other values change strengths and ranks), `minCycleLength` and `maxCycleLength` (5 to 400), `cycleResolution` (1.0 or 0.1), `bartelsLimit`.

## The next turn of any scanned cycle

The current phase `phase` is an angle in radians at the bar after the last bar: -1.57 the trough, 0 the middle of the rise, 1.57 the crest, plus or minus 3.14 the middle of the fall. One cycle is 6.28 (2 pi). Counted from the bar after the last:

- bars to the next low = ((4.71 - phase) mod 6.28) / 6.28 x cycleLength
- bars to the next crest = ((1.57 - phase) mod 6.28) / 6.28 x cycleLength

A quarter of a cycle is 1.57, an eighth 0.79. The ideal wave of a peak, with its trough at `minBarNum` (bar index counted from the first value sent): `amplitude x sin(2 pi (bar - minBarNum) / cycleLength - pi/2)`. Use the current group (`phase`, `minBarNumCurrent`) for timing and the average group (`avgPhase`, `minBarNum`) for the vote; never one field from each.

## Notes for a script

- Ask for what you read: `useStability=true` for `stabilityScore`, `dominantPeakFinder=true` for `dominantRank`. A field that was not computed reads 0; filtering on it removes every cycle.
- The cyclic RSI bands start after about three lengths of the cycle (3 x length + 4 bars); keep `length` below (number of values - 5) / 3, or `ub` and `lb` come back empty.
- Read the phase label for the direction, not the sign of the phase score: the score jumps at the turns.
- `429` with `Retry-After` is a limit; wait the given seconds. `403` with a message is a route or feature outside the plan; retrying does not help.
- For an AI assistant: the same analyses as an MCP server at `https://api.cyclesiq.com/mcp` (your own data always, a market by its id only when the account has the market data feature). The developer API skill (https://github.com/cyclesiq/cycle-api-skill, MIT) teaches an agent every route and how to read every answer. The book's guide for AI assistants is the Cycles IQ AI guide at guide.cyclesiq.com.
