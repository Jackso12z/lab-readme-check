from pathlib import Path

from lab_readme_check.checks import check_readme


def test_missing_readme_fails(tmp_path: Path):
    report = check_readme(tmp_path)

    assert not report.ok
    assert report.checks[0].name == "readme_exists"


def test_release_ready_readme_passes(tmp_path: Path):
    (tmp_path / "LICENSE").write_text("MIT\n", encoding="utf-8")
    (tmp_path / "CONTRIBUTING.md").write_text("# Contributing\n", encoding="utf-8")
    (tmp_path / "README.md").write_text(
        "# Project\n\n"
        "Install with pip.\n\n"
        "## Usage\n\n"
        "Run the command example.\n\n"
        "## Tests\n\n"
        "Run pytest in CI.\n\n"
        "## Citation\n\n"
        "Please cite this project.\n\n"
        "## Data policy\n\n"
        "Use synthetic data and redact participant information.\n\n"
        "## License\n\n"
        "MIT\n",
        encoding="utf-8",
    )

    report = check_readme(tmp_path)

    assert report.ok
    assert all(check.passed for check in report.checks)


def test_missing_usage_is_error(tmp_path: Path):
    (tmp_path / "LICENSE").write_text("MIT\n", encoding="utf-8")
    (tmp_path / "README.md").write_text("# Project\n\nInstall with pip.\n", encoding="utf-8")

    report = check_readme(tmp_path)

    usage = next(check for check in report.checks if check.name == "usage")
    assert not usage.passed
    assert not report.ok

