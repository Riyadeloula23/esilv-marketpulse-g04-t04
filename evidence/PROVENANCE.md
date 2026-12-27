# Evidence provenance and file moves

Reorganization date: 24 December 2026. Existing user captures, personal lab contents and logs are preserved. No assessment screenshot has had its text or visual contents altered.

GitHub PR JPEG originals were captured from the public live pages on that date. PNG versions were converted without resizing, cropping or annotation; pixel comparison against the JPEG decoding reported zero differences. The originals remain in the repository.

| Previous/source path | Current/destination path | Operation |
|---|---|---|
| `evidence/checkpoint-b/ACAPIT04/01_pull_request.png` | `evidence/supplementary/ACAPIT04/previous_captures/checkpoint-b_01_pull_request.png` | preserve_previous_capture |
| `evidence/supplementary/ACAPIT04/captures_20261224/pull_request_3.jpg` | `evidence/checkpoint-b/ACAPIT04/01_pull_request.png` | real_github_capture_png_conversion |
| `evidence/checkpoint-b/Riyadeloula23/01_pull_request.png` | `evidence/supplementary/Riyadeloula23/previous_captures/checkpoint-b_01_pull_request.png` | preserve_previous_capture |
| `evidence/supplementary/Riyadeloula23/captures_20261224/pull_request_4.jpg` | `evidence/checkpoint-b/Riyadeloula23/01_pull_request.png` | real_github_capture_png_conversion |
| `evidence/checkpoint-c/ACAPIT04/03_final_pull_request.png` | `evidence/supplementary/ACAPIT04/previous_captures/checkpoint-c_03_final_pull_request.png` | preserve_previous_capture |
| `evidence/supplementary/ACAPIT04/captures_20261224/pull_request_5.jpg` | `evidence/checkpoint-c/ACAPIT04/03_final_pull_request.png` | real_github_capture_png_conversion |
| `evidence/supplementary/Jaafar1234-LM10/captures_20261224/pull_request_6.jpg` | `evidence/checkpoint-b/Jaafar1234-LM10/01_pull_request.png` | real_github_capture_png_conversion |
| `evidence/supplementary/Jaafar1234-LM10/captures_20261224/pull_request_6.jpg` | `evidence/checkpoint-c/Jaafar1234-LM10/03_final_pull_request.png` | real_github_capture_png_conversion |
| `evidence/checkpoint-c/Riyadeloula23/03_final_pull_request.png` | `evidence/supplementary/Riyadeloula23/previous_captures/checkpoint-c_03_final_pull_request.png` | preserve_previous_capture |
| `evidence/supplementary/Riyadeloula23/captures_20261224/pull_request_9.jpg` | `evidence/checkpoint-c/Riyadeloula23/03_final_pull_request.png` | real_github_capture_png_conversion |
| `evidence/supplementary/ACAPIT04/captures_20261224/pull_request_review.jpg` | `evidence/checkpoint-b/ACAPIT04/02_code_review.png` | real_github_capture_png_conversion |
| `evidence/Td01_linuxbasics.txt` | `evidence/supplementary/Jaafar1234-LM10/labs/td_01_linux_basics.txt` | unchanged_move |
| `evidence/documentation_challenge.txt` | `evidence/supplementary/unattributed/documentation_challenge.empty.txt` | unchanged_move |
| `evidence/supplementary/Riyadeloula23/dashboard_extra.png` | `evidence/checkpoint-b/Riyadeloula23/04_instrument_benchmark.png` | unchanged_move |
| `evidence/supplementary/Jaafar1234-LM10/dashboard_extra.png` | `evidence/checkpoint-b/Jaafar1234-LM10/04_instrument_benchmark.png` | unchanged_move |
| `evidence/armand_capitini/main.py` | `evidence/supplementary/ACAPIT04/labs/main.py` | unchanged_move |
| `evidence/armand_capitini/td_01_main_output.txt` | `evidence/supplementary/ACAPIT04/labs/td_01_main_output.txt` | unchanged_move |
| `evidence/armand_capitini/td_01_linux_basics.txt` | `evidence/supplementary/ACAPIT04/labs/td_01_linux_basics.txt` | unchanged_move |
| `evidence/armand_capitini/00_python_fundamentals.ipynb` | `evidence/supplementary/ACAPIT04/labs/00_python_fundamentals.ipynb` | unchanged_move |
| `evidence/riyad_belaghlideloula/td_04_linux_basics.txt` | `evidence/supplementary/Riyadeloula23/labs/td_04_linux_basics.txt` | unchanged_move |
| `evidence/riyad_belaghlideloula/documentation_challenge.txt` | `evidence/supplementary/Riyadeloula23/labs/documentation_challenge.txt` | unchanged_move |
| `evidence/riyad_belaghlideloula/main.py` | `evidence/supplementary/Riyadeloula23/labs/main.py` | unchanged_move |
| `evidence/riyad_belaghlideloula/00_python_fundamentals.ipynb` | `evidence/supplementary/Riyadeloula23/labs/00_python_fundamentals.ipynb` | unchanged_move |

## Live GitHub sources

- [https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/3](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/3)
- [https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/4](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/4)
- [https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/5](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/5)
- [https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/6](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/6)
- [https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/9](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/9)
- [https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/9#pullrequestreview-6268908573](https://github.com/Riyadeloula23/esilv-marketpulse-g04-t04/pull/9#pullrequestreview-6268908573)

The same PR #6 records Jaafar’s data-validation and final integration work; it is referenced in both his B and C directories. It is not a duplicate artificial contribution. The instructor retains authority over checkpoint/stage acceptance.

The original empty unassigned documentation challenge and Riyad’s empty TD04 text are archived as-is and are not treated as completed work.

## 27 December 2026 · Riyadeloula23

Direct HTTPS Git cloning failed certificate verification in the runner. The
GitHub connector supplied the project tree and reachable Git history. Commit,
tree and blob IDs were checked against GitHub and `git fsck` succeeded. The
local bare mirror in the release capture is a copy of that repository.
Two fresh clones used that mirror. The local origin shown in the captures
therefore refers to the mirror. No training branch, merge or review was
manufactured to produce evidence.

These are AI-assisted checks performed in the project workspace on 27 December.
The terminal captures use xterm.js connected to a live Bash PTY. The Dash images
show the actual server in Chromium. They have not been retouched. They are
subsequent technical verification, not a recording of the student's original
lab session or a certification of personal execution.

| Capture | Origin |
|---|---|
| A/01, A/02 | Clean clone of `main` at `d4d8fc0`. Python sample, project files and Git status/history. |
| A/03 | Local tracking branch of the existing `riyad_belaghlideloula` branch, `git branch --merged main` and the graph at the actual PR #1 merge `8da91f7`. |
| B/04 | Successful remote Yahoo execution for AAPL and SP500 on the PR branch at `2d9b1c8`. |
| C/01, C/02 | Approved sample shown by the terminal and browser on the same revision. |
| C/04 | Fresh clone of the PR branch, new Python 3.12 environment, dependency check, terminal and Dash startup. |
| [Growth vs Value](../docs/validation/growth-value.png) | One-year remote Yahoo comparison in the running dashboard, outside required CORE captures. |

The old B/04 and C/01, C/02, C/04 files were copied byte-for-byte to
[previous captures](supplementary/Riyadeloula23/previous_captures) with their
checkpoint prefix. The original Yahoo, PR and peer review records remain intact.
