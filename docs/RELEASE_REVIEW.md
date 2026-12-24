# Release review — 24 December 2026

## Scope and status

This review covers application correctness, offline reproducibility, documentation
and submission-file completeness. It does **not** certify individual screenshot
content, genuine peer review or oral understanding.

The original 35 tests passed before the changes. The expanded suite contains
60 tests, plus parametrized subtests and the original TD07 assertion checks.
Validation results are recorded below rather than treating assessment evidence
as complete.

## Changes

- Expose the Yahoo provider through the shared snapshot, CLI and dashboard.
- Preserve the original snapshot keys and authorized Bloomberg APPROVED_SAMPLE default.
- Resolve provider paths relative to source files, including execution from another directory.
- Reject invalid/non-finite prices, bad OHLCV rows, duplicate dates and absent common periods.
- Prevent silent data-source substitution and clear stale dashboard results on failed refresh.
- Add an explicit refresh, Dark/Light themes, source labels, actual common dates and responsive styling.
- Pin direct and transitive dependencies to the validated Python 3.12 environment.
- Replace stale project README links with current runtime and documentation paths.
- Add a demonstration guide and an evidence filename checker.

## Technical checks

| Check | Result |
|---|---|
| Original offline suite | 35 tests passed before changes |
| Expanded offline suite | 60 tests and 31 subtests passed |
| Python compilation | Passed |
| Ruff lint | Passed |
| Ruff formatting | Passed |
| Package consistency | `pip check` passed |
| Default terminal | APPROVED_SAMPLE, expected +6.48%, +2.15%, +4.33 pts |
| Yahoo terminal | Successful real remote retrieval on 24 December 2026 |
| CLI outside project directory | Passed, including JSON snapshot equality |
| Dash endpoints and refresh/theme callbacks | Passed via HTTP |
| Browser visual inspection | Unavailable: local browser binary absent and remote browser cannot reach local server |
| Fresh Git clone in this runner | Blocked by runner TLS certificate chain; source read through GitHub connector instead |

The [Yahoo output](validation/yahoo-remote.txt) was captured by running
`python src/main.py --provider yahoo`. This is a genuine remote validation log,
not a checkpoint screenshot or evidence of live Bloomberg access. Daily Yahoo
prices are historical, not a real-time feed.

An independent virtual environment was installed from the pinned requirements
and validated separately. See [reproducibility](REPRODUCIBILITY.md) for the commands.

## Required evidence missing from the existing main branch

Inventory reference: main commit
`d4d8fc0396e72066063f07a314138baf9060433e`.
The table is based on filenames in GitHub, not visual inspection of the images.
New code/documentation changes do not replace these missing individual captures.

| Student | Checkpoint | Missing required screenshots |
|---|---|---|
| Riyadeloula23 | A | `01_terminal_python.png`, `02_git_status_log.png`, `03_branch_merge.png` |
| ACAPIT04 | A | `01_terminal_python.png`, `02_git_status_log.png`, `03_branch_merge.png` |
| Jaafar1234-LM10 | A | `01_terminal_python.png`, `02_git_status_log.png`, `03_branch_merge.png` |
| Riyadeloula23 | B | `04_instrument_benchmark.png` |
| ACAPIT04 | B | `02_code_review.png` |
| Jaafar1234-LM10 | B | `01_pull_request.png`, `02_code_review.png`, `04_instrument_benchmark.png` |
| Riyadeloula23 | C | None missing by filename |
| ACAPIT04 | C | `04_reproducible_run.png` |
| Jaafar1234-LM10 | C | `03_final_pull_request.png` |

There are **16 required screenshots absent from the repository inventory**:
9 for A, 5 for B, 2 for C. No checkpoint-A directories or individual READMEs
are present in that inventory.

If the teaching team received checkpoint A elsewhere, confirm that accepted
submission instead of recreating an artificial Git history. Do not copy personal
contribution evidence between students.

Every individual checkpoint README should also identify the student, actual
branch/commits/PR, work completed, difficulty and exact screenshot filenames.
Existing READMEs should be reviewed against the
[official evidence contract](04_CHECKPOINTS_AND_EVIDENCE.md).
A screenshot being present does not establish that its contents satisfy the contract.

## Team actions before assessment

1. Confirm the remaining full name in [TEAM.md](../TEAM.md).
2. Review this change as a team; each member must understand their submitted work.
3. Capture missing evidence from actual work and running applications.
4. Verify genuine individual PR and peer-review attribution.
5. Update checkpoint READMEs and run `python scripts/check_evidence.py`.
6. Rehearse the [demonstration](DEMO_GUIDE.md).

