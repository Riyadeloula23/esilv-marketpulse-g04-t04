# Bloomberg Field Mapping

## Access mode

APPROVED_SAMPLE

Source: data/sample/bloomberg_reference_sample.json
Reference: [approved fallback sample](../data/sample/bloomberg_reference_sample.json)
Live connectivity: not demonstrated.

## Market instruments

| Role | Canonical ticker | Bloomberg identifier |
|---|---|---|
| Instrument | AAPL | AAPL US Equity |
| Benchmark | SP500 | SPX Index |

## Field mapping

| MarketPulse field | Source field | Type |
|---|---|---|
| date | observation_date | str |
| ticker | canonical_ticker | str |
| open | open_value | float |
| high | high_value | float |
| low | low_value | float |
| close | close_value | float |
| volume | volume_value | int |

These are teaching wrapper keys, not Bloomberg LIVE field mnemonics.

## TD10 handoff

- Access mode: APPROVED_SAMPLE
- Instrument identifier: AAPL US Equity
- Benchmark identifier: SPX Index
- Date representation: YYYY-MM-DD
- Input structure: JSON series containing observations
- Missing fields: verify against the approved sample
- Normalization: preserve AAPL and SP500 canonical tickers
- Convert OHLC values to float and volume to int
- Expected canonical reference:
  data/sample/bloomberg_reference_expected.json
- No live Bloomberg connectivity is claimed.


## Canonical data validation

| Field | Python type |
|---|---|
| date | str |
| ticker | str |
| open | float |
| high | float |
| low | float |
| close | float |
| volume | int |

- Dates use YYYY-MM-DD format.
- Canonical tickers are AAPL and SP500.
- Bloomberg identifiers are AAPL US Equity and SPX Index.
- Provider identifiers remain in the provider layer.
- Missing observations must not be fabricated.
- Analytics remain independent of the provider.
- APPROVED_SAMPLE does not demonstrate live connectivity.
