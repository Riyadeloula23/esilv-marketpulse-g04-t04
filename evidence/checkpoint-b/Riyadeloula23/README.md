# Checkpoint B — Riyad Belaghlid

## Student

- Name: Riyad Belaghlid
- GitHub: [@Riyadeloula23](https://github.com/Riyadeloula23)
- Project: MarketPulse — G04 / T04

## Verified contribution

- Pull Request: [#4](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/4)
- Branch: `feature/yahoo-provider` → `main`
- Existing commit: [0016a90](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/commit/0016a9018b978f4915671f25d0318b61b95922d1)
- Work visible in the repository: Yahoo Finance provider and common instrument/benchmark data acquisition.

Review performed: [approval of Jaafar’s PR #6](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/6#pullrequestreview-6268023994), with the comment “Validated the financial snapshot, provider tests and dashboard integration.”

## Main technical difficulty

Yahoo uses provider-specific identifiers and tabular types. The adapter maps ^GSPC to SP500 and normalizes OHLCV rows so that the financial calculations remain independent of Yahoo.

This description is grounded in the linked contribution. Be ready to explain your own implementation and execution steps during validation.

## Files present

- [01_pull_request.png](01_pull_request.png)
- [02_code_review.png](02_code_review.png)
- [03_yahoo_market_data.png](03_yahoo_market_data.png)
- [04_instrument_benchmark.png](04_instrument_benchmark.png)

## Missing required files

All four required files are present.

## Source and capture notes

The refreshed 04 capture records a real Yahoo retrieval from the one-month CORE CLI at `2d9b1c8` on 27 December 2026. This AI-assisted recheck uses the same dates for both assets. The earlier capture is archived under `supplementary`. 03 remains the original Yahoo evidence.

See [the evidence status](../../STATUS.md), [provenance](../../PROVENANCE.md) and [the official contract](../../../docs/04_CHECKPOINTS_AND_EVIDENCE.md). PR captures taken on 24 December show existing historical GitHub records; no PR, review or contribution was created for these screenshots.
