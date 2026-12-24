"""Check required evidence filenames; this does not certify screenshots or authorship."""

import argparse
from pathlib import Path

STUDENTS = ("Riyadeloula23", "ACAPIT04", "Jaafar1234-LM10")
REQUIRED = {
    "a": ("01_terminal_python.png", "02_git_status_log.png", "03_branch_merge.png"),
    "b": (
        "01_pull_request.png",
        "02_code_review.png",
        "03_yahoo_market_data.png",
        "04_instrument_benchmark.png",
    ),
    "c": (
        "01_final_market_data.png",
        "02_dash_dashboard.png",
        "03_final_pull_request.png",
        "04_reproducible_run.png",
    ),
}
ROOT = Path(__file__).resolve().parents[1]
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def audit_evidence(root, student, checkpoint):
    folder = root / "evidence" / f"checkpoint-{checkpoint}" / student
    issues = []
    readme = folder / "README.md"
    if not readme.is_file() or not readme.read_text(encoding="utf-8").strip():
        issues.append("README.md: missing or empty")
    for filename in REQUIRED[checkpoint]:
        path = folder / filename
        if not path.is_file():
            issues.append(f"{filename}: missing")
        else:
            with path.open("rb") as file:
                if file.read(8) != PNG_SIGNATURE or path.stat().st_size <= 8:
                    issues.append(f"{filename}: empty or not a PNG")
    return issues


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--student", action="append", choices=STUDENTS)
    parser.add_argument("--checkpoint", action="append", choices=REQUIRED)
    args = parser.parse_args(argv)
    missing = 0
    for student in args.student or STUDENTS:
        for checkpoint in args.checkpoint or REQUIRED:
            issues = audit_evidence(ROOT, student, checkpoint)
            print(
                f"{student} / checkpoint-{checkpoint}: "
                f"{'FILES PRESENT' if not issues else 'INCOMPLETE'}"
            )
            for issue in issues:
                print(f"  - {issue}")
            missing += len(issues)
    print("File checks only. Verify each screenshot, personal contribution and explanation.")
    return 1 if missing else 0


if __name__ == "__main__":
    raise SystemExit(main())
