# Where the prices come from

We use a small file from class to check our calculations, and Yahoo Finance
to compare the stocks over different periods. Both go through the same
[date checks](../src/providers/__init__.py) and [calculations](../src/analytics.py).

| Asset | In our code | Yahoo Finance | Course sample |
|---|---|---|---|
| Apple | `AAPL` | `AAPL` | `AAPL US Equity` |
| Tesla | `TSLA` | `TSLA` | — |
| Berkshire Hathaway, Class B | `BRK-B` | `BRK-B` | — |
| S&P 500 | `SP500` | `^GSPC` | `SPX Index` |

## Course sample

[prices.csv](sample/prices.csv) has 21 prices for Apple and 21 for the S&P 500
from 1 to 30 September 2026. These are examples from class. The
[CSV exercise](../src/legacy_td07.py) reads them directly.

For the Bloomberg exercise, the same prices appear in
[bloomberg_reference_sample.json](sample/bloomberg_reference_sample.json).
The [adapter](../src/providers/bloomberg_provider.py) reads them in
`APPROVED_SAMPLE` mode. We don't connect to a Bloomberg terminal.
The [field mapping](../docs/BLOOMBERG_FIELD_MAPPING.md) explains the
names used in the exercise.

- [instruments.json](sample/instruments.json) describes Apple and the index.
  The Tesla and Berkshire details are in [main.py](../src/main.py).
- [bloomberg_reference_expected.json](sample/bloomberg_reference_expected.json)
  holds the rows we expect after conversion. Only the tests use this file.

## Yahoo Finance

For each symbol, [yahoo_provider.py](../src/providers/yahoo_provider.py) calls
`yfinance.Ticker(symbol).history` with a daily interval and `auto_adjust=False`.
We use the date on the returned timestamp and the **Close** column. Returns
exclude dividend reinvestment. Stock prices are in USD and the index is in
points, which is why we put all three lines on a base of 100.

The available periods are `1mo`, `3mo`, `6mo`, `1y` and `5y`. Each request
has a 15-second timeout. If Yahoo fails, Dash clears the chart and shows
the error. Select **Apple · Sample** to run the offline example.

## What happens when a date is missing?

Here are three rows from [our test](../tests/test_missing_data.py).
We gave Apple a price of 1 on purpose. If that date slips into the
calculation, it creates a huge drop that's easy to spot.

| Date | AAPL | SP500 | Used in the comparison |
|---|---:|---:|---|
| 2 September | 100 | 200 | Yes |
| 3 September | 1 | — | No |
| 4 September | 110 | 190 | Yes |

The index has no row for 3 September, so we skip that date for both series.
Apple goes from 100 to 110 (+10%) and the index from 200 to 190 (−5%).
The difference is **15 percentage points**.

A return uses two consecutive dates kept in the comparison, even if there's
a gap. We need two prices for one return and three prices to estimate
volatility. Annualizing with 252 trading days is an approximation when
there are gaps.

If a row exists, it must have all seven fields
(`date, ticker, open, high, low, close, volume`). We reject duplicate or
invalid dates, missing values, nonpositive or nonfinite prices, and prices
outside the low–high range. Volume must be a nonnegative integer. Zero is valid.

## Check the data

After [setup](../docs/REPRODUCIBILITY.md), the first command runs offline.
The other two contact Yahoo, so the dates and prices can change.

```bash
.venv/bin/python -m pytest -q tests/test_missing_data.py
.venv/bin/python scripts/check_yahoo.py
bash scripts/run.sh cli --provider yahoo --view growth-value --period 1y
```
