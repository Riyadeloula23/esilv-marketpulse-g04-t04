# MarketPulse demo notes

## Before the demo

Follow the [setup guide](REPRODUCIBILITY.md) in a clean checkout. Run these
commands from the project folder and open port 8050.

```bash
bash scripts/run.sh check
bash scripts/run.sh dashboard
```

Keep a second terminal open for the examples below.

## Riyad · dashboard (90 seconds)

Start with **Apple · Sample**. Both lines start at 100. At the end of
September, Apple is at 106.48 and the S&P 500 is at 102.15. The difference
between their returns is 4.33 percentage points.

Select **Growth vs Value · Yahoo**, choose **1Y** and click **Load comparison**.
Read the dates on screen and check which stock beat the index. The dates
change each time Yahoo's one-year window moves.

Switch to **Drawdown**. Find the biggest drop and compare it with the return
over the full year. A stock that falls from 120 to 90 has a drawdown of
25%, even if it recovers by the last day. Switch to **Daily return** to
see which sessions had the largest moves.

Show how `main.py` builds the result once. Dash keeps it in `dcc.Store`,
so changing charts or themes doesn't request prices again. Open
[PR #11](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/11)
to show the GitHub Actions checks.

## Jaafar · setup and missing data (60 seconds)

Show the three commands in the [README](../README.md). Setup creates
`.venv` and installs the packages. The check command runs the tests offline.
To see the difference between the class sample and Yahoo, compare the
provider name and the first and last dates in these two runs.

```bash
bash scripts/run.sh cli
bash scripts/run.sh cli --provider yahoo
```

Open [the missing data test](../tests/test_missing_data.py). The stock
has a price on 3 September and the index doesn't. We compare 2 September
with 4 September for both. The stock gains 10% and the index loses 5%.
That's a 15-point difference. With just one return, we can't estimate
sample volatility, so Dash shows **N/A**.

```bash
.venv/bin/python -m pytest -q tests/test_missing_data.py
```

## Questions worth trying

- **Why do we use the same dates?** Otherwise the two returns could cover
  different periods. Yahoo calls the index `^GSPC`. We use `SP500` internally.
- **What if a row has no closing price?** The provider rejects the row.
  The [data notes](../data/README.md) explain how this differs from a day
  for which one series has no row at all.
- **Why multiply by √252?** We assume about 252 trading sessions a year and
  uncorrelated daily returns. Gaps make this an approximation.
- **Do we count dividends?** We use the closing price without reinvesting
  dividends.
- **What if Yahoo is down?** Show the error, select **Apple · Sample**
  and click **Load comparison**. The [saved Yahoo chart](validation/growth-value.png)
  is from an earlier run. The offline sample uses classroom data.

For a quick live change, try adding a case to the missing data test,
show `git diff` and run the test again. Check the [submission requirements](04_CHECKPOINTS_AND_EVIDENCE.md)
and [remaining files](../evidence/STATUS.md) before the presentation.
