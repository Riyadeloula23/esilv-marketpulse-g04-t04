# MarketPulse — G04 / T04

A Python application comparing **Apple (AAPL)** with the **S&P 500 (SP500)** over
one month of daily observations. Both the terminal and the Dash dashboard consume
one shared application snapshot.

Built for ESILV A4 · MESIFI472326 · Python, Git, Linux.

## Quick start

Use **Python 3.12**. From the repository root:

```bash
git clone https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04.git
cd esilv-marketpulse-g04-t04
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/main.py
python src/dashboard.py
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.
Open [http://127.0.0.1:8050](http://127.0.0.1:8050).
In Codespaces, open the forwarded port 8050; use `--host 0.0.0.0` if needed.

The default uses the approved historical teaching sample and needs no external
data service after installation. Versions, including transitive dependencies,
are constrained by [requirements-lock.txt](requirements-lock.txt).

## Choose the data source

| Mode | Terminal | Dashboard | Meaning |
|---|---|---|---|
| Bloomberg stage | `python src/main.py` | `python src/dashboard.py` | Local **APPROVED_SAMPLE**, not live Bloomberg |
| Yahoo Finance | `python src/main.py --provider yahoo` | `python src/dashboard.py --provider yahoo` | Actual remote historical retrieval |
| CSV teaching stage | `python src/legacy_td07.py` | — | Original CSV/JSON learning path |

The dashboard also offers a source selector and **Load comparison** button.
Selecting a source alone does not fetch it. Loading a new comparison acquires one
instrument series and one benchmark series. Switching Dark/Light uses the existing
snapshot and performs no network request.

A provider failure produces an explicit error. The application never labels a
local sample as a successful Yahoo retrieval or live Bloomberg connection.
A failed dashboard refresh clears the old comparison so stale figures cannot be
mistaken for the newly selected source.

Export the same result used by the dashboard:

```bash
python src/main.py --json
python src/main.py --provider yahoo --json
```

## Financial methodology

Only **common dates**, in chronological order, enter the comparison.

| Indicator | Formula | Unit |
|---|---|---|
| Period return | `(last close / first close - 1) × 100` | % |
| Base 100 | `current close / first common close × 100` | Index |
| Relative performance | `instrument return - benchmark return` | Percentage points |

The approved sample contains 21 common observations from **2026-09-01 to
2026-09-30**. Expected results: AAPL **+6.48%**, S&P 500 **+2.15%**, relative
performance **+4.33 points**. These are illustrative teaching values.

Yahoo uses `period="1mo"`, `interval="1d"`, and `auto_adjust=False` for both
assets. Results are Close-based price returns, not dividend-reinvested total
returns. Remote values and observation dates change over time.

Empty series, invalid prices, duplicate dates and inconsistent OHLCV rows are
rejected. The application requires at least two common observations. No missing
observation is interpolated. Calculations retain precision; rounding is presentation only.

See [financial methodology](docs/FINANCIAL_METHODOLOGY.md).

## Architecture

| File | Responsibility |
|---|---|
| [analytics.py](src/analytics.py) | Alignment and provider-independent financial calculations |
| [providers](src/providers) | Acquisition, normalization and canonical OHLCV validation |
| [main.py](src/main.py) | `build_market_snapshot(provider)` and terminal presentation |
| [dashboard.py](src/dashboard.py) | Dash UI, provider refresh, theme and Plotly chart |
| [assets](src/assets/marketpulse.css) | Responsive local styling; no external font or CDN dependency |

Canonical rows contain `date, ticker, open, high, low, close, volume`.
The original shared snapshot keys remain unchanged. The dashboard does not call
providers directly or duplicate financial calculations.

See [architecture](docs/ARCHITECTURE.md) and
[Bloomberg mapping](docs/BLOOMBERG_FIELD_MAPPING.md).

## Validation

```bash
bash scripts/run_tests.sh
python -m ruff check .
python -m ruff format --check .
python -m pip check
```

The test suite runs offline, including controlled Yahoo failure/normalization
tests and real HTTP requests to Dash callbacks. Mocked provider tests are not
evidence of successful remote retrieval.

To check the real Yahoo service separately:

```bash
python scripts/check_yahoo.py
```

See [reproducibility](docs/REPRODUCIBILITY.md) and [tests](tests/README.md).
The existing GitHub Actions workflow runs lint, formatting and validation on PRs.

## Team, demonstration and submission

- [Repository layout](docs/REPOSITORY_LAYOUT.md)
- [Evidence status](evidence/STATUS.md)
- [Team](TEAM.md)
- [Demonstration guide](docs/DEMO_GUIDE.md)
- [Release review and outstanding evidence](docs/RELEASE_REVIEW.md)
- [Official checkpoint requirements](docs/04_CHECKPOINTS_AND_EVIDENCE.md)
- [Learning notebooks](notebooks/README.md)

Check evidence files independently of technical tests:

```bash
python scripts/check_evidence.py
python scripts/check_evidence.py --student Riyadeloula23 --checkpoint b --checkpoint c
```

This checks filenames, non-empty READMEs and PNG signatures. It cannot certify
screenshot content, authorship, genuine review or understanding. Missing evidence
is reported as incomplete and is not included in the offline test gate.

**Technical validation and completed assessment evidence are separate.** Some
required individual captures are still missing; see the release review.
