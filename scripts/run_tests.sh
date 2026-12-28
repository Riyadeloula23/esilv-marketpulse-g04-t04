#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."
interpreter=${MARKETPULSE_PYTHON:-python}
"$interpreter" -m compileall -q src
exec "$interpreter" -m pytest -q
