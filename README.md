# MarketPulse

ESILV · Python, Git and Linux · G04 / T04

We wanted to see how Tesla and Berkshire Hathaway performed against the
S&P 500. We also looked at what happened between the first and last day.
Two stocks can finish the year with similar returns even if one of them
dropped much further along the way.

![Tesla, Berkshire Hathaway and the S&P 500 over one year](docs/validation/growth-value.png)

## Run it

On Linux or in Codespaces, open a terminal in the project folder. You'll
need Python 3.12 and an internet connection to install the packages.

```bash
bash scripts/run.sh setup
bash scripts/run.sh check
bash scripts/run.sh dashboard
```

Open [localhost:8050](http://127.0.0.1:8050) or use the **Ports** tab in
Codespaces. Press **Ctrl+C** in the terminal to stop the server.
The [setup guide](docs/REPRODUCIBILITY.md) also covers Windows.

The first screen shows **Apple vs S&P 500**. That's the example we used in
class. The 21 daily prices for each series come from the course sample,
so we can check the numbers offline. Apple gained 6.48% and the index gained
2.15%. The difference is **4.33 percentage points**.

## Compare Tesla and Berkshire

Select **Growth vs Value · Yahoo**, pick a period and click **Load comparison**.
Try **1Y** first. Switch from **Base 100** to **Drawdown** to see how far
each stock fell from its previous high. Changing the chart uses the prices
already in memory.

You can also run the comparison in the terminal.

```bash
bash scripts/run.sh cli --provider yahoo --view growth-value --period 1y
```

Use `1mo`, `3mo`, `6mo`, `1y` or `5y` for the period. Add `--json` to
get the numbers behind the chart. For Apple and the index, run
`bash scripts/run.sh cli --provider yahoo`.

## How we compare the prices

We keep the dates that all selected series have in common. If Berkshire
is missing a session, we drop that date for Tesla and the index too.
All three lines start at 100 on the first shared date.

| Measure | Calculation |
|---|---|
| Period return | `(last close / first close - 1) × 100` |
| Base 100 | `100 × close / first close` |
| Relative performance | Stock return minus index return, in percentage points |
| Annualized volatility | Sample standard deviation of daily returns × √252 |
| Maximum drawdown | Lowest value of `(close / highest close so far - 1) × 100` |

We use daily closing prices without reinvesting dividends. The Yahoo results
change over time. The offline option, `APPROVED_SAMPLE`, uses illustrative
prices from the course CSV. It doesn't connect to a Bloomberg terminal.

[Data sources and missing dates](data/README.md) · [Financial calculations](docs/FINANCIAL_METHODOLOGY.md) · [Bloomberg fields](docs/BLOOMBERG_FIELD_MAPPING.md)

## Code and tests

[main.py](src/main.py) loads the prices from the [providers](src/providers)
and calls [analytics.py](src/analytics.py). The terminal and
[dashboard.py](src/dashboard.py) use the same result.

`bash scripts/run.sh check` runs the dependency checks, Ruff, the offline tests
and the Apple example. GitHub Actions also checks the code on pushes and
pull requests. To check a real Yahoo download separately, run
`.venv/bin/python scripts/check_yahoo.py`.

[Tests](tests/README.md) · [Architecture](docs/ARCHITECTURE.md) · [Repository layout](docs/REPOSITORY_LAYOUT.md) · [Notebooks](notebooks/README.md)

## Team

Riyad Belaghlid, Armand Capitini and Jaafar Chagaf.
See the [team page](TEAM.md), [project brief](docs/PROJECT_BRIEF.md)
and [demo notes](docs/DEMO_GUIDE.md).

For the course submission, see the [checkpoint instructions](docs/04_CHECKPOINTS_AND_EVIDENCE.md),
[files still needed](evidence/STATUS.md) and [test results](docs/RELEASE_REVIEW.md).
