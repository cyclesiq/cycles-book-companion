# Which markets you can analyze

State: 1 January 2027. This page is updated when this changes.

The engine analyzes two kinds of series: daily closes you give it yourself, and a market it has prices for. The first always works. The second depends on your account.

## Your own closes

You can always analyze your own data. All you need is a file of daily closes, with a date and a close in every row. It can come from your broker, from your charting software or from a download.

- In the application you add the file as a dataset.
- Through the MCP connection you give the file to your assistant. It stores the closes as a dataset and scans it.

A free account holds three stored datasets of up to 5,000 bars each. The current numbers are at marketzeitgeist.com/docs/plans-and-limits.

## In the application, during the free trial

During your free trial the application opens every market it offers. You search for a market by its name and scan it, without a file of your own.

After the trial the free plan works with your own closes.

## Markets by their id

Outside the application, through the API or an AI assistant, you name a market by its id, and the engine brings the closes itself.

This is a feature of its own, called market data. No plan includes it today. It is granted on request. The page "Market data by id" at marketzeitgeist.com/docs says how.

To see what your account has, ask your assistant to call the tool `my_limits`. It answers with your plan, your limits and your features.

## Another data connection

Your assistant may have a data connection of its own, next to the engine. One example is the FRED connection of the Federal Reserve Bank of St. Louis.

Then your assistant can fetch a daily series there and give it to the engine, the same way as a file of yours. The terms of that service apply to the data, so read them before you use it.
