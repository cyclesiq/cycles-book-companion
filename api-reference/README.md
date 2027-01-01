# The cycles API, route by route

*The reference for readers who build. It was written as an appendix of the book and is not printed there. The documentation of the API itself is at api.cyclesiq.com/apidocs. Next to this page, `api-map.md` holds every value in one table, and `figures.py` draws the same map as a picture.*

### Before the first call

This appendix is written for readers who build their own tools. Every number you met in the chapters is a field the cycles API returns. The sections below walk through those fields in the order of the chapters: the route, the field, its scale, and the chapter that teaches you to read it. A route is one address of the API that does one job, and a field is one named value in its answer. If you only want to use the tools that exist, the chapter "What you can do next" is the place, and nothing here is needed for that.

The guide to the API is at marketzeitgeist.com/docs, and the full list of routes and fields at api.cyclesiq.com/apidocs. Every route below is called on api.cyclesiq.com. The key comes with a Cycles IQ account. Create it in the application under Account and API, and send it in the `X-API-Key` header of every call. Members of the Foundation for the Study of Cycles sign in at app.cycles.org and create their key there.

### One series in, cycles out

Most misreadings of a cycle analysis start before the answer comes back. They start with what goes in. So before I walk you through the sections of the book, three things about the input.

First, the API measures what you send it, and it hands back cycles and no prices. You send the closes with the call, oldest first, or you store a series once as a dataset and name it in every later call. You can also name a market by the id the API's symbol search returns. Then the API fetches the data itself, and it still answers with the cycles only. This last way needs market data, which is a feature of its own. No plan includes it, and an account gets it on request. Your own closes you can always analyze. The page `markets-open.md` at the top of this repository says what is open today. Prices, economic series, sensor readings: any regular series of numbers will do.

Second, a length is counted in bars of your series. On daily closes, a length of 40 means 40 trading days. On hourly bars, it means 40 hours of trading. The API does not know your calendar. It knows your bars.

Third, the window and the trend decide what the scanner may find, and the chapter "The Cycle Scanner in short" explains both. More history is not better by default, and you go further back only when the spectrum shows no clear peaks. And the straightness of the trend decides what counts as a cycle. The trend filter is a setting (`dType`), and 0 is the Hodrick-Prescott filter the Cycle Scanner uses. Change it, and the strengths and the Ranks change with it. Keep 0 if you want the numbers of this book.

And one thing about the answer. It tells you which window it analyzed (`analysedWindow`): the first bar, the last bar and the number of bars. Write it down with the result. A stored series grows, and next week the same call measures a different window.

### Detect

#### The Cycle Scanner in short: one call, seven numbers

The Cycle Scanner route (`POST /api/cycles/CycleScanner`) runs the four steps of that chapter in one call: the window, the trend taken out, the spectrum read one length at a time, and the judgments on top. Back comes a list with one entry per cycle (`peaks`). Each entry carries the seven numbers of that chapter: the length, the phase, the amplitude, the strength, the Bartels score, the Rank and the Stability Score.

The length (`cycleLength`) comes in bars. The amplitude (`amplitude`) is the size of the swing around the trend, in the units of your series. The strength (`strength`) is the amplitude per bar, the amplitude divided by the length. The scanner puts it on its own scale, so the field is larger than that division gives. It is a raw number, never a percentage, and it exists to compare one cycle with the next. Then come the three judgments of the Trust section, each with a section below: the Bartels score, the Rank and the Stability Score.

The phase I kept for last, because it comes twice, and this is where a reading goes wrong most easily. The current phase (`phase`, with its label `phaseStatus`) comes from a fit to the recent bars. It is the one you project with. The average phase (`avgPhase`, `avgPhaseStatus`) is averaged over all repetitions in the window. It is the one the consensus votes with.

The phase itself is an angle in radians, so one full cycle is 6.28. It is measured at the bar that follows the last bar you sent. At -1.57 the wave sits in its trough, and at 1.57 on its crest. At 0 it is in the middle of the rise. In the middle of the fall it reads 3.14 or -3.14. A quarter of a cycle is 1.57, an eighth is 0.79.

