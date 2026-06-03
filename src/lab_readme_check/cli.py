"""Command line interface for lab-readme-check."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from lab_readme_check.checks import check_readme
from lab_readme_check.report import report_to_json, report_to_markdown


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="lab-readme-check",
        description="Check research software READMEs for release-ready essentials.",
    )
    parser.add_argument("path", type=Path, help="Repository directory or README file.")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    parser.add_argument("--out", type=Path, help="Optional report output path.")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    report = check_readme(args.path)
    rendered = report_to_json(report) if args.format == "json" else report_to_markdown(report)
    if args.out:
        args.out.write_text(rendered, encoding="utf-8")
    sys.stdout.write(rendered)
    return 0 if report.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

