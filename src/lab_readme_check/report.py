"""Report rendering for README checks."""

from __future__ import annotations

import json
from dataclasses import asdict

from lab_readme_check.checks import ReadmeReport


def report_to_json(report: ReadmeReport) -> str:
    payload = {
        "path": str(report.path),
        "ok": report.ok,
        "checks": [asdict(check) for check in report.checks],
    }
    return json.dumps(payload, indent=2, sort_keys=True) + "\n"


def report_to_markdown(report: ReadmeReport) -> str:
    lines = [
        "# Lab README Check Report",
        "",
        f"- Path: {report.path}",
        f"- Status: {'PASS' if report.ok else 'FAIL'}",
        "",
        "| Check | Severity | Passed | Message |",
        "| --- | --- | --- | --- |",
    ]
    for check in report.checks:
        lines.append(
            "| {name} | {severity} | {passed} | {message} |".format(
                name=check.name,
                severity=check.severity,
                passed="yes" if check.passed else "no",
                message=check.message.replace("|", "\\|"),
            )
        )
    return "\n".join(lines) + "\n"

