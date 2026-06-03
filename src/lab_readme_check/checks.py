"""README checks for research software repositories."""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ReadmeCheck:
    """One README quality check."""

    name: str
    passed: bool
    severity: str
    message: str


@dataclass(frozen=True)
class ReadmeReport:
    """All README checks for one repository or file."""

    path: Path
    checks: tuple[ReadmeCheck, ...]

    @property
    def ok(self) -> bool:
        return all(check.passed or check.severity != "error" for check in self.checks)


def check_readme(path: Path) -> ReadmeReport:
    """Check one README file or repository path."""

    readme = _resolve_readme(path)
    if readme is None:
        return ReadmeReport(
            path=path,
            checks=(
                ReadmeCheck(
                    name="readme_exists",
                    passed=False,
                    severity="error",
                    message="No README.md file found.",
                ),
            ),
        )

    text = readme.read_text(encoding="utf-8", errors="replace")
    root = readme.parent
    lower = text.lower()
    checks = [
        _contains("title", "# ", lower, "README should start with a Markdown title."),
        _any_keyword(
            "install",
            lower,
            ("install", "pip", "conda", "npm", "cargo"),
            "README should explain how to install or set up the project.",
        ),
        _any_keyword(
            "usage",
            lower,
            ("usage", "quick start", "example", "command"),
            "README should show a minimal usage example.",
        ),
        _license_check(root, lower),
        _any_keyword(
            "tests",
            lower,
            ("test", "pytest", "ci", "github actions"),
            "README should mention how to run tests or checks.",
            severity="warning",
        ),
        _any_keyword(
            "citation",
            lower,
            ("citation", "cite", "bibtex", "doi", "zenodo"),
            "Research repositories should tell users how to cite the project.",
            severity="warning",
        ),
        _any_keyword(
            "data_policy",
            lower,
            ("data policy", "privacy", "participant", "clinical", "synthetic", "redact"),
            "Research repositories should state what data is safe to share.",
            severity="warning",
        ),
        _contributing_check(root, lower),
    ]
    return ReadmeReport(path=readme, checks=tuple(checks))


def _resolve_readme(path: Path) -> Path | None:
    if path.is_file():
        return path
    candidate = path / "README.md"
    return candidate if candidate.exists() else None


def _contains(name: str, needle: str, text: str, message: str) -> ReadmeCheck:
    return ReadmeCheck(name=name, passed=needle in text, severity="error", message=message)


def _any_keyword(
    name: str,
    text: str,
    keywords: tuple[str, ...],
    message: str,
    *,
    severity: str = "error",
) -> ReadmeCheck:
    return ReadmeCheck(
        name=name,
        passed=any(keyword in text for keyword in keywords),
        severity=severity,
        message=message,
    )


def _license_check(root: Path, text: str) -> ReadmeCheck:
    has_file = any((root / name).exists() for name in ("LICENSE", "LICENSE.md", "COPYING"))
    has_text = "license" in text
    return ReadmeCheck(
        name="license",
        passed=has_file or has_text,
        severity="error",
        message="Add a LICENSE file or a README license section.",
    )


def _contributing_check(root: Path, text: str) -> ReadmeCheck:
    has_file = (root / "CONTRIBUTING.md").exists()
    has_text = "contributing" in text or "contribute" in text
    return ReadmeCheck(
        name="contributing",
        passed=has_file or has_text,
        severity="warning",
        message="Add contributing guidance for new maintainers.",
    )

