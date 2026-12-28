# MarketPulse architecture

## Data flow

1. The application selects Apple or the Tesla/Berkshire pair, always with SP500. Each asset is fetched once.
2. Providers normalize and validate rows through `providers.normalize_market_rows`.
3. `analytics.align_market_series` intersects all calendars and sorts the dates. `align_series` preserves the two-series API.
4. `main.build_market_snapshot` computes the financial indicators for that single aligned set.
5. The terminal and Dash present the same snapshot contract.

The source is `bloomberg` (APPROVED_SAMPLE, default) or `yahoo` (remote retrieval).
The earlier CSV/JSON stage remains available through `src/legacy_td07.py`.

## Canonical rows

| Field | Type | Validation |
|---|---|---|
| date | str | Real calendar date in YYYY-MM-DD format; no duplicates in a series |
| ticker | str | Expected canonical ticker, AAPL, TSLA, BRK-B or SP500 |
| open, high, low, close | float | Finite, positive; open and close within low/high |
| volume | int | Finite, non-negative whole number |

Source-specific field names and identifiers never reach the financial formulas.
Incomplete observations cause a visible error; they are not fabricated or silently
replaced by a local source.

## Shared snapshot contract

`build_market_snapshot(provider="bloomberg")` returns the existing keys:

- `provider`, `lookback`, `interval`;
- `instrument` and `benchmark` metadata;
- `instrument_return`, `benchmark_return`, `relative_performance`;
- `instrument_base_100` and `benchmark_base_100`.

Each base-100 point has `date`, `ticker` and `value`. Both series have exactly
the same dates and start at 100. At least two common observations are required
at application level. Isolated analytics still define a single-observation
return as zero.

The default CORE JSON preserves its original key set. The optional
`view="growth-value"` uses TSLA as `instrument`, BRK-B as `peer` and SP500 as
`benchmark`. It adds `peer_return`, `peer_relative_performance` and `peer_base_100`.
Both stocks use the same benchmark return. All three are acquired from Yahoo
using one `period` and a daily interval. Yahoo maps SP500 to `^GSPC`.

Dash and the human-readable terminal request `include_risk=True`. The growth
view always includes the risk block for each role, including in JSON.
Each block contains annualized volatility, maximum drawdown and three arrays
aligned with the dates of the corresponding base-100 rows. The first daily
return is null. A single observed return has no sample standard deviation.

## Dashboard

`create_app(snapshot=None, provider="bloomberg", view="core", period="1mo")` builds an isolated Dash app.
A supplied snapshot permits deterministic UI validation without provider calls.

Initial acquisition and explicit refresh share one acquisition boundary.
The snapshot lives in a browser-session `dcc.Store`; changing theme or chart renders
that snapshot without refetching or recalculating it. No writable global snapshot
is shared between users. The source selector applies only when **Load comparison**
is pressed. A failed refresh clears the stale result and displays an error.

The chart and labels use instrument metadata rather than hardcoded legend values.
CSS lives locally in `src/assets/marketpulse.css`.

The module preserves `dashboard.app` for existing tests/WSGI use, using only
the offline sample by default. Importing `main` is silent and performs no acquisition.

## Validation

`bash scripts/run_tests.sh` compiles the source and executes the offline suite.
Real remote retrieval and individual assessment evidence have separate checks.
