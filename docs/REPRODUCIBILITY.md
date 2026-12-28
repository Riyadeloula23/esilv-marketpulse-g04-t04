# Running MarketPulse on a new machine

## Linux or Codespaces

We used Python 3.12 with `venv`, Git and Bash. The first install needs
internet access. If you're already in Codespaces, skip the clone step.

```bash
git clone https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04.git
cd esilv-marketpulse-g04-t04
```

While the launcher is under review, use the branch that contains
`scripts/run.sh`. You can check the current branch with `git status -sb`.

```bash
bash scripts/run.sh setup
bash scripts/run.sh check
bash scripts/run.sh dashboard
```

**Setup** creates or reuses `.venv`, installs the packages from
[requirements.txt](../requirements.txt) and checks that Dash, Plotly and
yfinance import correctly. The [lock file](../requirements-lock.txt) pins
the versions. The script uses this environment automatically.

**Check** runs `pip check`, Ruff, compilation and the offline tests.
It then prints the example from class. Look for 21 dates between 1 and
30 September 2026. Apple should show **+6.48%** and the S&P 500 **+2.15%**.

**Dashboard** starts the app at [localhost:8050](http://127.0.0.1:8050).
In Codespaces, open port **8050** under **Ports**. Both lines should
start at 100 and the returns should match the terminal. Stop the server
with **Ctrl+C**.

## Other ways to run it

```bash
bash scripts/run.sh cli --json
.venv/bin/python src/legacy_td07.py
bash scripts/run.sh cli --provider yahoo
bash scripts/run.sh dashboard --provider yahoo --view growth-value --period 1y
```

The first two commands use the local files. The last two need a connection
to Yahoo. Run `.venv/bin/python scripts/check_yahoo.py` to see the first
and last rows returned for each symbol. See the [data notes](../data/README.md)
and [tests](../tests/README.md) for what happens when a row is missing.

## Common problems

| Problem | What to try |
|---|---|
| Wrong Python version | Check `python3.12 --version`. For a custom path, run `MARKETPULSE_PYTHON=/path/to/python3.12 bash scripts/run.sh setup` in a fresh checkout. |
| Setup cannot create `.venv` | Check that the Python 3.12 venv package is installed. Move any incomplete environment aside before trying again. |
| Permission denied | Keep the `bash` prefix when launching the script. It also works if a browser upload drops the executable bit. |
| Port 8050 is busy | Run `bash scripts/run.sh dashboard --port 8051`. If Codespaces needs a bind address, add `--host 0.0.0.0` and keep the port private. |
| Yahoo is down | Save the error and try again later. You can still open **Apple · Sample** offline. |

## Windows PowerShell

The same Python files can run without Bash.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe -m ruff format --check .
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe src/main.py
.\.venv\Scripts\python.exe src/dashboard.py
```

## Checkpoint C

Start with a fresh checkout and no existing `.venv`. Keep the Python
version, installation commands, sample results and Dash startup visible
for the [clean run screenshot](04_CHECKPOINTS_AND_EVIDENCE.md).