The labels say the same position in words, such as `Uptrend_Neutral`, `TOP_Departure` or `BOTTOM_Arrival`. Each label also comes with a phase score from -100 to +100 (`phaseScore`). It is not the consensus score of the Trust section, and it jumps at the turns. So read the label for the direction, not the sign of the score. And never take one field from the current group and another from the average group. They come from two different fits.

#### Better technical analysis and the cyclic RSI

The chapter "Better technical analysis with cycles" needs one number from the scan: the length of the dominant cycle. It halves that length for your indicators. The API gives you the length, and the halving you do yourself.

The cyclic RSI is ready to use as it is, straight from the API (`POST /api/DSP/CRSI`). Besides your closes, one number goes in, as in the chapter "When the RSI learned to keep the beat": the full length of the dominant cycle (`length`). The RSI inside runs over half of it, and the bands look back over two lengths. The route returns three series, one value per bar: the line (`crsi`) and its upper and lower band (`ub`, `lb`). The bands need about three repetitions of the cycle to form, so send a little more than three lengths of data. You read the states of that chapter, from Exhaustion to Exit, from the line and its bands yourself.

### Trust

The Trust section asks three things of every cycle: could chance alone have made it, does it stand out, and is it still running. Then it asks what all the cycles say together. The first three answers arrive with the scan. The fourth has a separate route, and the scan can bring it along.

#### Before you trust a peak: the Bartels score

There is no separate Bartels route. The test runs inside the scan, on every cycle it finds, and the score comes back with the cycle (`bartelsValue`). It runs from 0 to 100, and a high score means strong statistical backing. The chapter "Before you trust a peak" explains why Bartels himself said it the other way round. He gave the chance of an accident, between 1 and 0, where a small chance means the same.

The scan's gate (`bartelsLimit`, 49 unless you set it) is a filter up front. It filters out the cycles that chance alone could have made, and so it decides which cycles appear in the list at all. Above 70 a cycle has strong statistical backing, but no score says that a cycle can be trusted. That is the question of the Stability Score, two sections down. Set the gate to 0, and you see every peak with its score, those the gate keeps and those it filters out. That is how the first figure of the chapter "The Cycle Scanner in short" shows both kinds side by side. The Bartels dial has no route. The dial is the picture that helps you understand the test, and the number is the score.

#### What the eye sees in a spectrum: the Rank

"Hey, just call this endpoint and you get the ranking for every spectrum you throw at it." That is how I would put it to a developer. With the peak finder switched on in the scan (`dominantPeakFinder`), every cycle comes back with its Rank (`dominantRank`). Rank 1 is the peak the analyst's eye would pick first, and rank 2 the next. A 0 marks a peak that got no Rank.

The three looks, the cut where the judgment falls off a cliff, and the Bartels gate all run inside that call. What comes back is only the place in the order. This gate has a setting of its own (`dominantPeakFinderBartels`), separate from the gate of the list in the section above. A cycle below it gets no Rank, however sharp its peak.

If you already have a spectrum of your own, the Spectrum Peak Finder route (`POST /api/cycles/CycleSpectrumPeakFinder`) ranks its peaks by shape. It needs no new scan, and it runs without the Bartels gate. One warning before you sort by the Rank: rank 1 is often not the strongest cycle. The chapter "What the eye sees in a spectrum" tells why.

#### The Cycle Stability Score

Switch the stability scoring on in the scan (`useStability`), and every cycle carries its Stability Score (`stabilityScore`), from 0 to 1. A 1 means the cycle has kept its timing perfectly lately. With the switch off, the field reads 0 for every cycle. Never filter on a number that was not computed, or every cycle disappears from your list.

The chapter "The Cycle Stability Score" tells how to read the steps between 0 and 1. It also gives the rule for the dominant cycle. Take the top-ranked cycle, unless its Stability Score is below 0.4. Then take the next ranked cycle that holds steady.

If you want to see what the score compares, use the Cycle Details route (`POST /api/cycles/CycleDetails`). For one cycle and the phase you give it, it returns the stability together with the cycle highlighter. That is the wave filtered out of your data, one value per bar.

#### The Cycle Consensus Score

