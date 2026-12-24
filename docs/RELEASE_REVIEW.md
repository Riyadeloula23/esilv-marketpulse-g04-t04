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

## Evidence organization and remaining assessment work

The initial main-branch inventory lacked 16 required screenshots. The final
organization recovers five of those from genuine existing application captures
and live views of historical GitHub contributions, leaving **11 missing files**.
All nine checkpoint directories now have individual READMEs with real contribution
links, present filenames and explicit missing items. Earlier personal material is
archived under GitHub usernames without altering its contents.

See [the current evidence status](../evidence/STATUS.md) for the per-student matrix,
[provenance](../evidence/PROVENANCE.md) for capture sources and moves, and
[repository layout](REPOSITORY_LAYOUT.md) for the directory map.

Filename completeness is not content completeness: Jaafar’s C/04 image needs to
be recaptured with actual clean-run commands; final runtime images predate the
quality update. Armand’s real approval of PR #9 has no explanatory body, and his
own PR #5 has no submitted peer review in GitHub’s records. Each student must
explain their actual work and review steps.

## Team actions before assessment

1. Review this change as a team; each member must understand their submitted work.
2. Capture missing evidence from actual work and running applications.
3. Verify genuine individual PR and peer-review attribution.
4. Update checkpoint READMEs and run `python scripts/check_evidence.py`.
5. Rehearse the [demonstration](DEMO_GUIDE.md).

