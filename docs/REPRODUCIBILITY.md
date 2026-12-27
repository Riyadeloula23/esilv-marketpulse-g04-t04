# Reproducible execution

## Supported environment

Python 3.12 and Git. The default application path requires no market-data service
after package installation. Always use an isolated virtual environment.
To test PR #11 before integration, run `git switch codex/marketpulse-quality-20261224`
after the `cd` step.

```bash
git clone https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04.git
cd esilv-marketpulse-g04-t04
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
bash scripts/run_tests.sh
python -m ruff check .
python -m ruff format --check .
python src/main.py
python src/dashboard.py
```

On Windows PowerShell use `.venv\Scripts\Activate.ps1` and
`python -m pytest -q` instead of the Bash helper.

Open http://127.0.0.1:8050. In Codespaces, use the Ports panel to open 8050.
If forwarding requires it, start with `python src/dashboard.py --host 0.0.0.0`.
Debug mode remains disabled. This is a classroom development server.

## Dependencies

[requirements.txt](../requirements.txt) pins the direct runtime and validation
dependencies. [requirements-lock.txt](../requirements-lock.txt) constrains all
transitive packages to the validated environment versions. The constraints do
not install unused packages. No Bloomberg proprietary package is required for
APPROVED_SAMPLE.

## Application modes

| Command | Expected result |
|---|---|
| `python src/main.py` | APPROVED_SAMPLE; +6.48%, +2.15%, +4.33 pts |
| `python src/main.py --json` | Machine-readable shared snapshot |
| `python src/main.py --provider yahoo` | Remote AAPL/SP500 comparison, or an explicit error |
| `python src/dashboard.py` | Sample dashboard at port 8050 |
| `python src/dashboard.py --provider yahoo` | Yahoo dashboard, or a recoverable error panel |
| `python src/dashboard.py --provider yahoo --view growth-value --period 1y` | Tesla, Berkshire Hathaway and the S&P 500 for one year |
| `python src/main.py --provider yahoo --view growth-value --period 1y --json` | Three-series snapshot with risk paths |
| `python src/legacy_td07.py` | Earlier CSV/JSON comparison |

Data and asset paths resolve relative to the source files, so absolute entry-point
paths also work from another working directory.

## External validation

`python scripts/check_yahoo.py` makes real network requests. It is deliberately
excluded from offline tests and CI because availability is outside the project.
The CLI now exposes that same provider through `--provider yahoo`.

If Yahoo fails, report the actual failure. Do not silently substitute sample
data. Bloomberg LIVE is not implemented; calling the adapter with `mode="LIVE"`
raises an explicit error.

## Assessment evidence

A successful automated test run is not an individual reproducibility screenshot.
Capture the clean-environment installation and both running applications using
the official filenames in the checkpoint contract. A failed installation must
not be presented as a successful clean run.

See [release review](RELEASE_REVIEW.md) for what was checked and what remains.
