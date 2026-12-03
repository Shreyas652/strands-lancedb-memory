# Contributing to strands-lancedb-memory

Thanks for your interest. Small, well-scoped tasks are labelled
[good first issue](https://github.com/Shreyas652/strands-lancedb-memory/labels/good%20first%20issue);
bigger ones are labelled
[help wanted](https://github.com/Shreyas652/strands-lancedb-memory/labels/help%20wanted).
Comment on an issue before you start, so two people don't work on the same thing.
For questions and ideas, use [Discussions](https://github.com/Shreyas652/strands-lancedb-memory/discussions).

## Set up

Install [uv](https://docs.astral.sh/uv/getting-started/installation/) and Python 3.11–3.13, then:

```sh
uv sync --locked --dev
```

## Checks to run before a pull request

These are the same checks CI runs:

```sh
uv run ruff check src tests evals experiments scripts examples
uv run ruff format --check src tests evals experiments scripts examples
uv run mypy --strict src/strands_lancedb_memory
uv run python scripts/check_no_secrets.py
uv run python scripts/check_reported_numbers.py
uv run python scripts/check_artifact_integrity.py
uv run pytest tests --cov=strands_lancedb_memory --cov-fail-under=90
```

The test suite is offline: no API key or network access is needed.

## Pull requests

- Keep one change per pull request and link its issue (`Fixes #12`).
- Add or update tests for any behaviour change.
- Benchmark numbers in the README come from the JSON files in `results/`, and
  `scripts/check_reported_numbers.py` checks them. Don't edit a reported
  number by hand: rerun the evaluation and commit its output.
- If you change supported versions or behaviour, update `docs/LIMITATIONS.md`.
