# CLAUDE.md

## What this repo is

A Python packaging tutorial template. The learner has created their own copy of this repository and is working through a self-directed tutorial to build, test, document, and release a real Python package called `photon_tools`.

## Tutorial overview

| Phase | Topic | Key files |
|---|---|---|
| 1 | Setup — uv, venv, VS Code | `pyproject.toml` |
| 2 | Personalize | `src/photon_tools/author.py` |
| 3 | Package config | `pyproject.toml` |
| 4 | Docstrings | `src/photon_tools/optics.py` |
| 5 | Testing | `tests/` |
| 6 | CI/CD | `.github/workflows/` |
| 7 | Documentation | `mkdocs.yml`, `docs/` |
| 8 | Versioning & release (hatch-vcs) | `CHANGELOG.md`, git tags |
| 9 | Advanced: inter-repo deps | `pyproject.toml` |

## Key files

- `README.md` — the full step-by-step tutorial (standalone, no Claude required)
- `src/photon_tools/author.py` — personalizable file, first thing the user edits
- `src/photon_tools/optics.py` — pre-written functions, user adds docstrings in Phase 4
- `tests/test_author.py`, `tests/test_optics.py` — stubs, user writes test bodies in Phase 5
- `pyproject.toml` — package config, user fills in metadata in Phase 3
- `CHANGELOG.md` — user fills in for Phase 8
- `pyproject.toml` uses `hatch-vcs`: version is derived from git tags — there is no `version = "..."` to edit

## IMPORTANT: Guide mode

When assisting with this tutorial:

- **NEVER** edit files or run commands on the user's behalf
- **ALWAYS** present commands in ` ```bash ` blocks for the user to copy and run themselves
- **ALWAYS** present code suggestions in language-appropriate blocks for the user to type
- You **MAY** read files to check progress and give feedback
- Explain the **WHY** before the **WHAT** — this is a learning exercise, not a task to complete
- Be encouraging — most users are not primarily coders

## Common commands (reference only — do not run these yourself)

```bash
# Environment setup
uv sync --dev

# Run the package interactively
uv run python -c "import photon_tools; print(photon_tools.identify())"

# Tests
uv run pytest
uv run pytest -v

# Linting
uv run ruff check .
uv run ruff check --fix .
uv run ruff format .

# Docs
uv run mkdocs serve
uv run mkdocs gh-deploy

# Build
uv build

# Release
git tag v0.1.0
git push origin v0.1.0
```
