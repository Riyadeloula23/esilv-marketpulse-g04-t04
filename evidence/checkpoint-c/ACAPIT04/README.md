# Checkpoint C — Armand Capitini

## Student

- Name: Armand Capitini
- GitHub: [@ACAPIT04](https://github.com/ACAPIT04)
- Project: MarketPulse — G04 / T04

## Verified contribution

- Pull Request: [#5](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/5)
- Branch: `test/armand-observation-dates` → `main`
- Existing commit: [b0bde8b](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/commit/b0bde8bc298ba1c3178686bde3a1ebb0d8d350f2)
- Work visible in the repository: Validation of chronological observation dates in the final integration period.

Review performed: [approval of Riyad’s PR #9](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/9#pullrequestreview-6268908573). The approval has no explanatory body; be prepared to explain what was checked.

## Main technical difficulty

The order of provider observations cannot be assumed. The chronological-observation test checks that alignment produces dates in order for both series.

This description is grounded in the linked contribution. Be ready to explain your own implementation and execution steps during validation.

## Application evidence

The existing runtime captures show Bloomberg stage — APPROVED_SAMPLE, AAPL versus S&P 500, one month and daily frequency. They document the previous application version. Refresh the final application captures after updating to the delivered version.

PR #5 proves authorship and a merge, but no submitted peer review is recorded for that PR. Confirm the late-stage review requirement against the real team history. The previous failed virtual-environment capture remains [supplementary material](../../supplementary/ACAPIT04/reproducibility_error.png).

## Files present

- [01_final_market_data.png](01_final_market_data.png)
- [02_dash_dashboard.png](02_dash_dashboard.png)
- [03_final_pull_request.png](03_final_pull_request.png)

## Missing required files

- `04_reproducible_run.png`

## Source and capture notes

See [the evidence status](../../STATUS.md), [provenance](../../PROVENANCE.md) and [the official contract](../../../docs/04_CHECKPOINTS_AND_EVIDENCE.md). PR captures taken on 24 December show existing historical GitHub records; no PR, review or contribution was created for these screenshots.
