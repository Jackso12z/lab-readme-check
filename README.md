# lab-readme-check

`lab-readme-check` checks whether a research software repository README includes
the essentials users need before they run, cite, or contribute to the project.

## Checks

- Markdown title
- installation or setup instructions
- usage or quick-start example
- license file or license section
- test or CI instructions
- citation guidance
- data policy or privacy note
- contributing guidance

## Install

```bash
pip install lab-readme-check
```

For development:

```bash
python -m pip install -e ".[dev]"
```

## Usage

```bash
lab-readme-check ./my-research-tool --format markdown
lab-readme-check ./README.md --format json --out readme-check.json
```

## Why this exists

Research tools often become useful before their documentation is ready. This
checker gives maintainers a small release-readiness gate that is easy to run in
CI and easy for new contributors to understand.

## Data policy

This tool only reads documentation text. Test fixtures should use synthetic
content and must not include private participant or clinical information.

## Citation

If this tool helps your release process, cite the repository URL and version.

## License

MIT

