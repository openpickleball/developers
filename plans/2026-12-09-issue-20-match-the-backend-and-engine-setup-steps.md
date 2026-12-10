# Plan: Match the backend and engine setup steps on the Contributing page to their READMEs (issue #20)

Risk tier: Low. Two sentences of prose in one Markdown page, `docs/contributing.md`. No build configuration, workflow, script, or test changes. The strict build covers internal links; the external README anchors are checked by hand below.

Domain skills: none applicable. The change is plain Markdown on a static Zensical site. The Django, django-ninja, allauth, Celery, FastAPI, React, React Native, and Expo skills are not applicable because no application code is touched. frontend-design and impeccable are not applicable because no layout or styling changes.

Sources, read on `main` on 2026-12-09:

- Backend README, heading `### Quick start` (anchor `#quick-start`): `git clone ...`, `cd backend`, `cp .env.example .env`, `uv sync`, `docker compose up -d --wait`, `uv run python manage.py migrate`, `uv run pytest`. It says the `.env` copy gives every command the settings it needs, and that `docker compose up -d --wait` starts Postgres and Valkey.
- Engine README, heading `## Setup and tests` (anchor `#setup-and-tests`): `python -m venv .venv`, `source .venv/bin/activate`, `pip install -e ".[dev]"`, then `pytest`, `ruff check .`, `ruff format .`, `mypy src`.
- The engine has no `CONTRIBUTING.md` (GitHub contents API returns 404), so "It has no guide of its own" stays.

## Acceptance criteria

1. The Backend section names `cp .env.example .env`, `uv sync`, `docker compose up -d --wait`, `uv run python manage.py migrate`, and `uv run pytest`, in that order, and links the backend README's Quick start heading (`https://github.com/openpickleball/backend/blob/main/README.md#quick-start`).
2. The Engine section names `python -m venv .venv`, `source .venv/bin/activate`, `pip install -e ".[dev]"`, `pytest`, `ruff check .`, `ruff format .`, and `mypy src`, in that order, and links the engine README's Setup and tests heading (`https://github.com/openpickleball/engine/blob/main/README.md#setup-and-tests`).
3. Nothing else on the page changes: `git diff origin/main -- docs/contributing.md` touches only the Backend paragraph (line 16) and the Engine paragraph (line 20). The Backend paragraph keeps its contributing guide and README links, "You need uv and Docker", and the ADR and `CONTEXT.md` sentence. The Engine paragraph keeps its README link and "It has no guide of its own, so the organization guide applies." No other file changes except this plan.
4. The page has no emojis or em dashes.
5. `uv run pytest`, `uv run python scripts/check_docs.py`, and `uv run zensical build --strict` all pass.

## Files that change

- `docs/contributing.md`: the paragraph under `## Backend` and the paragraph under `## Engine`. Nothing else.

## Order of work

1. Commit this plan alone (`docs: plan for issue 20`).
2. Replace the Backend paragraph with exactly:

   ```markdown
   [openpickleball/backend](https://github.com/openpickleball/backend): read its [contributing guide](https://github.com/openpickleball/backend/blob/main/CONTRIBUTING.md) and [README](https://github.com/openpickleball/backend/blob/main/README.md). You need uv and Docker. The README's [quick start](https://github.com/openpickleball/backend/blob/main/README.md#quick-start) copies the settings with `cp .env.example .env`, installs the dependencies with `uv sync`, starts Postgres and Valkey with `docker compose up -d --wait`, applies the migrations with `uv run python manage.py migrate`, then runs `uv run pytest`. Skip the `.env` copy and the commands have no settings. Check the [architecture decision records](https://github.com/openpickleball/backend/tree/main/docs/adr) and [`CONTEXT.md`](https://github.com/openpickleball/backend/blob/main/CONTEXT.md) before changing a decision or naming a model.
   ```

