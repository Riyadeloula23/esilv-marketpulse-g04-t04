#!/usr/bin/env bash
# Launch MarketPulse from any directory without changing the caller's environment.
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."

usage() {
    cat <<'HELP'
Usage: bash scripts/run.sh [setup|check|cli|dashboard] [application options]
  setup       Create or reuse .venv with Python 3.12 and install pinned packages.
  check       Check packages, formatting, offline tests and the sample CLI.
  cli         Print a comparison. Add --json for machine-readable output.
  dashboard   Start Dash on 127.0.0.1:8050 (default).
Example: bash scripts/run.sh dashboard --provider yahoo --view growth-value --period 1y
HELP
}

fail() {
    printf 'MarketPulse: %s\n' "$1" >&2
    exit 2
}

require_python() {
    "$1" -c 'import sys; sys.exit(sys.version_info[:2] != (3, 12))' ||
        fail "Python 3.12 is required. Check $1 --version and the installation guide."
}

action=${1:-dashboard}
if (( $# )); then
    shift
fi
case "$action" in
    -h|--help|help) usage; exit 0 ;;
    setup|check) (( $# == 0 )) || fail "$action takes no arguments." ;;
    cli|dashboard) ;;
    *) usage >&2; exit 2 ;;
esac

if [[ $action == setup && ! -e .venv ]]; then
    interpreter=${MARKETPULSE_PYTHON:-python3.12}
    if [[ -z ${MARKETPULSE_PYTHON:-} ]] && ! command -v python3.12 >/dev/null; then
        interpreter=python3
    fi
    require_python "$interpreter"
    "$interpreter" -m venv .venv
fi

venv_python="$PWD/.venv/bin/python"
[[ -f .venv/pyvenv.cfg && -x "$venv_python" ]] ||
    fail "Missing or incomplete project environment. Run bash scripts/run.sh setup first."
require_python "$venv_python"
case "$action" in
    setup)
        "$venv_python" -m pip install -q -r requirements.txt
        "$venv_python" -m pip check
        "$venv_python" -c 'import dash, plotly, yfinance'
        printf 'MarketPulse is installed. Run bash scripts/run.sh check or bash scripts/run.sh dashboard.\n'
        ;;
    check)
        "$venv_python" -m pip check
        "$venv_python" -m ruff check .
        "$venv_python" -m ruff format --check .
        MARKETPULSE_PYTHON="$venv_python" bash scripts/run_tests.sh
        "$venv_python" src/main.py
        ;;
    cli) exec "$venv_python" src/main.py "$@" ;;
    dashboard) exec "$venv_python" src/dashboard.py "$@" ;;
esac