The vote has its own route (`POST /api/CycleConsensus/calculate`). It runs its own scan and lets the steady cycles vote. It weighs each vote, adds the momentum of the cyclic RSI and returns the score (`combinedScore`), from -100 to +100. If you run a scan anyway, let the scan bring the consensus along (`includeConsensus`). It is then computed from exactly the cycles of that scan. The vote's own scan lets a cycle in on a lower Bartels gate than the scanner's list (`bartelsLimit`, 10 unless you set it), and so does the Rank's gate. The gate that counts for the vote is the Stability Score. So the two do not contradict: the list you read is filtered at 49, and in the vote a weaker cycle counts only with the weight that its Stability Score and its Rank give it.

The answer is more than one number, and that is the whole point of the chapter "The Cycle Consensus Score". It gives the two camps separately (`bullishConsensus`, `bearishConsensus`), with their counts. Every voting cycle stands in one of four lists: `toppingCycles`, `fallingCycles`, `bottomingCycles` and `risingCycles`. Each cycle there carries its Stability Score, its Rank, its quality and its contribution. The quality weighs its vote, and the contribution is what the cycle adds to the score.

The lists sort the cycles by their average phase. Every cycle in them also reports its current phase, and by that phase it may already belong in the next list.

The cycles carry up to 80 points of the score, and the momentum up to 20. The momentum part has two fields: the state as a number from -3 to +3 (`crsiScore`) and as a name (`crsiSignal`). There is one thing to know when you compare it with your own cyclic RSI. The consensus picks the cycle for its cyclic RSI itself, the best one on the side that leads the vote, and it names that cycle (`crsiSourceCycleLength`). Its RSI length (`crsiLength`) is half of that cycle. The cyclic RSI inside the consensus is the cyclic RSI route called with that number as its `length`. So when you compare the two, send the route that number.

#### The morning before the move

The readings of the chapter "The morning before the move" come back from the consensus route exactly as that chapter tells them. Send the last 1,200 closes up to that morning and keep the default settings. Nothing else is needed. Anyone with a key can repeat each of those mornings and get the same numbers my public newsletter on Substack printed that day.

### Proof of the pudding: walking forward

The rhythm of the chapter "The Bitcoin dance" was found by walking forward. I measured it again and again, on windows that end on the day of the call and never later. With the API, that walk is a loop.

Store the series once (`PUT /api/datasets/{name}`) and name it in every call (`datasetid`). Then let the window of each call end on the day the walk has reached. You set it with the last n bars (`maxbars`), or with its first and its last bar (`from`, `to`), given as dates or, for intraday data, as dates with times. The answer names the window it measured, so check it before you move on. And keep every answer with the window it names, because a record is only a record if you can show what was known on the day.

### Your turn: the next turn, and the channels

The Cycle Explorer route (`POST /api/cycles/CycleExplorer`) picks the dominant cycle within the range of lengths you give it and projects it forward. Do not take it for the picture of the chapter "The Cycle Stability Score". The route of that name projects, and the wave of that picture, the cycle as the market drew it, comes from the Cycle Details route above. The Cycle Explorer route tells you in bars how far the next top (`nexttop`) and the next low (`nextlow`) are from your last bar. Before you trust its answer, check its pick against the rule for the dominant cycle. For any other cycle of the scan, the next turn follows from its length and its current phase, in one line of arithmetic.

Why your own check? Because the projection is only as good as the length and the phase at your last bar. The chapter "Before you trust a peak" gives the rule I use. The long window finds the cycle and its length. The phase I project with comes from its last three or four repetitions only. And what comes back says when a turn is due, and nothing about the price.

The channels of the chapter "Hurst's envelope rebuilt" have no route of their own yet. One is planned.

### Summary

Most of the numbers of this book come from one call. The Cycle Scanner route returns every cycle with its seven numbers, as long as you switch the Rank and the Stability Score on, and it tells you which window it measured. Keep the two phases apart: the current phase is for a projection, the average phase for the vote. The vote and the cyclic RSI have separate routes, and the next turn comes from the Cycle Explorer route.

The API measures, the same way for every market and every bar you send it, and what each number means is in the chapters.
