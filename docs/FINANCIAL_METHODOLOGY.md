# MarketPulse Financial Methodology

## Instrument and benchmark

- Instrument: Apple (AAPL)
- Benchmark: S&P 500 (SP500)
- Lookback: one month
- Frequency: daily

## Period return

Return = (final close / initial close - 1) * 100

## Relative performance

Relative performance = instrument return - benchmark return

The result is expressed in percentage points.

## Base-100 comparison

Base 100 = current close / initial close * 100

Both series start at 100 on their first common date.

## Date alignment

Only common observation dates are retained.

## Limitations

Historical performance does not predict future returns.

APPROVED_SAMPLE represents teaching reference data,
not live Bloomberg connectivity.
