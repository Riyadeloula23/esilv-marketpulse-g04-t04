# Checkpoint A · Linux and Git

Jaafar Chagaf · [@Jaafar1234-LM10](https://github.com/Jaafar1234-LM10) · G04 / T04

## Finding the merges

The [TD01 files](../../supplementary/Jaafar1234-LM10/labs) came from
`Jaafar_Chagaf` at `738eab9`. That branch first went into
`feature/recover-individual-evidence` at `b842a6e`, then into `main`
at `47d8caa`.

The tricky part was finding both branches in the history. The second one,
`feature/jaafar-contributions`, went through [PR #6](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/6) at `404d455`.
Running `git branch --merged main` with both local branches present
shows that both made it into `main`.

## Screenshots

- [01_terminal_python.png](01_terminal_python.png) shows the project folder and the output of `python3 src/main.py`.
- [02_git_status_log.png](02_git_status_log.png) shows the working tree and the last few commits.
- [03_branch_merge.png](03_branch_merge.png) shows the two merge paths.

These screenshots come from an AI-assisted rerun on 27 December 2026 using
`main` at `d4d8fc0`. The [capture notes](../../PROVENANCE.md) explain how the
history was checked after the original lab.
