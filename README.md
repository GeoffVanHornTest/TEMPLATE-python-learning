wher eis the progree
# Python Packaging Tutorial

Build, test, document, and release a real Python package — from scratch.

**What you'll build:** `photon_tools`, a small optics utility library with unit conversions and power calculations. By the end, your colleagues can install it directly from your GitHub repository.

**What you'll learn:**
- Professional Python project structure
- Package configuration with `pyproject.toml`
- Dependency management with `uv`
- Writing docstrings
- Writing and running tests with `pytest`
- Branching workflow — all work on branches, merged to main via pull requests
- GitHub Actions for automated linting, testing, and releasing
- Auto-generated documentation with MkDocs
- Semantic versioning and creating a GitHub release with a `.whl` file
- *(Advanced)* Installing a colleague's package as a dependency

**Time:** ~3 hours. Phases 1–8 are core. Phase 9 is a stretch goal.

**Using Claude Code?** Type `/tutorial` at any point and Claude will check where you are and walk you through the current step. Type `/explain <topic>` for a deep-dive on any concept. Claude will suggest and explain — but you do all the work.

---

## Prerequisites

- [ ] [Git](https://git-scm.com/downloads) installed and configured
- [ ] [VS Code](https://code.visualstudio.com/) installed
- [ ] A [GitHub](https://github.com) account

---

## Phase 1: Setup (~20 min)

### Step 1: Create your repository

This is a **GitHub Template** — you don't clone it directly. You create your own copy.

1. Click the green **"Use this template"** button at the top of this page
2. Choose **"Create a new repository"**
3. Name it something like `SANDBOX-photon-tools-yourname` (the `SANDBOX-` prefix makes it easy to identify sandbox repos in your GitHub account)
4. Click **"Create repository"**

All further steps happen in **your** repository.

---

### Step 2: Clone your repository

Open a terminal (PowerShell on Windows, Terminal on Mac):

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
cd YOUR_REPO_NAME
```

---

### Step 3: Open in VS Code and install extensions

```bash
code .
```

VS Code will detect `.vscode/extensions.json` and prompt you to install recommended extensions. Click **"Install All"**.

| Extension | Purpose |
|---|---|
| Python + Pylance | Language support and type checking |
| Ruff | Fast linter and formatter |
| Even Better TOML | Syntax highlighting for `pyproject.toml` |
| GitLens | Inline git history |
| GitHub Actions | Workflow file validation |

---

### Step 4: Install uv

`uv` is a modern Python package and environment manager. It replaces `pip` + `venv` with one fast tool.

**Windows (PowerShell):**
```powershell
winget install --id=astral-sh.uv -e
```

**Mac:**
```bash
brew install uv
```

**Either platform (alternative):**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Verify:
```bash
uv --version
```

> **Why uv?** It's 10–100x faster than pip, handles virtual environments automatically, and is becoming the standard tool for Python packaging. Learning it now means less friction on every future project.

---

### Step 5: Create your virtual environment and install the package

```bash
uv sync --dev
```

This one command:
1. Creates `.venv/` in your project directory
2. Installs runtime dependencies (`numpy`, `pint`)
3. Installs dev dependencies (`pytest`, `ruff`, `mkdocs`, etc.)
4. Installs your own package in **editable mode**

**Select your interpreter in VS Code:**
Press `Ctrl+Shift+P` → `Python: Select Interpreter` → choose `.venv`.

> **What is editable mode?** When you `import photon_tools`, Python reads your source from `src/` directly. You don't need to reinstall the package after every edit.

> **Why is there a `src/` folder?** Putting your package inside `src/` prevents Python from accidentally importing your source directory instead of the installed package during tests. It's the [recommended layout](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/) for distributable packages.

---

### Protect your main branch

Go to your repo on GitHub → **Settings** → **Branches** → **Add branch protection rule**:

- Branch name pattern: `main`
- Enable: **Require a pull request before merging**
- Leave "Require approvals" unchecked (you're working solo for this tutorial)
- Click **Save changes**

This prevents anyone — including yourself — from pushing directly to `main`. All changes must go through a pull request from now on.

> **Why branch protection?** It enforces a review step before anything reaches `main`. Even working solo it builds the right habit, and it means CI always runs before code merges. In a team, it's what stops someone from pushing a broken build directly to the production branch.

---

## Branching workflow

From Phase 2 onwards, **every phase starts with a new branch and ends with a pull request**. The pattern is always the same:

```bash
# Start of each phase — sync main, create branch
git checkout main
git pull
git checkout -b type/short-description
```

```bash
# End of each phase — push branch, open PR on GitHub, merge, sync
git push -u origin type/short-description
# → open PR on GitHub → merge → delete branch
git checkout main
git pull
```

**Branch naming** follows the same convention as commit messages. The `/` is a naming convention — git treats it as a separator, and tools like GitHub and VS Code display branches grouped by their prefix (similar to folders). It's not a git requirement, but it makes a long list of branches scannable at a glance.

| Prefix | When to use |
|---|---|
| `feat/` | New functionality |
| `docs/` | Documentation or docstrings |
| `test/` | Tests |
| `chore/` | Config, tooling, release prep |
| `fix/` | Bug fixes |

**Pull requests and reviews:** In a real project, someone reviews your PR before it can be merged — they check for bugs, style, and whether the approach makes sense. For this tutorial you'll merge your own PRs, but the habit of putting all work through a PR (even solo) is worth building. It keeps `main` clean and means CI always runs before code lands there.

---

## Phase 2: Make It Yours (~15 min)

```bash
git checkout -b feat/personalize-author
```

### Step 6: Personalize your package

Open `src/photon_tools/author.py`. You'll see:

```python
AUTHOR_NAME = "Your Name"
FAVORITE_INSTRUMENT = "Your Favourite Instrument"
```

Replace both values with your name and a piece of lab equipment you've worked with. Save.

> **Why?** When a colleague installs your package, they can call `photon_tools.identify()` and it tells them who built it. In the advanced phase, everyone imports each other's packages — the personalization makes that concrete.

---

### Step 7: Try your package

Open the integrated terminal in VS Code (`` Ctrl+` ``) and run:

```bash
uv run python -c "import photon_tools; print(photon_tools.identify())"
```

You should see your name and instrument. Also try a calculation:

```bash
uv run python -c "from photon_tools import wavelength_to_frequency; print(f'{wavelength_to_frequency(633):.3e} Hz')"
```

Expected: `4.737e+14 Hz` — the frequency of a 633 nm HeNe laser.

> **Why `uv run`?** It ensures the command runs inside your virtual environment, where your package and its dependencies are installed.

---

### Step 8: Commit, push, and open a pull request

```bash
git add src/photon_tools/author.py
git commit -m "feat: personalize author name and instrument"
git push -u origin feat/personalize-author
```

> **Why this commit message format?** `feat:`, `fix:`, `chore:`, `docs:` prefixes are [Conventional Commits](https://www.conventionalcommits.org/). They make git history scannable and can drive automated changelog generation.

Go to your repo on GitHub — you'll see a prompt to open a PR for your recently pushed branch. Click **"Compare & pull request"** → **"Create pull request"**. In a real project a teammate would review this. For this tutorial, merge it yourself: **"Merge pull request"** → **"Confirm merge"** → **"Delete branch"**.

Sync your local main:
```bash
git checkout main
git pull
```

---

## Phase 3: Package Configuration (~20 min)

```bash
git checkout main
git pull
git checkout -b chore/package-config
```

### Step 9: Complete your pyproject.toml

Open `pyproject.toml`. This single file replaces the old `setup.py`, `setup.cfg`, and `requirements.txt`.

Fill in the `TODO` fields under `[project]`:

```toml
[project]
name = "photon-tools"
version = "0.1.0"
description = "A collection of optics utility functions"   # write your own
authors = [
    { name = "Your Name", email = "your.email@example.com" }
]
```

**What each section does:**

| Section | Purpose |
|---|---|
| `[build-system]` | Tells Python *how* to build your package (we use `hatchling`) |
| `[project]` | Package metadata: name, version, description, authors, dependencies |
| `[project.dependencies]` | Packages users of your library must also have |
| `[project.optional-dependencies]` | Extra packages only needed for development |
| `[tool.ruff]` | Linter and formatter configuration |
| `[tool.pytest.ini_options]` | Test runner configuration |

Commit, push, and open a PR:
```bash
git add pyproject.toml
git commit -m "chore: fill in package metadata"
git push -u origin chore/package-config
```

Open a PR on GitHub, merge it, delete the branch, then sync:
```bash
git checkout main
git pull
```

---

## Phase 4: Docstrings (~20 min)

```bash
git checkout main
git pull
git checkout -b docs/add-docstrings
```

### Step 10: Add docstrings to optics.py

Open `src/photon_tools/optics.py`. Two functions already have complete docstrings — **read them carefully**, they are your examples.

- `wavelength_to_frequency` — complete example of a basic Google-style docstring
- `mW_to_dBm` — complete example that also includes a `Raises:` section

The other four functions have placeholder docstrings with `TODO` markers and a partial structure ready to fill in. Replace each `TODO` with real content. The section headers (`Args:`, `Returns:`, `Example:`) are already in place.

`identify()` in `author.py` is also pre-written — it's a simpler example with no parameters.

> **Why Google style?** It's readable as plain text and is understood by `mkdocstrings`, which will auto-generate your API reference page in Phase 7. A type hint + docstring = self-documenting code with no separate docs to maintain.

Commit, push, and open a PR:
```bash
git add src/
git commit -m "docs: add docstrings to optics module"
git push -u origin docs/add-docstrings
```

Open a PR on GitHub, merge it, delete the branch, then sync:
```bash
git checkout main
git pull
```

---

## Phase 5: Testing (~25 min)

```bash
git checkout main
git pull
git checkout -b test/unit-tests
```

### Step 11: Run the existing tests first

Before writing anything, run pytest to see what's already there:

```bash
uv run pytest -v
```

Some tests already pass — they were pre-written as examples for you to study. Open `tests/test_optics.py` and `tests/test_author.py` and read them before writing the rest.

### Step 12: Write your tests

The pre-written tests demonstrate the three patterns you'll need for the stubs:

**Pattern 1 — Basic assertion** (see `test_mW_to_dBm_reference`):
```python
assert mW_to_dBm(1.0) == 0.0
```

**Pattern 2 — Floating point comparison** — never use `==` for floats:
```python
assert wavelength_to_frequency(633) == pytest.approx(4.74e14, rel=1e-2)
```

**Pattern 3 — Testing that an exception is raised** (see `test_mW_to_dBm_raises_on_zero`):
```python
with pytest.raises(ValueError):
    mW_to_dBm(0)
```

Fill in the remaining `pass` stubs in both test files. Each TODO comment tells you what the test should check.

> **Why `pytest.approx`?** `0.1 + 0.2 == 0.3` is `False` in Python due to floating point representation. `pytest.approx` compares within a relative tolerance — the correct way to test numerical results.

### Step 13: Run your tests

```bash
uv run pytest
```

All tests should pass. If one fails, read the error — pytest shows exactly what was expected vs. what was returned.

```bash
uv run pytest -v    # verbose output
```

> **Why tests?** Every time anyone edits this code, tests verify nothing broke. Phase 6 shows this in action — CI will run on the PR you're about to open.

Commit and push your branch, then open a PR on GitHub — but **don't merge it yet**. Leave it open and move to Phase 6.

```bash
git add tests/
git commit -m "test: write test cases for optics and author modules"
git push -u origin test/unit-tests
```

> **pytest isn't just for library code.** Everything here tests functions in `src/` — but pytest works equally well for hardware integration tests. If your team has a Python SDK for an instrument, you can write tests that import it directly and exercise the real hardware. The common pattern is a `conftest.py` file with fixtures that open and close the hardware connection, and `pytest.mark` tags (e.g. `@pytest.mark.hardware`) so those tests can be run selectively and excluded from CI. A separate `tests/integration/` folder is a clean way to keep them apart from fast unit tests.

---

## Phase 6: Continuous Integration (~20 min)

### Step 14: Understand the workflow files

Open `.github/workflows/`. Three files:

| File | Triggers on | What it does |
|---|---|---|
| `lint.yml` | Every push and PR | Runs `ruff` to check code style |
| `test.yml` | Every push and PR | Runs `pytest` on Ubuntu |
| `release.yml` | Push of a `v*` tag | Builds `.whl` and creates a GitHub Release |

These run on **GitHub's servers** automatically — triggered by the PR you opened at the end of Phase 5.

### Step 15: Watch CI run on your pull request

Go to your open PR on GitHub. Below the conversation you'll see a **Checks** section showing the lint and test workflows running (or already completed). Green check = pass, red X = fail.

This is the core value of CI: GitHub runs your tests on a clean machine before anything merges to `main`. A broken push can't slip through unnoticed.

### Step 16: Fix any lint failures, then merge

If the lint check failed, run ruff locally to see what it found:

```bash
uv run ruff check .
```

Auto-fix most issues:
```bash
uv run ruff check --fix .
uv run ruff format .
```

Commit and push to the same branch — the PR updates automatically and CI re-runs:
```bash
git add .
git commit -m "style: fix linting issues"
git push
```

Once all checks are green, merge your PR on GitHub, delete the branch, and sync:
```bash
git checkout main
git pull
```

> **Why CI?** Manual code reviews miss style issues. CI enforces standards for everyone, on every change, before anything merges. The fact that it runs on your PR — not after the merge — means `main` stays clean.

---

## Phase 7: Documentation (~20 min)

```bash
git checkout main
git pull
git checkout -b docs/mkdocs
```

### Step 17: Configure MkDocs

Open `mkdocs.yml` and update the TODO fields:

```yaml
site_name: photon-tools
repo_url: https://github.com/YOUR_USERNAME/YOUR_REPO_NAME
```

Open `docs/index.md` and write a short description of your package.

### Step 18: Serve your docs locally

```bash
uv run mkdocs serve
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000). You'll see:
- Your `docs/index.md` as the home page
- An **API Reference** page auto-generated from your docstrings

Edit a docstring in `optics.py`, save, and watch the browser refresh automatically.

**How `docs/api.md` works:** Open it and you'll see lines like:

```markdown
::: photon_tools.optics
```

That single line tells `mkdocstrings` to read `photon_tools/optics.py` and render every function's docstring as documentation. You never need to edit `api.md` when you add or change functions — it always rebuilds from source. The only time you'd add a line here is if you created a new module file (e.g., `detectors.py` would need `:::  photon_tools.detectors`).

> **Why auto-generated docs?** Documentation written separately from code always drifts. `mkdocstrings` reads docstrings directly from source — the reference page is always accurate.

### Step 19 *(Optional)*: Deploy to GitHub Pages

> **Note:** GitHub Pages on private repos requires GitHub Team or Enterprise. If your org plan supports it, run:

```bash
uv run mkdocs gh-deploy
```

Your docs go live at `https://YOUR_ORG.github.io/YOUR_REPO_NAME/` within a minute.

Commit, push, and open a PR:
```bash
git add mkdocs.yml docs/
git commit -m "docs: configure MkDocs"
git push -u origin docs/mkdocs
```

Open a PR on GitHub, merge it, delete the branch, then sync:
```bash
git checkout main
git pull
```

---

## Phase 8: Versioning and Releases (~35 min)

You'll make **two releases** in this phase. The first uses manual versioning so you feel how it works. The second migrates to `hatch-vcs` so you feel why automatic versioning is better.

---

### Release 1 — Manual versioning (v0.1.0)

```bash
git checkout main
git pull
git checkout -b chore/release-v0.1.0
```

### Step 20: Update CHANGELOG.md

Open `CHANGELOG.md` and fill in the `0.1.0` entry:

```markdown
## [0.1.0] - YYYY-MM-DD

### Added
- Personalized `identify()` function with author name and instrument
- Optics utility functions: wavelength/frequency/energy conversions, dBm/mW conversions, SNR
```

Replace `YYYY-MM-DD` with today's date.

> **Why a changelog?** It tells users what changed between versions without reading every commit. The [Keep a Changelog](https://keepachangelog.com) format is the standard.

### Step 21: Bump your version — manually

The version currently lives in **two places**. You must update both and keep them in sync:

**`pyproject.toml`** — find and update this line:
```toml
version = "0.1.0"
```

**`src/photon_tools/__init__.py`** — find and update this line:
```python
__version__ = "0.1.0"
```

Both are already set to `0.1.0`, so for this first release there's nothing to change. But note the problem: *two files, same number, easy to forget one.* You'll fix this in Release 2.

Verify the version is readable:
```bash
uv run python -c "import photon_tools; print(photon_tools.__version__)"
```

Commit and push, open a PR, merge it, then sync — the tag goes on `main` after the merge:
```bash
git add pyproject.toml src/photon_tools/__init__.py CHANGELOG.md
git commit -m "chore: prepare release v0.1.0"
git push -u origin chore/release-v0.1.0
```

Open a PR on GitHub, merge it, delete the branch, then sync:
```bash
git checkout main
git pull
```

### Step 22: Tag and release v0.1.0

Now that the release prep is on `main`, create the tag:
```bash
git tag v0.1.0
git push origin v0.1.0
```

This push triggers the `release.yml` workflow. Go to the **Actions** tab and watch it run — it builds your package and attaches the `.whl` to a new GitHub Release.

> **Why tag main after merging?** Tags mark a specific commit in history. By tagging after the PR merges, the tag points to a clean commit on `main` — not a work-in-progress commit on a branch.

When it finishes, go to the **Releases** tab. You'll see `v0.1.0` with a wheel file attached. Anyone can install your package with:

```bash
pip install git+https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git@v0.1.0
```

> **Why a wheel?** Wheel files install faster than source distributions and don't require a build environment on the user's machine. For internal packages, this is everything you need — no PyPI required.

---

### Release 2 — Automatic versioning with hatch-vcs (v0.2.0)

You've just experienced manual versioning: two files to update, easy to forget one, easy to tag the wrong version. This release fixes that permanently. You'll use two branches — one for the new feature, one for the versioning migration.

### Step 23: Make a small change

```bash
git checkout -b feat/numerical-aperture
```

Before releasing `v0.2.0` you need something new to release. Open `src/photon_tools/optics.py` and add this function after `optical_power_with_units`:

```python
def numerical_aperture(n: float, half_angle_deg: float) -> float:
    # TODO (Step 23): Add a docstring here
    half_angle_rad = np.deg2rad(half_angle_deg)
    return n * np.sin(half_angle_rad)
```

Write a docstring for it (same Google style as Step 10). Then add it to the imports and `__all__` list in `src/photon_tools/__init__.py` so it's part of the public API:

```python
from .optics import dBm_to_mW, mW_to_dBm, numerical_aperture, snr_db, wavelength_to_energy_eV, wavelength_to_frequency
```

And in `__all__`:
```python
"numerical_aperture",
```

Add a test for it in `test_optics.py`, and make sure it passes:

```bash
uv run pytest
```

Commit, push, open a PR, merge it, then sync:
```bash
git add src/ tests/
git commit -m "feat: add numerical_aperture function"
git push -u origin feat/numerical-aperture
```

Open a PR on GitHub, merge it, delete the branch, then sync:
```bash
git checkout main
git pull
```

Now create a second branch for the versioning migration:
```bash
git checkout -b chore/migrate-hatch-vcs
```

### Step 24: Migrate to hatch-vcs

Open `pyproject.toml`. You'll see commented-out lines waiting for you. Make three edits:

**1.** In `[build-system]`, change `requires`:
```toml
requires = ["hatchling", "hatch-vcs"]
```

**2.** Uncomment the `[tool.hatch.version]` block (remove the `#` from each line):
```toml
[tool.hatch.version]
source = "vcs"
```

**3.** In `[project]`, delete the `version = "0.1.0"` line and uncomment `dynamic`:
```toml
dynamic = ["version"]
```

Now open `src/photon_tools/__init__.py`. Replace the `__version__` line and its comment with the commented-out block below it (remove the `#` from each line):

```python
from importlib.metadata import PackageNotFoundError, version
try:
    __version__ = version("photon-tools")
except PackageNotFoundError:
    __version__ = "unknown"
```

Sync your environment to pick up the new build dependency:
```bash
uv sync --dev
```

Check the version — before tagging it will show something like `0.1.0.dev1+g1234abc`:
```bash
uv run python -c "import photon_tools; print(photon_tools.__version__)"
```

> **What does `0.1.0.dev1+g1234abc` mean?** hatch-vcs found your last tag (`v0.1.0`), counted 1 commit since then (`dev1`), and appended the short git hash. This is useful — you can always tell whether someone is running a proper release or an in-between snapshot.

Commit and push:
```bash
git add pyproject.toml src/photon_tools/__init__.py
git commit -m "chore: switch to hatch-vcs for automatic versioning"
git push -u origin chore/migrate-hatch-vcs
```

### Step 25: Update CHANGELOG for v0.2.0

Open `CHANGELOG.md` and add a new entry above the `0.1.0` block:

```markdown
## [0.2.0] - YYYY-MM-DD

### Added
- `numerical_aperture()` function

### Changed
- Switched to `hatch-vcs` for automatic version management
```

Commit, push, open a PR, merge it, then sync — same as Release 1, the tag goes on `main` after the merge:
```bash
git add CHANGELOG.md
git commit -m "chore: prepare release v0.2.0"
git push
```

Open a PR on GitHub, merge it, delete the branch, then sync:
```bash
git checkout main
git pull
```

### Step 26: Tag and release v0.2.0

```bash
git tag v0.2.0
git push origin v0.2.0
```

Watch the release workflow run. When it's done, check the version one more time:
```bash
uv run python -c "import photon_tools; print(photon_tools.__version__)"
```

It now reads `0.2.0` — pulled automatically from the tag. You edited zero version numbers to make this release happen.

**Semantic versioning** for future releases — choose the tag based on what changed:

| Change type | Next tag |
|---|---|
| Bug fix | `v0.2.1` |
| New feature, backwards-compatible | `v0.3.0` |
| Breaking change | `v1.0.0` |

---

## Phase 9: Advanced — Import a Colleague's Package (~20 min)

*Attempt this only if you have time and a colleague who has completed Step 22 (their first release).*

You should already be on `main` from the previous phase. Create a branch:
```bash
git checkout -b feat/add-colleague-dependency
```

### Step 27: Add a colleague's package as a dependency

Ask a colleague for their GitHub repo URL. Add it to `pyproject.toml`:

```toml
[project.dependencies]
numpy = ">=1.24"
pint = ">=0.23"
photon-tools-alice = {git = "https://github.com/COLLEAGUE_USERNAME/COLLEAGUE_REPO.git", tag = "v0.1.0"}
```

Sync:
```bash
uv sync --dev
```

> **Private repos:** `uv` uses your local git credentials to access private GitHub repos. On Windows, Git Credential Manager handles this automatically — if you can clone the repo, `uv` can install from it. If the sync fails with an authentication error, make sure you're logged in to GitHub in your terminal (`gh auth status`).

### Step 28: Call their identify() function

Create `scratch.py` in the project root:

```python
import photon_tools as mine
import photon_tools_alice as theirs   # use the actual import name of their package

print(mine.identify())
print(theirs.identify())
```

> **Note:** The import name uses underscores. If the distribution name is `photon-tools-alice`, the import is `photon_tools_alice` — unless they chose a different name in their source.

Run it:
```bash
uv run python scratch.py
```

You should see both names. This is exactly how internal package dependencies work at scale — `pyproject.toml` declares the dependency, `uv sync` installs it from GitHub, and you import it like any other package.

Commit, push, open a PR, merge it, then sync:
```bash
git rm scratch.py
git add pyproject.toml
git commit -m "feat: add colleague's package as dependency"
git push -u origin feat/add-colleague-dependency
```

Open a PR on GitHub, merge it, delete the branch, then sync:
```bash
git checkout main
git pull
```

---

## Quick Reference

```bash
# Environment
uv sync --dev                      # Install all dependencies + this package (editable)

# Running code
uv run python script.py            # Run in the virtual environment
uv run python -c "import ..."      # One-liner

# Testing
uv run pytest                      # Run all tests
uv run pytest -v                   # Verbose output

# Linting and formatting
uv run ruff check .                # Check style
uv run ruff check --fix .          # Auto-fix issues
uv run ruff format .               # Format code

# Documentation
uv run mkdocs serve                # Serve locally at localhost:8000
uv run mkdocs gh-deploy            # Deploy to GitHub Pages

# Build and release
uv build                           # Build wheel into dist/
git tag v0.X.Y                     # Create version tag
git push origin v0.X.Y             # Push tag → triggers release workflow
```

---

## Project structure

```
photon-tools/
├── .claude/
│   └── commands/
│       ├── tutorial.md         # /tutorial — guided walkthrough
│       └── explain.md          # /explain <topic> — deep-dive explanations
├── .github/
│   └── workflows/
│       ├── lint.yml            # Runs ruff on every push
│       ├── test.yml            # Runs pytest on every push
│       └── release.yml         # Builds .whl on tag push
├── .vscode/
│   ├── extensions.json         # Recommended VS Code extensions
│   └── settings.json           # Formatter and test runner config
├── docs/
│   ├── index.md                # Documentation home page
│   └── api.md                  # Auto-generated API reference
├── src/
│   └── photon_tools/
│       ├── __init__.py         # Public API + __version__
│       ├── author.py           # Your name + identify()      ← edit in Step 6
│       └── optics.py           # Utility functions           ← add docstrings in Step 10
├── tests/
│   ├── test_author.py          #                             ← write tests in Step 12
│   └── test_optics.py          #                             ← write tests in Step 12
├── .editorconfig               # Cross-platform indentation and line endings
├── .gitignore
├── CHANGELOG.md                #                             ← fill in for Step 20
├── CLAUDE.md                   # Context file for Claude Code
├── mkdocs.yml                  #                             ← configure in Step 17
├── pyproject.toml              # Package config              ← complete in Step 9
└── README.md                   # This file
```
