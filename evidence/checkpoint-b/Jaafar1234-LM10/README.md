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
- [02_code_review.png](02_code_review.png) shows the comment on [PR #11](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/11#pullrequestreview-6531684059).
- [03_yahoo_market_data.png](03_yahoo_market_data.png) shows the Yahoo data.
- [04_instrument_benchmark.png](04_instrument_benchmark.png) shows the 21 dates the two series shared in the [27 December rerun](../../PROVENANCE.md).

## Code review

On 28 December, Jaafar [commented on Riyad's CI changes](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/11#pullrequestreview-6531684059).
The workflow runs on pushes to all branches and on pull requests. Pushing
another commit to a branch with an open PR can trigger both runs. The review
suggested keeping the pull request checks and limiting push checks to `main`.
