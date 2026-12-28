# MarketPulse project brief

ESILV · G04 / T04

## Question

Did Tesla or Berkshire Hathaway beat the S&P 500 over the same period?
How much risk did each stock take along the way?

We picked Tesla and Berkshire as examples of growth and value investing.
Two companies are too small a sample to draw conclusions about either style
as a whole.

## Data

| Dashboard option | Symbols | Period |
|---|---|---|
| Apple · Sample | AAPL, SP500 | September 2026 |
| Apple · Yahoo | AAPL, ^GSPC | 1, 3 or 6 months, 1 or 5 years |
| Growth vs Value · Yahoo | TSLA, BRK-B, ^GSPC | 1, 3 or 6 months, 1 or 5 years |

The Apple example covers the one-month comparison from class. We added the
third view for our own question. Both providers use the same daily fields
and map the index to `SP500`. We sort prices by date and keep the dates
shared by every series. Returns exclude dividend reinvestment.

## What should work

- The course sample runs offline after installation. The terminal and Dash
  should show 21 common dates, +6.48% for Apple and +2.15% for the index.
- With one year of Yahoo prices, all three lines should start at 100 on the
  same day and end on the same day.
- Each card should show the return, annualized volatility and maximum
  drawdown. Stock cards should also show the gap against the index.
- Users can zoom, hover and hide a series. Switching between base 100,
  cumulative returns, daily returns and drawdown should reuse the same data.
  Changing the theme should work the same way.
- If one download fails, the dashboard should clear the old numbers and
  explain what went wrong.
- GitHub Actions should run Ruff, check dependencies and run the offline tests.

## How we split the work

| Team member | Main tasks |
|---|---|
| Riyad | Dash, Plotly, period selection, Ruff and GitHub Actions |
| Armand | Market data, alignment, financial calculations and tests |
| Jaafar | Documentation, Linux setup and tests for missing data |

We share code reviews, the demo and final checks. The [team page](../TEAM.md)
links to our pull requests. See also the [demo notes](DEMO_GUIDE.md)
and the [checkpoint files](../evidence/STATUS.md).
