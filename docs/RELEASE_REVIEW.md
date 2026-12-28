# MarketPulse release review · 27 December 2026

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
| Individual file check | 11/11 for Riyadeloula23, 10/11 for Jaafar1234-LM10 and 7/11 for ACAPIT04 |

The Linux launcher and missing-data changes were tested in a new Python
3.12.16 environment on top of `6b650c5`. The linked GitHub Actions run covers
the earlier PR revision. The additional 13 tests were run locally.

The one-year retrieval contained 251 common closes between 26 December 2025
and 24 December 2026. Other windows are covered by deterministic tests.
Remote results vary by retrieval date. The [earlier Yahoo log](validation/yahoo-remote.txt)
was recorded on 24 December.

## Remaining team work

A teammate should review PR #11 before integration. No duplicate PR is required.
The team is missing four required files for Armand and one for Jaafar. Existing
screenshots also require individual content review. See the [status matrix](../evidence/STATUS.md),
[capture provenance](../evidence/PROVENANCE.md) and [demonstration guide](DEMO_GUIDE.md).

The new captures for Riyadeloula23 and Jaafar1234-LM10 are AI-assisted recovery and validation
runs. They do not establish that the student ran the commands without help.
The instructor assesses individual understanding and acceptance of recovery
evidence. The [official requirements](04_CHECKPOINTS_AND_EVIDENCE.md) govern.
