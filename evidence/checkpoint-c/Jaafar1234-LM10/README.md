# Checkpoint C · Running the app

Jaafar Chagaf · [@Jaafar1234-LM10](https://github.com/Jaafar1234-LM10) · G04 / T04

## Contribution

In [PR #6](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/6), commit [a20a0bb](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/commit/a20a0bb56acf73bd8ea9122aa9daf29856daf182)
moved the terminal and dashboard to the same set of results. The branch was
`feature/jaafar-contributions` and the target was `feature/final-integration`.

One issue with checking the two views separately is that a new download can
change the prices between runs. The [consistency test](../../../tests/test_snapshot_consistency.py)
uses the same sample every time. For Apple, the base 100 line must finish
at 106.48 when the return is 6.48%. The [import test](../../../tests/test_import_safety.py)
also checks that importing `main` doesn't print anything.

## Clean run

The [27 December rerun](../../PROVENANCE.md) used a fresh Linux clone at
`6b650c5` with the launcher and missing-data changes applied. Setup created
a new Python 3.12.16 environment. The terminal and Dash both showed a 6.48%
gain for Apple and 2.15% for the index across 21 common dates.

```bash
bash scripts/run.sh setup
bash scripts/run.sh check
bash scripts/run.sh dashboard
```

Open port 8050 and compare the cards with the terminal output.
See the [setup guide](../../../docs/REPRODUCIBILITY.md) for the full steps.

## Screenshots

- [01_final_market_data.png](01_final_market_data.png) shows the tests and the sample output.
- [02_dash_dashboard.png](02_dash_dashboard.png) shows both lines and their returns.
- [03_final_pull_request.png](03_final_pull_request.png) shows PR #6.
- [04_reproducible_run.png](04_reproducible_run.png) shows the installation and Dash startup.

The terminal and dashboard captures come from an AI-assisted run. The PR
screenshot records the original contribution.
