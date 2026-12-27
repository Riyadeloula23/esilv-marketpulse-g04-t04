# Financial methodology

## Scope

The course view compares Apple (AAPL) with the S&P 500 (SP500, Yahoo
`^GSPC`) over one month. Growth vs Value adds a separate study of Tesla
(TSLA) and Berkshire Hathaway class B (BRK-B) against that same index.
They are illustrative companies. Two stocks cannot establish a general
growth or value factor premium.

## Calculations

| Indicator | Formula | Interpretation |
|---|---|---|
| Period return | (P_last / P_first − 1) × 100 | Percentage price change |
| Base 100 | (P_t / P_first) × 100 | Comparable evolution from 100 |
| Relative performance | R_instrument − R_benchmark | Spread in percentage points |
| Daily return | 100 × (P_t / P_previous − 1) | Change from previous common close |
| Cumulative return | 100 × (P_t / P_first − 1) | Change since the first common date |
| Annualized volatility | Sample standard deviation of daily returns × √252 | Annualized dispersion in % |
| Drawdown | 100 × (P_t / max(P_0 ... P_t) − 1) | Loss from the running closing peak |
| Maximum drawdown | Minimum drawdown over the window | Deepest observed loss, signed % |

For example, +6.48% versus +2.15% gives approximately +4.33 **percentage points**,
not a +4.33% relative growth ratio. The exact difference is calculated before
rounding either return.

## Data handling

- Normalize complete OHLCV observations before analysis.
- Reject invalid/duplicate dates and non-finite or non-positive prices.
- Sort and retain only dates shared by every selected series. A missing day in BRK-B also drops that date from TSLA and the index.
- Use the first and last **common** closes for every period return.
- Require two common closes. Volatility needs at least three, otherwise the UI displays N/A.
- A return spanning a missing session covers the gap. The 252-session annualization is an approximation when gaps occur.
- Never fill absent market observations or combine providers within a snapshot.
- Keep full precision until terminal/chart presentation.

## Sample and external data

The Bloomberg-stage APPROVED_SAMPLE is the instructor-approved fallback fixture,
with illustrative values from 1–30 September 2026. It is not certified Bloomberg
historical output and is not live Bloomberg connectivity.

Yahoo accepts `1mo`, `3mo`, `6mo`, `1y` or `5y` with `interval="1d"` and `auto_adjust=False`.
Only Close-based price performance is measured; dividends are not reinvested.
Do not interpret the result as total shareholder return.

A Yahoo request describes the provider lookback. The actual aligned
date range and observation count are displayed and may be narrower.

Daily observations are historical data, not a real-time feed. Historical
performance does not predict future returns. There is no trading advice or
risk model in the common CORE.
