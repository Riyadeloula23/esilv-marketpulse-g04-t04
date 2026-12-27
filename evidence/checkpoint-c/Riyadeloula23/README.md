# Checkpoint C — Riyad Belaghlid

## Student

- Name: Riyad Belaghlid
- GitHub: [@Riyadeloula23](https://github.com/Riyadeloula23)
- Project: MarketPulse — G04 / T04

## Verified contribution

- Pull Request: [#9](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/9)
- Branch: `feature/recover-individual-evidence` → `main`
- Existing commit: [b842a6e](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/commit/b842a6e90d33e46dcb9639197e5befa72c269abb)
- Work visible in the repository: Integration of individual evidence and testing documentation into the team release.

Review performed: [approval of Jaafar’s PR #6](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/6#pullrequestreview-6268023994), with the comment “Validated the financial snapshot, provider tests and dashboard integration.”

## Main technical difficulty

Release evidence is collected from several contributors and environments. Integration must preserve each person’s authorship, distinguish real provider results from sample results, and document a reproducible installation path.

This description is grounded in the linked contribution. Be ready to explain your own implementation and execution steps during validation.

## Application evidence

[PR #11](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/11)
adds the [Growth vs Value comparison](../../../docs/validation/growth-value.png)
and the automated checks. The default retains AAPL and SP500 with one month of
daily prices. The optional view compares TSLA and BRK-B against SP500 on
the intersection of all three calendars.

An AI-assisted clean run on 27 December 2026 used a fresh Git clone of the
verified local mirror, Python 3.12.16 and an empty virtual environment.
The application and workflow revision was `2d9b1c8`. Installing from the pinned
requirements, `python -m pip check`, `python src/main.py` and
`python src/dashboard.py` succeeded. The two applications displayed the
same sample results. Chromium opened the running Dash app on port 8050.
The [older clean-run log](reproducible_run.txt) predates this validation.

## Files present

- [01_final_market_data.png](01_final_market_data.png)
- [02_dash_dashboard.png](02_dash_dashboard.png)
- [03_final_pull_request.png](03_final_pull_request.png)
- [04_reproducible_run.png](04_reproducible_run.png)

## Missing required files

All four files are present. The original merged PR #9 remains the collaborative evidence. The new PR #11 requires a teammate’s review.

## Source and capture notes

See [the evidence status](../../STATUS.md), [provenance](../../PROVENANCE.md) and [the official contract](../../../docs/04_CHECKPOINTS_AND_EVIDENCE.md). PR captures taken on 24 December show existing historical GitHub records; no PR, review or contribution was created for these screenshots.
