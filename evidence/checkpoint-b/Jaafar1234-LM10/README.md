# Checkpoint B · Market data and code review

Jaafar Chagaf · [@Jaafar1234-LM10](https://github.com/Jaafar1234-LM10) · G04 / T04

## Contribution

[PR #6](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/6) merged `feature/jaafar-contributions` into `feature/final-integration`.
Commit [7705553](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/commit/770555335e3859802cc1c9b0ac1d8173fb351f05)
added [check_yahoo.py](../../../scripts/check_yahoo.py) to fetch Apple
and the S&P 500 for one month.

The index has different names in the two sources. Yahoo expects `^GSPC`,
while the sample uses `SP500`. Once the provider converts the symbol, the
same code can compare the closing prices. The script also checks that
both series start at 100 on their first common date.

## Screenshots

- [01_pull_request.png](01_pull_request.png) shows PR #6.
- [03_yahoo_market_data.png](03_yahoo_market_data.png) shows the Yahoo data.
- [04_instrument_benchmark.png](04_instrument_benchmark.png) shows the 21 dates the two series shared in the [27 December rerun](../../PROVENANCE.md).

## Code review

The peer review and its screenshot are still pending. The review on PR #6
was written by Riyad. This checkpoint calls for a review by Jaafar on a
teammate's pull request.
