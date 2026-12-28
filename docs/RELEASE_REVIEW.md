# MarketPulse release review · 28 December 2026

[PR #11](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/11)
preserves Apple versus the S&P 500 for the required one-month course case.
The additional Growth vs Value view compares Tesla and Berkshire Hathaway
against the S&P 500 over five selectable daily windows. Comparisons use
one intersection of all dates. A failed refresh removes stale results.
The default sample can be used without a network connection after installation.

## Validation

| Check | Result |
|---|---|
| Offline tests | 84 tests and 31 subtests passed locally, including 13 new missing-data cases |
| Python 3.12 | Compilation and `pip check` passed |
| Ruff | Lint and formatting passed |
| [GitHub Actions](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/actions/runs/52178152042) | Both PR jobs passed for application and workflow revision `2d9b1c8` |
| Clean run | Verified local Git mirror, fresh clone, empty venv, terminal and Dash on port 8050 |
| Default teaching data | 21 observations, AAPL +6.48%, S&P 500 +2.15%, difference +4.33 points |
| Remote Yahoo | One-month AAPL/SP500 and [one-year TSLA/BRK-B/SP500](validation/growth-value.png) succeeded |
| Chromium | Verified light and dark themes, responsive chart after refresh, all four plots and recovery from a simulated provider failure |
| Individual file check | 11/11 for Riyadeloula23, 11/11 for Jaafar1234-LM10 and 7/11 for ACAPIT04 |

[PR #12](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/12) adds the Linux launcher and
13 missing-data tests on top of `6b650c5`. They ran locally in a clean Python
3.12.16 environment. [GitHub Actions](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/actions/runs/52311089866)
also passed both jobs for commit `3dd73ff`.

The one-year retrieval contained 251 common closes between 26 December 2025
and 24 December 2026. Other windows are covered by deterministic tests.
Remote results vary by retrieval date. The [earlier Yahoo log](validation/yahoo-remote.txt)
was recorded on 24 December.

## Remaining team work

Jaafar [commented on PR #11](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/11#pullrequestreview-6531684059) about duplicate CI runs.
The team still needs to review PR #12 and discuss the CI suggestion.
Armand has four screenshots left to add. See the [file list](../evidence/STATUS.md),
[capture provenance](../evidence/PROVENANCE.md) and [demonstration guide](DEMO_GUIDE.md).

The new captures for Riyadeloula23 and Jaafar1234-LM10 are AI-assisted recovery and validation
runs. They do not establish that the student ran the commands without help.
The instructor assesses individual understanding and acceptance of recovery
evidence. The [official requirements](04_CHECKPOINTS_AND_EVIDENCE.md) govern.
