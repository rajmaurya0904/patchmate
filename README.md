# PatchMate

**An AI‑assisted Git patch reviewer that highlights risky changes and suggests improvements, for code reviewers on small to medium projects.**

PatchMate tackles the tedious part of code reviews: spotting hidden bugs, anti‑patterns, and risky refactors in large diffs. By automatically flagging problematic changes and offering concrete suggestions, it cuts review time and helps maintain a high quality codebase.

## Example

<!-- A real command and its REAL pasted output. Run it first. -->

## Install

```bash
pip install -e ".[dev]"
```

## Usage

<!-- The 2-4 commands people actually need, one line each. -->

## How it works

<!-- 3-6 bullets: what it checks, computes or produces. -->

## Limitations

- Only processes added lines; deletions are ignored.
- Relies on simple heuristics, so complex refactors may not be fully understood.

## Development

```bash
pip install -e ".[dev]"
pytest -q
ruff check .
```

## License

MIT -- see [LICENSE](LICENSE).
