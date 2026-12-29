# Plan: Remove "off by default" labels for features that no longer have a switch (issue #50)

Risk tier: Medium. No application code, so it starts at Low. It is raised once: it touches six pages, and no test can check whether the prose is true. A wrong edit could say that a feature is on when it is off, or the reverse. Issue #47 made the same kind of edit and had the same tier. The maintainer approved this plan on 2026-12-29.

Domain skills: none applicable. This is Markdown prose. The Django, django-ninja, allauth, Celery, FastAPI, React, React Native, Expo, Brevo, and frontend design skills do not apply.

## Acceptance criteria

1. No page says that the rating card, match predictions, score simulations, profile pictures, or rating change emails are off, are behind a setting, or are not on in production.
2. The pages describe these features as released, in the present tense. Every rule about who sees what stays as it is.
3. The operations page says that only the worker heartbeat checks in with the monitoring tool, and that OPEN reports its other late or failing scheduled jobs itself.
4. Text about switches that still exist stays: Google sign-in in `security.md` and ADR 0151, the admin passkey in ADR 0158, and the engine options in `match-to-rating.md`.
5. The full gate passes. No emojis, no em dashes, nothing from another host.

## Files that change

Line numbers are from `origin/main` at a6451ed. Change only the sentences named here.

### docs/architecture.md

- 45: delete "The card is off until a setting turns it on. It is not on in production yet, so there every card says "Rating not available"."

### docs/privacy.md

- 29: delete "The card is off until a setting turns it on, and it is not on in production yet." Keep "The Privacy Policy describes it."
- 33: replace "Profile pictures are behind a setting ([ADR 0107](...)). The production settings turn it on." with "An adult can add a profile picture ([ADR 0107](...))." Keep the link target and the next sentence.
- 65: delete "The card is not on in production yet."

### docs/glossary.md

- 52: delete "It is off until a setting turns it on, and it is not on in production yet."

### docs/match-to-rating.md

- 133: delete "Both are off by default, and neither is on in production yet."
- 153: delete "The card is off until a setting turns it on, and it is not on in production yet."

### docs/decisions.md

Each line must still match `ADR_ENTRY` in `tests/test_public_pages.py`. ADR 0174 gets its own line in #51, not here.

- 66 (ADR 0107): "Adults can add a profile picture when the setting for pictures is on." becomes "Adults can add a profile picture."
- 124 (ADR 0146), 125 (ADR 0149), 127 (ADR 0160), 184 (ADR 0145): remove ", and it is off by default".

### docs/operations.md

- 40: replace "Scheduled jobs also check in when they run, so a job that stops shows as a failed check in the monitoring tool." with "It is the only job that checks in with the monitoring tool. OPEN watches its other scheduled jobs itself, and reports one that is late or keeps failing ([ADR 0169](https://github.com/openpickleball/backend/blob/main/docs/adr/0169-open-reports-its-own-late-scheduled-jobs.md))."

## Order of work

1. Make the edits page by page.
2. Run the greps under Proof, then the gate.
3. Read the six changed pages in a local build.

## Risks

- **The site goes live before the backend release.** Production ran v0.3.0 on 2026-12-29, and it still has the switches. A merge to `main` publishes at once, in two places: dev.openpb.org, because the sites app has deploy on push turned on, and the public GitHub Pages copy, through `.github/workflows/pages.yml`. So the PR should merge only once the backend release after v0.3.0 is live in production. Turning off deploy on push for the developers site is not enough on its own: the Pages copy would still go out, and `privacy.md:5` promises that the page says so when something is in no release yet. The PR says this.
- **The next release leaves the change out.** It is on the backend's `main` at 5a3eb29e, and `docs/runbook.md` there lists what the first release with it needs.
- **Conflicts.** #53 edits `privacy.md`, `architecture.md`, and `glossary.md`. #57 splits `match-to-rating.md`. Whichever merges second rebases, and #57 must not carry the two deleted sentences to its new page.

Not done: a new test for these phrases. The words "off by default" stay correct for other features, so a test would need a list of exceptions.

## Proof

- Criterion 1: `grep -nE "until a setting|not on in production|neither is on|behind a setting|setting for pictures" docs/*.md` finds nothing. On `origin/main` the same phrases are at `architecture.md:45`, `glossary.md:52`, `match-to-rating.md:133` and `:153`, `privacy.md:29`, `:33`, and `:65`, and `decisions.md:66`.
- Criterion 1 and 4: `grep -n "off by default" docs/*.md` finds only `decisions.md` ADR 0151 and ADR 0158, `match-to-rating.md` lines 181 and 185, both about engine options, and `security.md:20`.
- Criterion 2: `git diff --word-diff` shows only the edits named above. Checked against the backend at 5a3eb29e: ADR 0174, and no code or setting reads the five names.
- Criterion 3: ADR 0169, and in the backend `config/sentry.py`, which excludes every beat entry except `worker-heartbeat`, with tests in `config/tests/test_sentry.py`.
- Criterion 5: `uv run pytest`, `uv run python scripts/check_docs.py`, `uv run zensical build --strict`.
- Live drive: serve the build, and check that the changed paragraphs on the six pages read well and that the ADR 0169 link works.
