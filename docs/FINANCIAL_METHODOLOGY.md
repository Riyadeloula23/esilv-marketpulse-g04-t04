# Financial methodology

## Scope

Compare Apple (AAPL) with the S&P 500 (canonical SP500, Yahoo symbol ^GSPC).
Both use one month of daily observations and the same common date intersection.

## Calculations

| Indicator | Formula | Interpretation |
|---|---|---|
| Period return | (P_last / P_first − 1) × 100 | Percentage price change |
| Base 100 | (P_t / P_first) × 100 | Comparable evolution from 100 |
| Relative performance | R_instrument − R_benchmark | Spread in percentage points |

For example, +6.48% versus +2.15% gives approximately +4.33 **percentage points**,
not a +4.33% relative growth ratio. The exact difference is calculated before
rounding either return.

## Data handling

- Normalize complete OHLCV observations before analysis.
- Reject invalid/duplicate dates and non-finite or non-positive prices.
- Sort and retain only dates common to both series.
- Use the first and last **common** closes for both returns.
- Require two common observations in the application.
- Never fill absent market observations or combine providers within a snapshot.
- Keep full precision until terminal/chart presentation.

## Sample and external data

The Bloomberg-stage APPROVED_SAMPLE is the instructor-approved fallback fixture,
with illustrative values from 1–30 September 2026. It is not certified Bloomberg
historical output and is not live Bloomberg connectivity.

Yahoo requests `period="1mo"`, `interval="1d"`, `auto_adjust=False`.
Only Close-based price performance is measured; dividends are not reinvested.
Do not interpret the result as total shareholder return.

A one-month Yahoo request describes the provider lookback. The actual aligned
date range and observation count are displayed and may be narrower.

Daily observations are historical data, not a real-time feed. Historical
performance does not predict future returns. There is no trading advice or
risk model in the common CORE.
