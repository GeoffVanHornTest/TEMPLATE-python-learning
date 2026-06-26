# Tutorial Progress

## Status: Phase 2 — Make It Yours (ready to start)

---

## Completed Steps

| Step | Description | Status |
|------|-------------|--------|
| 1 | Create own GitHub repo from template | Done |
| 2 | Clone repo locally | Done |
| 3 | Open in VS Code, install extensions | Unknown |
| 4 | Install uv | Done |
| 5 | Run `uv sync --dev` to set up virtual environment | Done |
| 9 | Fill in pyproject.toml metadata (name, author, email, description) | Done |

---

## Branch Setup (TEMPLATE-python-learning)

- `main` — clean, up to date with origin
- `dev` — created and pushed to GitHub (not used for tutorial phases)
- Tutorial branching pattern in use: short-lived `feat/`, `docs/`, `test/`, `chore/` branches off `main`, merged via PR

---

## Next Step

**Phase 2, Step 6 — Personalize author.py**

1. Create the branch:
   ```bash
   git checkout main
   git checkout -b feat/personalize-author
   ```
2. Open `src/photon_tools/author.py` and replace:
   ```python
   AUTHOR_NAME = "Your Name"
   FAVORITE_INSTRUMENT = "Your Favourite Instrument"
   ```
   With your real name and a piece of lab equipment you've worked with.

3. Then follow Step 7 (test the package) and Step 8 (commit, push, open PR).

---

## PI_Camera Repo

- Remote: https://github.com/GeoffVanHornTest/Pi_Camera-1.git
- Working branch: `dev-initial-write` (branches off `dev`, merges back to `dev`)
- `pyproject.toml` added at repo root for uv environment management
- `uv sync --dev` completed successfully — `.venv` exists
- `picamera2` must be installed via apt, not uv:
  ```bash
  sudo apt install python3-picamera2
  ```
- Only remaining file to write: `main.py`

---

## Environment Notes

- Machine: Raspberry Pi (`/home/pi`)
- Both repos on the same machine — uv installed once, works for both
- VS Code interpreter should be set to `.venv` in each repo (`Ctrl+Shift+P` → Python: Select Interpreter)
