# Validation

Install `requirements.txt` inside a Python 3.12 environment, then run:

```bash
bash scripts/run_tests.sh
python -m ruff check .
python -m ruff format --check .
python -m pip check
```

The Bash helper compiles `src` and runs `python -m pytest -q`.
The suite also retains the original TD07 executable assertion checks.

Coverage includes sample/reference equality, financial formulas and precision,
alignment, non-mutating chronological sorting, duplicate/invalid dates,
invalid prices/volumes, Yahoo normalization and failure responses, provider
selection, terminal/snapshot consistency, execution outside the project directory,
Dash HTTP endpoints and actual refresh/theme callbacks.
[Growth vs Value](test_growth_value.py) also checks three-way calendar alignment,
all five periods, Yahoo symbols, sample volatility, recovery from drawdowns,
CLI/chart consistency and a partial download failure.

The ordinary suite is deterministic and offline. Yahoo tests use controlled
responses and cannot establish successful external connectivity.

Run `python scripts/check_yahoo.py` or `python src/main.py --provider yahoo`
separately for a genuine remote test. Check assessment file completeness with
`python scripts/check_evidence.py`; that command intentionally fails when
required evidence is missing.
