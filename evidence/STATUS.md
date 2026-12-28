# Evidence status — 28 December 2026

File placement follows [the official contract](../docs/04_CHECKPOINTS_AND_EVIDENCE.md). The repository now has the nine individual checkpoint directories and READMEs.

| Student | Checkpoint | PNG files present | Required files still missing |
|---|---|---|---|
| Riyadeloula23 | [A](checkpoint-a/Riyadeloula23/README.md) | 3/3 | None by filename, see recovery notes |
| Riyadeloula23 | [B](checkpoint-b/Riyadeloula23/README.md) | 4/4 | None by filename |
| Riyadeloula23 | [C](checkpoint-c/Riyadeloula23/README.md) | 4/4 | None by filename |
| ACAPIT04 | [A](checkpoint-a/ACAPIT04/README.md) | 0/3 | `01_terminal_python.png`, `02_git_status_log.png`, `03_branch_merge.png` |
| ACAPIT04 | [B](checkpoint-b/ACAPIT04/README.md) | 4/4 | None by filename |
| ACAPIT04 | [C](checkpoint-c/ACAPIT04/README.md) | 3/4 | `04_reproducible_run.png` |
| Jaafar1234-LM10 | [A](checkpoint-a/Jaafar1234-LM10/README.md) | 3/3 | None by filename, see recovery notes |
| Jaafar1234-LM10 | [B](checkpoint-b/Jaafar1234-LM10/README.md) | 4/4 | None by filename |
| Jaafar1234-LM10 | [C](checkpoint-c/Jaafar1234-LM10/README.md) | 4/4 | None by filename |

Jaafar added a [review of PR #11](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/11#pullrequestreview-6531684059) on 28 December.
All 11 required filenames are present for Jaafar and Riyad. The four remaining
screenshots are Armand's three Git and Linux captures and his clean run.

## Content checks beyond filenames

- Jaafar’s recovered A images and refreshed B/04 and C/01, C/02, C/04 show real Git history and AI-assisted Linux runs. C/04 shows setup, dependency checks, the sample and Dash startup. These require individual verification. The original captures remain in [the archive](supplementary/Jaafar1234-LM10/previous_captures).
- Riyad’s recovered A images and refreshed B/04 and C/01, C/02, C/04 are AI-assisted runtime checks from 27 December. They document actual runs and Git history. Individual understanding and checkpoint acceptance remain subject to instructor verification.
- Armand should refresh the historical application captures for the version being submitted.
- Armand’s PR #9 approval is real but has no explanatory review body. His own late-stage PR #5 has no submitted peer review in the recorded history.
- The READMEs describe technical difficulties grounded in the linked contributions. Each student must be able to explain their implementation and execution steps.

## Checks

`python scripts/check_evidence.py` checks filenames, non-empty READMEs and PNG signatures. It deliberately exits with status 1 while required files are missing. Passing the code tests does not complete this assessment package.

## Recovered evidence

Two existing comparison images were moved unchanged to the required B/04 locations. Complete live screenshots of historical PRs #3, #4, #5, #6 and #9, plus Armand’s existing approval, replace cropped views or fill missing PR/review captures. JPEG originals and superseded captures are retained under `supplementary/<GitHub username>/`. All JPEG-to-PNG conversions preserve decoded pixels exactly. See [provenance](PROVENANCE.md).
