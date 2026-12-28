# Running the tests

From the project folder on Linux or in Codespaces, run

```bash
bash scripts/run.sh setup
bash scripts/run.sh check
```

Setup installs the dependencies. After that, the checks run offline.
To run them separately, activate the environment first.

```bash
source .venv/bin/activate
python -m pip check
python -m ruff check .
python -m ruff format --check .
bash scripts/run_tests.sh
```

The last command compiles `src` and runs Pytest, including the TD07 checks.
The [dashboard tests](test_runtime_regressions.py) send requests to Dash and
check what happens when the user changes the theme or a download fails.
The [Growth vs Value tests](test_growth_value.py) cover all five
periods and check that the dates, chart and terminal results agree.

## Missing prices

To run just the 13 cases in [test_missing_data.py](test_missing_data.py),
use the following command after activating the environment.

```bash
python -m pytest -q tests/test_missing_data.py
```

We build small tables in memory so the tests can remove a value without
changing any of the original files.

- One test adds a very low price on a date the index doesn't have.
  It should have no effect on the return or maximum drawdown.
- A missing or invalid Yahoo timestamp should produce an error with the
  ticker. A missing price or volume should also stop the comparison.
- A missing field in the sample should produce an error naming that field.
  An empty index series should fail too. Zero volume is valid.

## Checks outside Pytest

Run `python scripts/check_yahoo.py` to make a real request for Apple and the
S&P 500. The offline tests use fixed responses, so they still run when Yahoo
is down.

Run `python scripts/check_evidence.py` to list missing checkpoint files.
This returns exit code 1 if any are missing.
