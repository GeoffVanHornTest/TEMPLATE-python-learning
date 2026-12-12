# Python Packaging Tutorial — Progress Log

Use this file to resume work after a break or reboot. Open it alongside the README.md.

---

## Current Status

**Phase:** 5 → 6 transition (Testing complete, CI/CD validated)
**Last completed step:** Phase 5 — Tests written and passing
**Next action:** Phase 8 — Create first release (`git tag v0.1.0`)

---

## Tutorial Phases

| # | Phase | Status | Completed | Notes |
|---|---|---|---|---|
| 1 | Setup — uv, venv, VS Code | ✅ Complete | Jul 3 | uv installed, .venv created, interpreter set |
| 2 | Personalize author.py | ✅ Complete | Jul 3 | AUTHOR_NAME = "Geoff Van Horn", FAVORITE_INSTRUMENT = "Spectrometer" |
| 3 | Package config (pyproject.toml) | ✅ Complete | Jul 3 | description and authors fields filled in |
| 4 | Docstrings (optics.py) | ✅ Complete | Jul 9 | All 6 functions have Google-style docstrings |
| 5 | Testing (pytest) | ✅ Complete | Jul 9 | test_optics.py and test_author.py written, all tests passing |
| 6 | CI/CD (GitHub Actions) | ✅ Complete | Jul 9 | Phase 5 PR merged, CI validated |
| 7 | Documentation (MkDocs) | ✅ Complete | Jul 9 | mkdocs.yml configured with site_name and repo_url |
| 8 | Versioning & release (hatch-vcs) | ⏳ In Progress | — | CHANGELOG template exists, awaiting v0.1.0 tag and release |
| 9 | Advanced: inter-repo deps | ⏳ Not started | — | Stretch goal |

---

## Environment

- **Machine:** Raspberry Pi (Linux aarch64)
- **Project root:** `/home/pi/Desktop/TEMPLATE-python-learning/TEMPLATE-python-learning`
- **Python package name:** `photon_tools`
- **GitHub repo:** TODO — fill in after creating from template
- **Virtual env:** `.venv/` in project root (created by `uv sync --dev`)

---

## Key Files to Edit

| File | Edit in phase | Purpose |
|---|---|---|
| `src/photon_tools/author.py` | Phase 2 | Your name and instrument |
| `pyproject.toml` | Phase 3 | Package metadata (name, description, author) |
| `src/photon_tools/optics.py` | Phase 4 | Add docstrings to 4 functions |
| `tests/test_optics.py` | Phase 5 | Write test bodies |
| `tests/test_author.py` | Phase 5 | Write test bodies |
| `mkdocs.yml` | Phase 7 | Set site_name and repo_url |
| `docs/index.md` | Phase 7 | Write package description |
| `CHANGELOG.md` | Phase 8 | Fill in release notes |

---

## Branching Workflow (reminder)

Every phase after Phase 1 uses this pattern:

```bash
# Start of phase
git checkout main && git pull
git checkout -b type/short-description

# End of phase — push, open PR on GitHub, merge, delete branch, then:
git checkout main && git pull
```

Branch prefixes: `feat/`, `docs/`, `test/`, `chore/`, `fix/`

---

## Phase Notes

### Phase 1 — Setup ✅
- [x] `uv` installed (`uv --version` to check)
- [x] `uv sync --dev` run in project root
- [x] VS Code interpreter set to `.venv`
- [x] Branch protection enabled on GitHub (Settings → Branches → main)

### Phase 2 — Personalize ✅
- [x] Branch: `feat/personalize-author`
- [x] File: `src/photon_tools/author.py`
- [x] Set `AUTHOR_NAME` and `FAVORITE_INSTRUMENT`
- [x] Verify: `photon_tools | Author: Geoff Van Horn | Instrument: Spectrometer`

### Phase 3 — Package Config ✅
- [x] Branch: `chore/package-config`
- [x] File: `pyproject.toml`
- [x] Fill in `description` and `authors` fields

### Phase 4 — Docstrings ✅
- [x] Branch: `docs/add-docstrings`
- [x] File: `src/photon_tools/optics.py`
- [x] Added Google-style docstrings to all 6 functions (complete with Args, Returns, Examples)

### Phase 5 — Testing ✅
- [x] Branch: `test/unit-tests`
- [x] Files: `tests/test_optics.py`, `tests/test_author.py`
- [x] All test bodies written
- [x] PR merged; all tests passing

### Phase 6 — CI/CD ✅
- [x] GitHub Actions ran on Phase 5 PR
- [x] No lint failures; PR merged

### Phase 7 — Documentation ✅
- [x] Branch: `docs/mkdocs`
- [x] Updated `mkdocs.yml` (site_name, repo_url)
- [x] Site ready to deploy: `uv run mkdocs serve` → http://127.0.0.1:8000

### Phase 8 — Versioning & Release ⏳ NEXT
- [ ] Create first release: `git tag v0.1.0 && git push origin v0.1.0`
- [ ] Verify release workflow runs and creates `.whl` file on GitHub
- [ ] Update CHANGELOG.md with actual date and features
- [ ] (Later) Migrate to hatch-vcs: uncomment `tool.hatch.version` block, delete `version =` line

### Phase 9 — Inter-repo deps (stretch)
- Requires a colleague who has completed Phase 8
- Add their GitHub repo URL to `pyproject.toml` dependencies