3. Replace the Engine paragraph with exactly:

   ```markdown
   [openpickleball/engine](https://github.com/openpickleball/engine): read its [README](https://github.com/openpickleball/engine/blob/main/README.md). It has no guide of its own, so the organization guide applies. Its [setup and tests](https://github.com/openpickleball/engine/blob/main/README.md#setup-and-tests) install it from a checkout into a virtual environment: `python -m venv .venv`, `source .venv/bin/activate`, then `pip install -e ".[dev]"`. Then run `pytest`, `ruff check .`, `ruff format .`, and `mypy src`.
   ```

4. Run the acceptance check below (green), then the full gate in CI's order, then the live drive. Commit `docs/contributing.md` alone with a signed-off commit.

## Risks

- Drift from the READMEs: copy command text character for character from the sources above. If either README changed on `main` since 2026-12-09, follow the README and edit this plan in the same commit.
- Editing more than the two paragraphs. Mitigation: criterion 3's diff check.
- Style: no em dashes, no emojis, plain short sentences (CLAUDE.md).
- Chose not to: add a pytest content test for this page (the repo's tests cover the check script and diagrams, not prose, and the issue says change nothing else), mention the backend's `git clone` and `cd backend` lines (the paragraph already links the repository), or copy the README's `FIELD_ENCRYPTION_KEYS` note (link, do not copy).

## Proof

- Criteria 1, 2, 4: the acceptance check below, saved to a scratch file and run as `python3 -I <scratch>/check_issue20.py docs/contributing.md`. It checks each section's commands appear in order, the heading link is present, and the page has no em dash or emoji.
  - Measured on `origin/main` (`53de918`): exit 1, `RED`, with 8 failures: Backend missing `cp .env.example .env`, `uv sync`, `uv run python manage.py migrate`, and the `#quick-start` link; Engine missing `python -m venv .venv`, `source .venv/bin/activate`, `ruff format .`, and the `#setup-and-tests` link. The em dash and emoji check passes on `main`, so the page has none today.
- Criterion 3: `git diff --stat origin/main` lists only `docs/contributing.md` and this plan; `git diff -U0 origin/main -- docs/contributing.md` shows hunks at lines 16 and 20 only.
- Criterion 5: gate output for the three commands.
- Live drive: `uv run zensical serve`, fetch `http://localhost:8000/contributing/`, and confirm the rendered Backend and Engine sections show the steps in order with both new links. Confirm the anchors exist upstream: `gh api repos/openpickleball/backend/readme -H "Accept: application/vnd.github.raw" | grep -n '^### Quick start'` and `gh api repos/openpickleball/engine/readme -H "Accept: application/vnd.github.raw" | grep -n '^## Setup and tests'`.

Acceptance check script:

```python
"""Acceptance check for issue 20: Backend and Engine steps in README order."""
import re
import sys
from pathlib import Path

page = Path(sys.argv[1]).read_text()

def section(name: str) -> str:
    m = re.search(rf"^## {name}\n(.*?)(?=^## )", page, re.S | re.M)
    return m.group(1) if m else ""

checks = {
    "Backend": ["`cp .env.example .env`", "`uv sync`", "`docker compose up -d --wait`",
                "`uv run python manage.py migrate`", "`uv run pytest`",
                "README.md#quick-start"],
    "Engine": ["`python -m venv .venv`", "`source .venv/bin/activate`", '`pip install -e ".[dev]"`',
               "`pytest`", "`ruff check .`", "`ruff format .`", "`mypy src`",
               "README.md#setup-and-tests"],
}
ok = True
for name, steps in checks.items():
    text = section(name)
    pos = -1
    for step in steps[:-1]:
        i = text.find(step, pos + 1)
        if i < 0:
            print(f"FAIL {name}: {step} missing or out of order")
            ok = False
        else:
            pos = i
    if steps[-1] not in text:
        print(f"FAIL {name}: no link to {steps[-1]}")
        ok = False
bad = [c for c in page if c == "\u2014" or ord(c) >= 0x1F300]
if bad:
    print(f"FAIL page has em dashes or emojis: {bad}")
    ok = False
print("PASS" if ok else "RED")
sys.exit(0 if ok else 1)
```
