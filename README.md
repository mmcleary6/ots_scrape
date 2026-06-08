# ots_scrape

Utilities for collecting tabular and document-shaped data from public websites
with polite defaults, repeatable parsing, and pandas-friendly outputs.

This repository is at the package scaffold stage. The initial project standards
are documented in [AGENTS.md](AGENTS.md), [docs/DEVELOPMENT.md](docs/DEVELOPMENT.md),
and [docs/SCRAPING_GUIDELINES.md](docs/SCRAPING_GUIDELINES.md).

## Environment

Use the shared virtual environment one directory above this repo:

```bash
source ../env_main/bin/activate
pip install -r requirements.txt
pip install -e .
```

## Common Commands

```bash
pytest
ruff check .
ruff format .
python -m build
```

## Package Layout

```text
src/ots_scrape/      Package code
tests/               Tests and fixtures
docs/                Development and scraping guidance
skills/              Repo-local Codex skills
```
